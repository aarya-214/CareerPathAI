import os
import json
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from werkzeug.utils import secure_filename
from flask_login import login_user, logout_user, login_required, current_user
from extensions import db, bcrypt, login_manager
from models.user import User
from models.assessment import Assessment
from models.result import Result
from services.career_service import evaluate_readiness
from services.recommendation_service import get_recommendations, get_fallback_ai_data
from services.gemini_service import generate_ai_recommendations, chat_with_coach
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-123')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///careerpath.db'
app.config['UPLOAD_FOLDER'] = 'uploads'

@app.template_filter('fromjson')
def fromjson_filter(value):
    if value:
        return json.loads(value)
    return None

db.init_app(app)
bcrypt.init_app(app)
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

with app.app_context():
    db.create_all()

folders = ["uploads", "uploads/marksheets", "uploads/resumes", "uploads/internship_certificates"]
for folder in folders:
    os.makedirs(folder, exist_ok=True)

def ensure_ai_recommendations(result):
    if not result:
        return None
    if not result.ai_recommendations:
        ml_context = {
            "domain": result.assessment.preferred_domain if result.assessment else "Software Development",
            "readiness_score": result.readiness_score
        }
        fallback_data = get_fallback_ai_data(ml_context)
        result.ai_recommendations = json.dumps(fallback_data)
        db.session.commit()
    return result

# ------------------------------------------------
# AUTH ROUTES
# ------------------------------------------------
@app.route("/")
def home():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        user = User.query.filter_by(email=email).first()
        if user and bcrypt.check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        flash("Invalid email or password", "danger")
    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")
        domain = request.form.get("domain")
        college = request.form.get("college")
        graduation_year = request.form.get("graduation_year")
        
        if password != confirm_password:
            flash("Passwords do not match", "danger")
            return redirect(url_for('signup'))
            
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Email already registered", "danger")
            return redirect(url_for('signup'))
            
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        new_user = User(
            name=name, email=email, password_hash=hashed_password,
            domain=domain, college=college, graduation_year=graduation_year
        )
        db.session.add(new_user)
        db.session.commit()
        login_user(new_user)
        flash("Account created successfully!", "success")
        return redirect(url_for('dashboard'))
    return render_template("signup.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# ------------------------------------------------
# DASHBOARD
# ------------------------------------------------
@app.route("/dashboard")
@login_required
def dashboard():
    latest_result = Result.query.filter_by(user_id=current_user.id).order_by(Result.created_at.desc()).first()
    ensure_ai_recommendations(latest_result)
    
    # Render dashboard passing latest_result and current_user
    return render_template("dashboard.html", user=current_user, result=latest_result)

# ------------------------------------------------
# ASSESSMENT & PREDICTION
# ------------------------------------------------
@app.route("/assessment")
@login_required
def assessment():
    return render_template("assessment.html", user=current_user)

@app.route("/algorithms")
def algorithms():
    return render_template("ml_algorithms.html")

@app.route("/predict", methods=["POST"])
@login_required
def predict():
    # 1. Handle File Uploads (Optional in this project logic but keeping it)
    marksheet = request.files.get("marksheet")
    resume = request.files.get("resume")
    internship_certificate = request.files.get("internship_certificate")
    
    if marksheet and marksheet.filename:
        marksheet.save(os.path.join(app.config["UPLOAD_FOLDER"], "marksheets", secure_filename(marksheet.filename)))
    if resume and resume.filename:
        resume.save(os.path.join(app.config["UPLOAD_FOLDER"], "resumes", secure_filename(resume.filename)))
    if internship_certificate and internship_certificate.filename:
        internship_certificate.save(os.path.join(app.config["UPLOAD_FOLDER"], "internship_certificates", secure_filename(internship_certificate.filename)))

    # 2. Extract Data
    assessment_data = {
        'cgpa': float(request.form["cgpa"]),
        'dsa_score': float(request.form["dsa_score"]),
        'programming_skill': float(request.form["programming_skill"]),
        'coding_hours': float(request.form["coding_hours"]),
        'aptitude_score': float(request.form["aptitude_score"]),
        'projects': int(request.form["projects"]),
        'communication_score': float(request.form["communication_score"]),
        'internship_experience': int(request.form["internship_experience"]),
        'technical_skill': float(request.form["technical_skill"]),
        'certifications': int(request.form["certifications"]),
        'preferred_domain': request.form["preferred_domain"]
    }
    
    # Update User Preferred Domain if changed
    current_user.domain = assessment_data['preferred_domain']

    # 3. Save Assessment
    new_assessment = Assessment(
        user_id=current_user.id,
        **assessment_data
    )
    db.session.add(new_assessment)
    db.session.commit()

    # 4. Evaluate with ML
    ml_output = evaluate_readiness(assessment_data)

    # 5. Create AI Context
    ai_context = {
        "domain": assessment_data['preferred_domain'],
        "readiness_score": ml_output['readiness_score'],
        "ml_prediction": ml_output['prediction'],
        "ml_confidence": ml_output['confidence'],
        "skills": {
            "cgpa": assessment_data['cgpa'],
            "dsa": assessment_data['dsa_score'],
            "programming": assessment_data['programming_skill'],
            "technical": assessment_data['technical_skill'],
            "aptitude": assessment_data['aptitude_score'],
            "communication": assessment_data['communication_score'],
            "projects": assessment_data['projects'],
            "coding_hours": assessment_data['coding_hours'],
            "internship": bool(assessment_data['internship_experience']),
            "certifications": assessment_data['certifications']
        },
        "strengths": ml_output['strengths'],
        "improvement_areas": ml_output['weaknesses']
    }

    # 6. Generate AI Recommendations (synchronous for simplicity)
    ai_recommendations = generate_ai_recommendations(ai_context) or get_fallback_ai_data(ai_context)

    # 7. Save Result
    new_result = Result(
        assessment_id=new_assessment.id,
        user_id=current_user.id,
        ml_prediction=ml_output['prediction'],
        ml_confidence=ml_output['confidence'],
        readiness_score=ml_output['readiness_score'],
        profile_status=ml_output['score_status'],
        strengths=json.dumps(ml_output['strengths']),
        weaknesses=json.dumps(ml_output['weaknesses']),
        ai_recommendations=json.dumps(ai_recommendations) if ai_recommendations else None
    )
    db.session.add(new_result)
    db.session.commit()

    return redirect(url_for('result', result_id=new_result.id))

# ------------------------------------------------
# RESULTS & AI FEATURES
# ------------------------------------------------
@app.route("/result/<int:result_id>")
@login_required
def result(result_id):
    res = Result.query.get_or_404(result_id)
    if res.user_id != current_user.id:
        flash("Unauthorized access", "danger")
        return redirect(url_for('dashboard'))
        
    ensure_ai_recommendations(res)
    assessment = res.assessment
    strengths = json.loads(res.strengths)
    weaknesses = json.loads(res.weaknesses)
    ai_data = json.loads(res.ai_recommendations) if res.ai_recommendations else None
    
    # Component Scores (Recalculating for UI display since we didn't save them in DB, or could just save them)
    # Re-evaluating quickly to get component scores (this is fast)
    eval_data = {
        'cgpa': assessment.cgpa,
        'dsa_score': assessment.dsa_score,
        'programming_skill': assessment.programming_skill,
        'coding_hours': assessment.coding_hours,
        'aptitude_score': assessment.aptitude_score,
        'projects': assessment.projects,
        'communication_score': assessment.communication_score,
        'internship_experience': assessment.internship_experience,
        'technical_skill': assessment.technical_skill,
        'certifications': assessment.certifications
    }
    ml_output = evaluate_readiness(eval_data)
    
    # Get general recommendations
    general_recs = get_recommendations(assessment.preferred_domain, res.readiness_score)

    return render_template(
        "result.html", 
        user=current_user, 
        result=res,
        assessment=assessment,
        strengths=strengths, 
        improvements=weaknesses,
        ai_data=ai_data,
        general_recs=general_recs,
        component_scores=ml_output
    )

@app.route("/ai-coach", methods=["GET", "POST"])
@login_required
def ai_coach():
    latest_result = Result.query.filter_by(user_id=current_user.id).order_by(Result.created_at.desc()).first()
    if not latest_result:
        flash("Please take an assessment first.", "info")
        return redirect(url_for('assessment'))
        
    if request.method == "POST":
        data = request.json
        user_message = data.get('message')
        chat_history = data.get('history', [])
        
        assessment = latest_result.assessment
        ai_context = {
            "domain": assessment.preferred_domain,
            "readiness_score": latest_result.readiness_score,
            "ml_prediction": latest_result.ml_prediction,
            "ml_confidence": latest_result.ml_confidence,
            "strengths": json.loads(latest_result.strengths),
            "improvement_areas": json.loads(latest_result.weaknesses)
        }
        
        try:
            response_text = chat_with_coach(ai_context, user_message, chat_history)
            return jsonify({"reply": response_text})
        except Exception as e:
            print(f"Backend Error in ai_coach endpoint: {str(e)}")
            return jsonify({"reply": f"Sorry, an internal error occurred: {str(e)}"}), 500
    return render_template("ai_coach.html", user=current_user, result=latest_result)

@app.route("/courses")
@login_required
def courses():
    latest_result = Result.query.filter_by(user_id=current_user.id).order_by(Result.created_at.desc()).first()
    ensure_ai_recommendations(latest_result)
    return render_template("courses.html", user=current_user, result=latest_result)

@app.route("/projects")
@login_required
def projects():
    latest_result = Result.query.filter_by(user_id=current_user.id).order_by(Result.created_at.desc()).first()
    ensure_ai_recommendations(latest_result)
    return render_template("projects.html", user=current_user, result=latest_result)

@app.route("/internships")
@login_required
def internships():
    latest_result = Result.query.filter_by(user_id=current_user.id).order_by(Result.created_at.desc()).first()
    ensure_ai_recommendations(latest_result)
    return render_template("internships.html", user=current_user, result=latest_result)

@app.route("/jobs")
@login_required
def jobs():
    latest_result = Result.query.filter_by(user_id=current_user.id).order_by(Result.created_at.desc()).first()
    ensure_ai_recommendations(latest_result)
    return render_template("jobs.html", user=current_user, result=latest_result)

@app.route("/learning-plan")
@login_required
def learning_plan():
    latest_result = Result.query.filter_by(user_id=current_user.id).order_by(Result.created_at.desc()).first()
    ensure_ai_recommendations(latest_result)
    return render_template("learning_plan.html", user=current_user, result=latest_result)

@app.route("/progress")
@login_required
def progress():
    results = Result.query.filter_by(user_id=current_user.id).order_by(Result.created_at.asc()).all()
    return render_template("progress.html", user=current_user, results=results)

@app.route("/profile")
@login_required
def profile():
    return render_template("profile.html", user=current_user)

if __name__ == "__main__":
    app.run(debug=True)

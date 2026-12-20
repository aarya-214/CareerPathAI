from flask import Flask, render_template, request
import pandas as pd
import joblib
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


folders = [
    "uploads",
    "uploads/marksheets",
    "uploads/resumes",
    "uploads/internship_certificates"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)
# ------------------------------------------------
# LOAD TRAINED ML FILES
# ------------------------------------------------

model = joblib.load("career_readiness_model.pkl")

label_encoder = joblib.load(
    "label_encoder.pkl"
)

feature_columns = joblib.load(
    "feature_columns.pkl"
)


# ------------------------------------------------
# HOME PAGE
# ------------------------------------------------

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ------------------------------------------------
# ASSESSMENT PAGE
# ------------------------------------------------

@app.route("/assessment")
def assessment():

    return render_template(
        "assessment.html"
    )
@app.route("/algorithms")
def algorithms():
    return render_template(
        "ml_algorithms.html"
    )

# ------------------------------------------------
# PREDICTION
# ------------------------------------------------

@app.route(
    "/predict",
    methods=["POST"]
)
def predict():

    # --------------------------------------------
    # GET STUDENT DETAILS
    # --------------------------------------------

    name = request.form["name"]
    marksheet = request.files["marksheet"]
    resume = request.files["resume"]
    internship_certificate = request.files["internship_certificate"]
    cgpa = float(
        request.form["cgpa"]
    )
    if marksheet.filename != "":
        marksheet.save(
            os.path.join(
            app.config["UPLOAD_FOLDER"],
            "marksheets",
            secure_filename(marksheet.filename)
    )
)

    if resume.filename != "":
        resume.save(
            os.path.join(
                app.config["UPLOAD_FOLDER"],
                "resumes",
                secure_filename(resume.filename)
    )
)

    if internship_certificate.filename != "":
        internship_certificate.save(
            os.path.join(
                app.config["UPLOAD_FOLDER"],
                "internship_certificates",
                secure_filename(internship_certificate.filename)
    )
)
    dsa_score = float(
        request.form["dsa_score"]
    )

    programming_skill = float(
        request.form[
            "programming_skill"
        ]
    )

    coding_hours = float(
        request.form[
            "coding_hours"
        ]
    )

    aptitude_score = float(
        request.form[
            "aptitude_score"
        ]
    )

    projects = int(
        request.form["projects"]
    )

    communication_score = float(
        request.form[
            "communication_score"
        ]
    )

    internship_experience = int(
        request.form[
            "internship_experience"
        ]
    )

    technical_skill = float(
        request.form[
            "technical_skill"
        ]
    )

    certifications = int(
        request.form[
            "certifications"
        ]
    )

    preferred_domain = request.form[
        "preferred_domain"
    ]


    # --------------------------------------------
    # CREATE MODEL INPUT
    # --------------------------------------------

    student_data = pd.DataFrame(

        [[

            cgpa,

            dsa_score,

            programming_skill,

            coding_hours,

            aptitude_score,

            projects,

            communication_score,

            internship_experience,

            technical_skill,

            certifications

        ]],

        columns=feature_columns

    )


    # --------------------------------------------
    # ML READINESS PREDICTION
    # --------------------------------------------

    prediction = model.predict(
        student_data
    )

    readiness = (

        label_encoder
        .inverse_transform(
            prediction
        )[0]

    )


    # --------------------------------------------
    # ML MODEL CONFIDENCE
    # --------------------------------------------

    probabilities = model.predict_proba(
        student_data
    )

    model_confidence = round(

        max(
            probabilities[0]
        ) * 100,

        1

    )


    # --------------------------------------------
    # ACTUAL CAREER READINESS SCORE
    # --------------------------------------------

    # Convert CGPA from 0-10 to 0-100

    cgpa_percentage = (

        cgpa / 10

    ) * 100


    # Maximum useful coding practice:
    # 20 hours per week

    coding_score = min(

        (
            coding_hours / 20
        ) * 100,

        100

    )


    # Five projects receive full marks

    project_score = min(

        (
            projects / 5
        ) * 100,

        100

    )


    # Five certifications receive full marks

    certification_score = min(

        (
            certifications / 5
        ) * 100,

        100

    )


    # Internship score

    if internship_experience == 1:

        internship_score = 100

    else:

        internship_score = 0


    # Weighted preparation percentage

    readiness_score = round(

        (

            cgpa_percentage * 0.12

            + dsa_score * 0.15

            + programming_skill * 0.15

            + technical_skill * 0.12

            + aptitude_score * 0.10

            + communication_score * 0.08

            + coding_score * 0.08

            + project_score * 0.10

            + internship_score * 0.06

            + certification_score * 0.04

        ),

        1

    )


    # --------------------------------------------
    # READINESS STATUS
    # --------------------------------------------

    if readiness_score >= 80:

        score_status = (
            "Strong Career Profile"
        )

        score_color = (
            "excellent"
        )

    elif readiness_score >= 60:

        score_status = (
            "Developing Career Profile"
        )

        score_color = (
            "medium"
        )

    else:

        score_status = (
            "Foundation Building Stage"
        )

        score_color = (
            "low"
        )


    # --------------------------------------------
    # STRENGTHS
    # --------------------------------------------

    strengths = []


    if cgpa >= 8:

        strengths.append({

            "title":
            "Strong Academic Performance",

            "description":
            f"Your CGPA of {cgpa} "
            "shows consistent academic "
            "performance."

        })


    if programming_skill >= 75:

        strengths.append({

            "title":
            "Strong Programming Ability",

            "description":
            f"Your programming score of "
            f"{programming_skill}% is a "
            "good foundation for technical "
            "roles."

        })


    if dsa_score >= 75:

        strengths.append({

            "title":
            "Good Problem-Solving Skills",

            "description":
            f"Your DSA score of "
            f"{dsa_score}% indicates "
            "good coding problem-solving "
            "ability."

        })


    if technical_skill >= 75:

        strengths.append({

            "title":
            "Strong Technical Knowledge",

            "description":
            f"Your technical score of "
            f"{technical_skill}% supports "
            "your preferred career domain."

        })


    if projects >= 3:

        strengths.append({

            "title":
            "Good Project Experience",

            "description":
            f"You have completed "
            f"{projects} projects, which "
            "demonstrates practical "
            "experience."

        })


    if communication_score >= 75:

        strengths.append({

            "title":
            "Good Communication Skills",

            "description":
            f"Your communication score "
            f"of {communication_score}% "
            "can support interviews and "
            "teamwork."

        })


    if internship_experience == 1:

        strengths.append({

            "title":
            "Industry Exposure",

            "description":
            "Your internship experience "
            "provides practical exposure "
            "to professional work."

        })


    if len(strengths) == 0:

        strengths.append({

            "title":
            "Growth Potential",

            "description":
            "You have started building "
            "your career profile. Focus "
            "on consistent learning and "
            "practical projects."

        })


    # --------------------------------------------
    # IMPROVEMENT AREAS
    # --------------------------------------------

    improvements = []


    if dsa_score < 70:

        improvements.append({

            "title":
            "Data Structures and Algorithms",

            "score":
            dsa_score,

            "priority":
            "High",

            "action":
            "Practice arrays, strings, "
            "linked lists, stacks, queues "
            "and basic problem-solving "
            "regularly."

        })


    if programming_skill < 70:

        improvements.append({

            "title":
            "Programming Skills",

            "score":
            programming_skill,

            "priority":
            "High",

            "action":
            "Strengthen programming "
            "fundamentals, OOP concepts "
            "and problem-solving."

        })


    if technical_skill < 70:

        improvements.append({

            "title":
            "Technical Knowledge",

            "score":
            technical_skill,

            "priority":
            "High",

            "action":
            "Study domain-specific "
            "technologies and apply "
            "them in practical projects."

        })


    if aptitude_score < 65:

        improvements.append({

            "title":
            "Aptitude Preparation",

            "score":
            aptitude_score,

            "priority":
            "Medium",

            "action":
            "Practice quantitative "
            "aptitude, logical reasoning "
            "and verbal ability."

        })


    if communication_score < 65:

        improvements.append({

            "title":
            "Communication Skills",

            "score":
            communication_score,

            "priority":
            "Medium",

            "action":
            "Practice introductions, "
            "group discussions and "
            "technical interview answers."

        })


    if projects < 3:

        improvements.append({

            "title":
            "Practical Project Experience",

            "score":
            project_score,

            "priority":
            "High",

            "action":
            "Build at least one complete "
            "real-world project and "
            "upload it to GitHub."

        })


    if coding_hours < 8:

        improvements.append({

            "title":
            "Consistent Coding Practice",

            "score":
            coding_score,

            "priority":
            "Medium",

            "action":
            "Increase coding practice "
            "to at least 8–10 hours "
            "per week."

        })


    if internship_experience == 0:

        improvements.append({

            "title":
            "Industry Experience",

            "score":
            0,

            "priority":
            "Medium",

            "action":
            "Apply for beginner-friendly "
            "internships after improving "
            "your core skills."

        })


    # --------------------------------------------
    # DOMAIN DATA
    # --------------------------------------------

    domain_data = {

        "Web Development": {

            "skills": [

                "HTML and CSS",

                "JavaScript",

                "React",

                "Node.js",

                "Git and GitHub"

            ],

            "project":
            "Build a complete student "
            "placement portal.",

            "roles": [

                "Frontend Developer Intern",

                "Web Developer Intern",

                "Full-Stack Developer Intern"

            ]

        },


        "Software Development": {

            "skills": [

                "Java or Python",

                "Data Structures",

                "OOP",

                "DBMS",

                "Git and GitHub"

            ],

            "project":
            "Build a complete student "
            "management system.",

            "roles": [

                "Software Development Intern",

                "Java Developer Intern",

                "Software Engineer Trainee"

            ]

        },


        "Data Analytics": {

            "skills": [

                "Python",

                "SQL",

                "Excel",

                "Power BI",

                "Data Visualization"

            ],

            "project":
            "Build a student performance "
            "analytics dashboard.",

            "roles": [

                "Data Analyst Intern",

                "Business Analytics Intern",

                "Junior Data Analyst"

            ]

        },


        "Machine Learning": {

            "skills": [

                "Python",

                "Statistics",

                "Pandas",

                "Scikit-learn",

                "Data Visualization"

            ],

            "project":
            "Build a student performance "
            "prediction system.",

            "roles": [

                "Machine Learning Intern",

                "Data Science Intern",

                "AI Intern"

            ]

        },


        "Cybersecurity": {

            "skills": [

                "Computer Networks",

                "Linux",

                "Web Security",

                "Python",

                "Security Tools"

            ],

            "project":
            "Build a basic network "
            "security analyzer.",

            "roles": [

                "Cybersecurity Intern",

                "Security Analyst Intern",

                "SOC Analyst Intern"

            ]

        },


        "Cloud Computing": {

            "skills": [

                "Linux",

                "Cloud Fundamentals",

                "AWS",

                "Docker",

                "Networking"

            ],

            "project":
            "Deploy a cloud-based "
            "web application.",

            "roles": [

                "Cloud Intern",

                "Cloud Support Intern",

                "DevOps Intern"

            ]

        }

    }
    course_data = {

    "Web Development": [
        "HTML & CSS - freeCodeCamp",
        "JavaScript Essentials - Coursera",
        "React Basics - Meta",
        "Node.js Fundamentals",
        "Git & GitHub"
    ],

    "Software Development": [
        "Java Programming",
        "Python Programming",
        "Object Oriented Programming",
        "DBMS",
        "Data Structures & Algorithms"
    ],

    "Machine Learning": [
        "Python for Data Science",
        "Statistics",
        "Pandas & NumPy",
        "Machine Learning with Scikit-learn",
        "Data Visualization"
    ],

    "Data Analytics": [
        "SQL",
        "Excel",
        "Power BI",
        "Python",
        "Tableau"
    ],

    "Cybersecurity": [
        "Networking Basics",
        "Linux",
        "Ethical Hacking",
        "Web Security",
        "Python"
    ],

    "Cloud Computing": [
        "AWS Cloud Practitioner",
        "Linux",
        "Docker",
        "Kubernetes",
        "Networking"
    ]

}
    internship_data = {

    "Web Development":[
        "Internshala Web Development Internship",
        "Infosys Springboard Internship",
        "TCS iON Internship",
        "Zoho Developer Internship",
        "Startup Frontend Internship"
    ],

    "Software Development":[
        "Google STEP Internship",
        "Microsoft Explore Internship",
        "Oracle Internship",
        "TCS Ninja Internship",
        "Startup Software Internship"
    ],

    "Machine Learning":[
        "IBM AI Internship",
        "Microsoft AI Internship",
        "Google AI Internship",
        "Data Science Internship",
        "Startup ML Internship"
    ],

    "Data Analytics":[
        "Deloitte Data Analytics Internship",
        "EY Internship",
        "PwC Internship",
        "Business Analyst Internship",
        "Startup Analytics Internship"
    ],

    "Cybersecurity":[
        "SOC Analyst Internship",
        "Cisco Internship",
        "Cybersecurity Internship",
        "Security Research Internship",
        "Startup Security Internship"
    ],

    "Cloud Computing":[
        "AWS Internship",
        "Azure Internship",
        "Cloud Support Internship",
        "DevOps Internship",
        "Startup Cloud Internship"
    ]

}
    company_data = {

    "Web Development":[
        "Google",
        "Amazon",
        "Adobe",
        "Flipkart",
        "Razorpay"
    ],

    "Software Development":[
        "Microsoft",
        "Amazon",
        "Google",
        "Oracle",
        "Salesforce"
    ],

    "Machine Learning":[
        "NVIDIA",
        "Google DeepMind",
        "OpenAI",
        "Microsoft AI",
        "IBM Research"
    ],

    "Data Analytics":[
        "Deloitte",
        "EY",
        "PwC",
        "Accenture",
        "KPMG"
    ],

    "Cybersecurity":[
        "Cisco",
        "Palo Alto Networks",
        "Quick Heal",
        "CrowdStrike",
        "Tata Advanced Systems"
    ],

    "Cloud Computing":[
        "Amazon AWS",
        "Microsoft Azure",
        "Google Cloud",
        "Oracle Cloud",
        "IBM Cloud"
    ]

}


    domain_recommendation = (

        domain_data.get(

            preferred_domain,

            domain_data[
                "Software Development"
            ]

        )

    )
    recommended_courses = []

    recommended_internships = []

    recommended_companies = []


    if readiness_score < 60:

        recommended_courses = course_data.get(
            preferred_domain,
            []
    )


    elif readiness_score >= 60 and readiness_score < 90:

        recommended_internships = internship_data.get(
            preferred_domain,
            []
    )


    elif readiness_score >= 90:

        recommended_internships = internship_data.get(
            preferred_domain,
            []
    )

        recommended_companies = company_data.get(
            preferred_domain,
            []
    )

    # --------------------------------------------
    # PERSONALIZED 30-DAY PLAN
    # --------------------------------------------

    if readiness_score >= 80:

        weekly_plan = [

            {

                "week":
                "Week 1",

                "focus":
                "Advanced DSA and coding",

                "tasks":
                "Solve medium-level problems "
                "and revise important data "
                "structures."

            },

            {

                "week":
                "Week 2",

                "focus":
                "Technical interview preparation",

                "tasks":
                "Revise DBMS, OOP, operating "
                "systems and computer networks."

            },

            {

                "week":
                "Week 3",

                "focus":
                "Professional profile",

                "tasks":
                "Improve your resume, GitHub "
                "profile and project "
                "documentation."

            },

            {

                "week":
                "Week 4",

                "focus":
                "Applications and mock interviews",

                "tasks":
                "Apply for competitive "
                "internships and placements "
                "and attend mock interviews."

            }

        ]


    elif readiness_score >= 60:

        weekly_plan = [

            {

                "week":
                "Week 1",

                "focus":
                "Improve weak technical skills",

                "tasks":
                "Focus on the lowest-scoring "
                "technical subject."

            },

            {

                "week":
                "Week 2",

                "focus":
                "DSA and aptitude",

                "tasks":
                "Practice coding problems "
                "and aptitude questions "
                "regularly."

            },

            {

                "week":
                "Week 3",

                "focus":
                "Build a practical project",

                "tasks":
                "Create a domain-based "
                "project and upload it "
                "to GitHub."

            },

            {

                "week":
                "Week 4",

                "focus":
                "Internship preparation",

                "tasks":
                "Prepare your resume and "
                "apply for suitable "
                "beginner or intermediate "
                "internships."

            }

        ]


    else:

        weekly_plan = [

            {

                "week":
                "Week 1",

                "focus":
                "Programming fundamentals",

                "tasks":
                "Choose one programming "
                "language and practice "
                "basic syntax and logic."

            },

            {

                "week":
                "Week 2",

                "focus":
                "Basic DSA",

                "tasks":
                "Study arrays, strings, "
                "loops and simple "
                "problem-solving."

            },

            {

                "week":
                "Week 3",

                "focus":
                "Core computer concepts",

                "tasks":
                "Learn DBMS basics, OOP "
                "concepts and web "
                "fundamentals."

            },

            {

                "week":
                "Week 4",

                "focus":
                "Beginner project",

                "tasks":
                "Build a small project "
                "and practice explaining "
                "it clearly."

            }

        ]


    # --------------------------------------------
    # STATUS MESSAGE
    # --------------------------------------------

    if readiness_score >= 80:

        status_message = (

            "You have a strong career "
            "profile. You can focus on "
            "competitive internships, "
            "placements and technical "
            "interview preparation."

        )

    elif readiness_score >= 60:

        status_message = (

            "You have a good foundation. "
            "Improving your priority "
            "skills and gaining more "
            "practical experience can "
            "significantly strengthen "
            "your profile."

        )

    else:

        status_message = (

            "You are currently building "
            "your career foundation. "
            "Focus on programming, "
            "core concepts and beginner "
            "projects before applying "
            "for competitive roles."

        )


    # --------------------------------------------
    # SEND DATA TO RESULT PAGE
    # --------------------------------------------

    return render_template(

        "result.html",

        name=name,

        readiness=readiness,

        model_confidence=(
            model_confidence
        ),

        readiness_score=(
            readiness_score
        ),

        score_status=(
            score_status
        ),

        score_color=(
            score_color
        ),

        status_message=(
            status_message
        ),

        strengths=strengths,

        improvements=(
            improvements
        ),

        preferred_domain=(
            preferred_domain
        ),

        domain_recommendation=(
            domain_recommendation
        ),

        weekly_plan=(
            weekly_plan
        ),

        cgpa_percentage=(
            cgpa_percentage
        ),

        programming_skill=(
            programming_skill
        ),

        dsa_score=dsa_score,

        aptitude_score=(
            aptitude_score
        ),

        communication_score=(
            communication_score
        ),

        technical_skill=(
            technical_skill
        ),

        coding_score=(
            coding_score
        ),

        project_score=(
            project_score
        ),

        internship_score=(
            internship_score
        ),

        certification_score=(
            certification_score
        ),
        recommended_courses=recommended_courses,

        recommended_internships=recommended_internships,

        recommended_companies=recommended_companies,

    )


# ------------------------------------------------
# RUN APPLICATION
# ------------------------------------------------

if __name__ == "__main__":

    app.run(
        debug=True
    )
import pandas as pd
import joblib

# Load models globally here
model = joblib.load("career_readiness_model.pkl")
label_encoder = joblib.load("label_encoder.pkl")
feature_columns = joblib.load("feature_columns.pkl")

def evaluate_readiness(assessment_data):
    # Prepare DataFrame
    student_data = pd.DataFrame([[
        assessment_data['cgpa'],
        assessment_data['dsa_score'],
        assessment_data['programming_skill'],
        assessment_data['coding_hours'],
        assessment_data['aptitude_score'],
        assessment_data['projects'],
        assessment_data['communication_score'],
        assessment_data['internship_experience'],
        assessment_data['technical_skill'],
        assessment_data['certifications']
    ]], columns=feature_columns)

    prediction = model.predict(student_data)
    readiness = label_encoder.inverse_transform(prediction)[0]
    
    probabilities = model.predict_proba(student_data)
    model_confidence = round(max(probabilities[0]) * 100, 1)

    # Score calculation logic from original app.py
    cgpa_percentage = (assessment_data['cgpa'] / 10) * 100
    coding_score = min((assessment_data['coding_hours'] / 20) * 100, 100)
    project_score = min((assessment_data['projects'] / 5) * 100, 100)
    certification_score = min((assessment_data['certifications'] / 5) * 100, 100)
    internship_score = 100 if assessment_data['internship_experience'] == 1 else 0

    readiness_score = round(
        (
            cgpa_percentage * 0.12
            + assessment_data['dsa_score'] * 0.15
            + assessment_data['programming_skill'] * 0.15
            + assessment_data['technical_skill'] * 0.12
            + assessment_data['aptitude_score'] * 0.10
            + assessment_data['communication_score'] * 0.08
            + coding_score * 0.08
            + project_score * 0.10
            + internship_score * 0.06
            + certification_score * 0.04
        ),
        1
    )

    if readiness_score >= 80:
        score_status = "Strong Career Profile"
    elif readiness_score >= 60:
        score_status = "Developing Career Profile"
    else:
        score_status = "Foundation Building Stage"

    # Strengths
    strengths = []
    if assessment_data['cgpa'] >= 8:
        strengths.append({"title": "Strong Academic Performance", "description": f"Your CGPA of {assessment_data['cgpa']} shows consistent academic performance."})
    if assessment_data['programming_skill'] >= 75:
        strengths.append({"title": "Strong Programming Ability", "description": f"Your programming score of {assessment_data['programming_skill']}% is a good foundation for technical roles."})
    if assessment_data['dsa_score'] >= 75:
        strengths.append({"title": "Good Problem-Solving Skills", "description": f"Your DSA score of {assessment_data['dsa_score']}% indicates good coding problem-solving ability."})
    if assessment_data['technical_skill'] >= 75:
        strengths.append({"title": "Strong Technical Knowledge", "description": f"Your technical score of {assessment_data['technical_skill']}% supports your preferred career domain."})
    if assessment_data['projects'] >= 3:
        strengths.append({"title": "Good Project Experience", "description": f"You have completed {assessment_data['projects']} projects, which demonstrates practical experience."})
    if assessment_data['communication_score'] >= 75:
        strengths.append({"title": "Good Communication Skills", "description": f"Your communication score of {assessment_data['communication_score']}% can support interviews and teamwork."})
    if assessment_data['internship_experience'] == 1:
        strengths.append({"title": "Industry Exposure", "description": "Your internship experience provides practical exposure to professional work."})
    if len(strengths) == 0:
        strengths.append({"title": "Growth Potential", "description": "You have started building your career profile. Focus on consistent learning and practical projects."})

    # Improvements
    improvements = []
    if assessment_data['dsa_score'] < 70:
        improvements.append({"title": "Data Structures and Algorithms", "score": assessment_data['dsa_score'], "priority": "High", "action": "Practice arrays, strings, linked lists, stacks, queues and basic problem-solving regularly."})
    if assessment_data['programming_skill'] < 70:
        improvements.append({"title": "Programming Skills", "score": assessment_data['programming_skill'], "priority": "High", "action": "Strengthen programming fundamentals, OOP concepts and problem-solving."})
    if assessment_data['technical_skill'] < 70:
        improvements.append({"title": "Technical Knowledge", "score": assessment_data['technical_skill'], "priority": "High", "action": "Study domain-specific technologies and apply them in practical projects."})
    if assessment_data['aptitude_score'] < 65:
        improvements.append({"title": "Aptitude Preparation", "score": assessment_data['aptitude_score'], "priority": "Medium", "action": "Practice quantitative aptitude, logical reasoning and verbal ability."})
    if assessment_data['communication_score'] < 65:
        improvements.append({"title": "Communication Skills", "score": assessment_data['communication_score'], "priority": "Medium", "action": "Practice introductions, group discussions and technical interview answers."})
    if assessment_data['projects'] < 3:
        improvements.append({"title": "Practical Project Experience", "score": project_score, "priority": "High", "action": "Build at least one complete real-world project and upload it to GitHub."})
    if assessment_data['coding_hours'] < 8:
        improvements.append({"title": "Consistent Coding Practice", "score": coding_score, "priority": "Medium", "action": "Increase coding practice to at least 8-10 hours per week."})
    if assessment_data['internship_experience'] == 0:
        improvements.append({"title": "Industry Experience", "score": 0, "priority": "Medium", "action": "Apply for beginner-friendly internships after improving your core skills."})

    return {
        "prediction": readiness,
        "confidence": model_confidence,
        "readiness_score": readiness_score,
        "score_status": score_status,
        "strengths": strengths,
        "weaknesses": improvements,
        # Keep components for UI charts
        "cgpa_percentage": cgpa_percentage,
        "coding_score": coding_score,
        "project_score": project_score,
        "certification_score": certification_score,
        "internship_score": internship_score
    }

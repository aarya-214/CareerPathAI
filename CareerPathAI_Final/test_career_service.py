import sys
sys.path.append('.')
from services.career_service import evaluate_readiness

data = {
    'cgpa': 7.4,
    'dsa_score': 48,
    'programming_skill': 58,
    'coding_hours': 4,
    'aptitude_score': 55,
    'projects': 1,
    'communication_score': 72,
    'internship_experience': 0,
    'technical_skill': 61,
    'certifications': 0
}
res = evaluate_readiness(data)
print("Prediction:", res['prediction'])
print("Confidence:", res['confidence'])
print("Score:", res['readiness_score'])

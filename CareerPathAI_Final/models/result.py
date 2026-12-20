from extensions import db
from datetime import datetime

class Result(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    assessment_id = db.Column(db.Integer, db.ForeignKey('assessment.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    ml_prediction = db.Column(db.String(100), nullable=False)
    ml_confidence = db.Column(db.Float, nullable=False)
    readiness_score = db.Column(db.Float, nullable=False)
    profile_status = db.Column(db.String(100), nullable=False)
    
    strengths = db.Column(db.Text, nullable=False) 
    weaknesses = db.Column(db.Text, nullable=False) 
    
    # AI response stored as JSON text
    ai_recommendations = db.Column(db.Text, nullable=True) 
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

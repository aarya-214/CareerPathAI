from extensions import db
from datetime import datetime

class Assessment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    cgpa = db.Column(db.Float, nullable=False)
    dsa_score = db.Column(db.Float, nullable=False)
    programming_skill = db.Column(db.Float, nullable=False)
    coding_hours = db.Column(db.Float, nullable=False)
    aptitude_score = db.Column(db.Float, nullable=False)
    projects = db.Column(db.Integer, nullable=False)
    communication_score = db.Column(db.Float, nullable=False)
    internship_experience = db.Column(db.Integer, nullable=False)
    technical_skill = db.Column(db.Float, nullable=False)
    certifications = db.Column(db.Integer, nullable=False)
    preferred_domain = db.Column(db.String(100), nullable=False)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    result = db.relationship('Result', backref='assessment', uselist=False, cascade="all, delete-orphan")

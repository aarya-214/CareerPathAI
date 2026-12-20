
# CareerPath AI
### AI-Powered Career Readiness & Personalized Career Guidance Platform

<p align="center">
  <strong>Assess Your Skills. Discover Your Gaps. Build Your Career.</strong>
</p>

<p align="center">
  A collaborative project by <strong>Aarya Mhatre</strong> and <strong>Piyush Gharat</strong>
</p>

---

## 📌 About the Project

**CareerPath AI** is an AI-powered career readiness and guidance platform developed collaboratively by **Aarya Mhatre and Piyush Gharat**.

The platform is designed to help students evaluate their professional capabilities, understand their skill gaps, and develop personalized career development strategies.

By combining Machine Learning and Generative AI, CareerPath AI analyzes student profiles across academic performance, technical knowledge, programming ability, problem-solving skills, practical experience, and communication skills.

Based on the assessment, the platform generates career readiness evaluations, identifies strengths and improvement areas, and provides personalized recommendations, learning strategies, and career roadmaps.

Our goal is to bridge the gap between students' current capabilities and industry expectations through accessible, data-driven career guidance.

---

## 🎯 Problem Statement

Many students face difficulties understanding whether their current skills align with industry expectations.

Common challenges include:

- Lack of clarity about career readiness.
- Difficulty identifying technical and professional skill gaps.
- Limited access to personalized career guidance.
- Uncertainty about which skills to improve.
- Difficulty planning projects, certifications, and internships.
- Lack of a structured roadmap for career development.

CareerPath AI addresses these challenges through a centralized platform combining student assessment, ML-based readiness classification, and AI-powered career recommendations.

---

## 💡 Our Solution

CareerPath AI provides an integrated career development environment where students can:

1. Create an account and build their profile.
2. Complete a structured career readiness assessment.
3. Receive a Machine Learning-based readiness prediction.
4. Understand their strengths and improvement areas.
5. Receive AI-generated career recommendations.
6. Explore relevant courses, projects, internships, and job roles.
7. Interact with an AI Career Coach.
8. Track their career development progress.

---

## ✨ Key Features

### 1. Student Authentication & Profile Management
- Student registration and login.
- Password hashing using Flask-Bcrypt.
- Session management using Flask-Login.
- Student profile information.
- Preferred career domain selection.

### 2. Career Readiness Assessment

The platform evaluates students using multiple assessment parameters:

| Assessment Parameter | Description |
|---|---|
| CGPA | Academic performance |
| DSA Score | Data Structures and Algorithms knowledge |
| Programming Skill | Programming proficiency |
| Coding Hours | Regular coding practice |
| Aptitude Score | Logical and quantitative aptitude |
| Projects | Practical project experience |
| Communication Score | Communication capabilities |
| Internship Experience | Previous industry exposure |
| Technical Skill | Domain-related technical knowledge |
| Certifications | Professional learning achievements |

Students can also upload supporting documents such as academic marksheets, resumes, and internship certificates.

### 3. Machine Learning-Based Readiness Prediction

CareerPath AI uses trained Machine Learning models to classify student career readiness.

**Algorithms implemented:**
- Decision Tree Classifier
- Gaussian Naive Bayes

The training process compares both models using test accuracy and selects the better-performing model.

**Decision Tree configuration:**
- Criterion: Entropy
- Maximum depth: 5
- Random state: 42

The selected model is saved and reused by the application for student predictions.

### 4. Career Readiness Score

The platform calculates a weighted readiness score using academic, technical, programming, aptitude, communication, and professional experience indicators.

The score contributes to three profile categories:

| Score | Profile Status |
|---|---|
| 80 and above | Strong Career Profile |
| 60–79.9 | Developing Career Profile |
| Below 60 | Foundation Building Stage |

### 5. Strength & Skill Gap Analysis

The system evaluates student assessment parameters to identify:

- Existing strengths.
- Technical improvement areas.
- Programming and DSA gaps.
- Aptitude preparation requirements.
- Communication development needs.
- Project experience requirements.
- Internship readiness.

### 6. AI-Powered Career Recommendations

The platform integrates Google's Gemini API to generate personalized career development recommendations.

AI-generated guidance can include:

- Personalized career strategies.
- Priority areas for improvement.
- Skill gap identification.
- Course recommendations.
- Certification suggestions.
- Practical project ideas.
- Internship strategies.
- Job role suggestions.
- Career growth actions.

A fallback recommendation mechanism is also implemented when AI-generated recommendations are unavailable.

### 7. AI Career Coach

The integrated AI Career Coach provides conversational career guidance based on the student's assessment context.

It is designed to help students explore:
- Career-related questions.
- Technical skill development.
- Interview preparation.
- Learning strategies.
- Career growth opportunities.

### 8. Career Development Resources

The application includes dedicated sections for exploring:

- Courses.
- Internships.
- Job opportunities.
- Projects.
- Learning plans.
- Career progress.
- Student profiles.

### 9. Dashboard & Progress Tracking

The platform provides a centralized dashboard for accessing student assessment results and career development information.

---

## 🧠 Machine Learning Workflow

The ML training pipeline follows these steps:

1. Load the student readiness dataset.
2. Inspect dataset information and missing values.
3. Select the input features.
4. Encode readiness labels using LabelEncoder.
5. Split the dataset into training and testing sets.
6. Train a Decision Tree Classifier.
7. Train a Gaussian Naive Bayes Classifier.
8. Evaluate both models using accuracy.
9. Select the better-performing model.
10. Save the trained model and supporting artifacts.

### Model Artifacts

| File | Purpose |
|---|---|
| `career_readiness_model.pkl` | Selected trained ML model |
| `label_encoder.pkl` | Encodes and decodes readiness categories |
| `feature_columns.pkl` | Stores model input feature names |

---

## 🤖 Generative AI Integration

CareerPath AI integrates Google's Gemini API for personalized recommendations and conversational career guidance.

The AI recommendation workflow uses:

- ML prediction.
- Career readiness score.
- Preferred career domain.
- Student assessment information.
- Identified strengths.
- Identified improvement areas.
- Available resource catalog.

The Machine Learning system evaluates readiness, while Generative AI provides additional personalized guidance.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| SQLite | Database |
| Flask-SQLAlchemy | Database ORM |
| Flask-Login | User authentication |
| Flask-Bcrypt | Password hashing |
| Pandas | Dataset processing |
| Scikit-learn | Machine Learning |
| Joblib | Model serialization |
| Google Gemini API | AI recommendations and career coaching |
| HTML5 | Frontend structure |
| CSS3 | Interface styling |
| JavaScript | Frontend interactions |
| Jinja2 | Dynamic HTML templates |

---

## 🏗️ Project Architecture

```text
CareerPathAI/
│
├── app.py
├── app_old.py
├── extensions.py
│
├── career_readiness_model.pkl
├── label_encoder.pkl
├── feature_columns.pkl
│
├── student_readiness_dataset.csv
├── requirements.txt
├── train_model.py
│
├── data/
│   └── resources.json
│
├── models/
│   ├── user.py
│   ├── assessment.py
│   └── result.py
│
├── services/
│   ├── career_service.py
│   ├── recommendation_service.py
│   └── gemini_service.py
│
├── templates/
│
├── static/
│   ├── script.js
│   ├── style.css
│   └── style2.css
│
├── test_career_service.py
├── test_prediction.py
└── e2e_test.py
```

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.10 or later.
- pip package manager.
- Git.
- Google Gemini API key for AI features.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/CareerPath-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd CareerPath-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the root directory.

```env
SECRET_KEY=replace_with_a_secure_random_secret
GEMINI_API_KEY=your_gemini_api_key
```

Never commit your actual `.env` file or API credentials to GitHub.

### 7. Run the Application

```bash
python app.py
```

### 8. Open in Browser

```text
http://127.0.0.1:5000/
```

Register an account to explore the student dashboard and career assessment.

---

## 🧪 Model Training

To retrain the Machine Learning models using the included dataset:

```bash
python train_model.py
```

The script compares Decision Tree and Gaussian Naive Bayes performance and saves the selected model and supporting artifacts.

---

## 🔐 Security & Privacy

- Password hashing using Flask-Bcrypt.
- Session-based authentication using Flask-Login.
- Environment-based configuration for sensitive credentials.
- Private student documents should not be committed.
- Local databases containing real user information should be excluded.
- Production deployment should use secure configuration settings.

---

## 🔮 Future Scope

Potential future enhancements include:

- Resume parsing and automated skill extraction.
- Job description and student profile matching.
- Real-time skill gap comparison against industry requirements.
- Personalized project recommendations.
- Integration with external job and internship platforms.
- Advanced model evaluation and explainability.
- Student-wise career development analytics.
- Adaptive learning roadmaps.
- Placement preparation tracking.
- Industry demand and skill trend analysis.

These are proposed enhancements, not claims about currently implemented functionality.

---

## ⚠️ Disclaimer

Career readiness predictions and AI-generated recommendations are intended for educational and career development purposes.

ML predictions depend on the available dataset and trained model. They should not be treated as guaranteed employment outcomes or definitive measures of an individual's capabilities.

---

## 👥 Project Developers

This project was collaboratively designed and developed by:

### Aarya Mhatre
**B.Tech – Computer Engineering**

GitHub: [Aarya Mhatre](https://github.com/aarya-214)

### Piyush Gharat
**Project Co-Developer**

GitHub: [Piyush Gharat](https://github.com/Piyush22-coder)

---

## 🤝 Collaboration

CareerPath AI represents a collaborative effort involving the design and development of an AI-powered career guidance platform.

We believe in using technology to make career exploration, skill development, and professional growth more accessible to students.

---

<p align="center">
  <strong>CareerPath AI</strong>
  <br>
  <em>Understand Your Skills. Identify Your Gaps. Shape Your Future.</em>
  <br><br>
  Developed with collaboration by Aarya Mhatre & Piyush Gharat.
</p>

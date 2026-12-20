import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

# ------------------------------------------------
# 1. LOAD DATASET
# ------------------------------------------------

data = pd.read_csv("student_readiness_dataset.csv")

print("\nFirst 5 rows:")
print(data.head())

print("\nDataset information:")
print(data.info())

print("\nMissing values:")
print(data.isnull().sum())

# ------------------------------------------------
# 2. SELECT INPUT FEATURES AND OUTPUT
# ------------------------------------------------

feature_columns = [
    "CGPA",
    "DSA_Score",
    "Programming_Skill",
    "Coding_Hours",
    "Aptitude_Score",
    "Projects",
    "Communication_Score",
    "Internship_Experience",
    "Technical_Skill",
    "Certifications"
]

X = data[feature_columns]

y = data["Readiness"]

# ------------------------------------------------
# 3. CONVERT OUTPUT LABELS INTO NUMBERS
# ------------------------------------------------

label_encoder = LabelEncoder()

y_encoded = label_encoder.fit_transform(y)

print("\nReadiness classes:")
print(label_encoder.classes_)

# ------------------------------------------------
# 4. SPLIT DATA
# ------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.25,
    random_state=42,
    stratify=y_encoded
)

# ------------------------------------------------
# 5. TRAIN DECISION TREE
# ------------------------------------------------

decision_tree = DecisionTreeClassifier(
    criterion="entropy",
    max_depth=5,
    random_state=42
)

decision_tree.fit(X_train, y_train)

# ------------------------------------------------
# 6. TRAIN NAIVE BAYES
# ------------------------------------------------

naive_bayes = GaussianNB()

naive_bayes.fit(X_train, y_train)

# ------------------------------------------------
# 7. TEST DECISION TREE
# ------------------------------------------------

dt_predictions = decision_tree.predict(X_test)

dt_accuracy = accuracy_score(
    y_test,
    dt_predictions
)

print("\nDecision Tree Accuracy:")
print(round(dt_accuracy * 100, 2), "%")

# ------------------------------------------------
# 8. TEST NAIVE BAYES
# ------------------------------------------------

nb_predictions = naive_bayes.predict(X_test)

nb_accuracy = accuracy_score(
    y_test,
    nb_predictions
)

print("\nNaive Bayes Accuracy:")
print(round(nb_accuracy * 100, 2), "%")

# ------------------------------------------------
# 9. DISPLAY BEST MODEL
# ------------------------------------------------

if dt_accuracy >= nb_accuracy:

    best_model = decision_tree

    best_model_name = "Decision Tree"

    best_accuracy = dt_accuracy

else:

    best_model = naive_bayes

    best_model_name = "Naive Bayes"

    best_accuracy = nb_accuracy

print("\nBest Model:")
print(best_model_name)

print("Best Accuracy:")
print(round(best_accuracy * 100, 2), "%")

# ------------------------------------------------
# 10. SAVE MODEL
# ------------------------------------------------

joblib.dump(
    best_model,
    "career_readiness_model.pkl"
)

joblib.dump(
    label_encoder,
    "label_encoder.pkl"
)

joblib.dump(
    feature_columns,
    "feature_columns.pkl"
)

print("\nModel saved successfully!")

print("\nCreated files:")

print("career_readiness_model.pkl")

print("label_encoder.pkl")

print("feature_columns.pkl")




















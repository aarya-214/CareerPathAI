import joblib
import pandas as pd

model = joblib.load('career_readiness_model.pkl')
le = joblib.load('label_encoder.pkl')
features = joblib.load('feature_columns.pkl')

data = pd.DataFrame([[7.4, 48, 58, 4, 55, 1, 72, 0, 61, 0]], columns=features)
prediction = le.inverse_transform(model.predict(data))[0]
confidence = max(model.predict_proba(data)[0]) * 100

print(f"Prediction: {prediction}")
print(f"Confidence: {confidence}")

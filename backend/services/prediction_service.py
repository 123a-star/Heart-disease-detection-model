import joblib
import pandas as pd
from pathlib import Path


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Model path
MODEL_PATH = BASE_DIR / "ml" / "models" / "heart_disease_model.pkl"

# Load trained model
model = joblib.load(MODEL_PATH)


FEATURES = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal"
]


def predict_heart_disease(patient_data):

    # Convert input into DataFrame
    input_data = pd.DataFrame(
        [patient_data.model_dump()],
        columns=FEATURES
    )

    # Generate prediction
    prediction = int(model.predict(input_data)[0])

    # Generate disease probability
    probability = float(
        model.predict_proba(input_data)[0][1]
    )

    # Prepare result
    result = (
        "Heart Disease Detected"
        if prediction == 1
        else "No Heart Disease Detected"
    )

    return {
        "prediction": prediction,
        "result": result,
        "disease_probability": round(probability * 100, 2)
    }
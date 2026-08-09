import joblib
import pandas as pd


MODEL_PATH = "health_model.pkl"


def load_model():
    """Load the trained machine learning model."""
    model = joblib.load(MODEL_PATH)
    return model


def predict_risk(age, blood_pressure, cholesterol, bmi):
    """Predict healthcare risk."""

    model = load_model()

    input_data = pd.DataFrame({
        "Age": [age],
        "BloodPressure": [blood_pressure],
        "Cholesterol": [cholesterol],
        "BMI": [bmi]
    })

    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0][1]

    return prediction, probability
import joblib
import pandas as pd
from pathlib import Path

MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "sensoryspace_model.joblib"
)

model = joblib.load(MODEL_PATH)

def predict_thermal_sensation(data):
    input_data = pd.DataFrame([data])

    prediction = model.predict(input_data)

    return int(prediction[0])
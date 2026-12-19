import joblib
import pandas as pd
from pathlib import Path

MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "sensoryspace_model.joblib"
)

model = joblib.load(MODEL_PATH)

encoder = (
    model.named_steps["preprocessor"]
    .named_transformers_["categorical"]
    .named_steps["encoder"]
)

CATEGORICAL_FEATURES = [
    "building_type",
    "cooling_type",
    "season",
    "climate"
]

ALLOWED_CATEGORIES = {
    feature: categories.tolist()
    for feature, categories in zip(
        CATEGORICAL_FEATURES,
        encoder.categories_
    )
}

def predict_thermal_sensation(data):
    input_data = pd.DataFrame([data])

    prediction = model.predict(input_data)

    return int(prediction[0])
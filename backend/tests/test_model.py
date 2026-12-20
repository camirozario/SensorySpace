import joblib
import pandas as pd
from pathlib import Path
from sklearn.metrics import accuracy_score, f1_score

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "sensoryspace_model.joblib"

TEST_DATA_PATH = BASE_DIR / "tests" / "data" / "sensoryspace_test.csv"

MIN_ACCURACY = 0.25
MIN_F1_MACRO = 0.20

def test_model_performance():

    # Arrange
    model = joblib.load(MODEL_PATH)

    test_data = pd.read_csv(TEST_DATA_PATH)

    X_test = test_data.drop(columns=["thermal_sensation"])
    y_test = test_data["thermal_sensation"]

    # Act
    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    f1 = f1_score(y_test, y_pred, average="macro")

    # Assert
    assert accuracy >= MIN_ACCURACY, (
        f"Accuracy insuficiente: {accuracy:.4f}"
    )

    assert f1 >= MIN_F1_MACRO, (
        f"F1-score Macro insuficiente: {f1:.4f}"
    )
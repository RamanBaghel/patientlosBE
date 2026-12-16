
from functools import lru_cache
from pathlib import Path

import joblib
import pandas as pd


MODEL_PATH = (
    Path(__file__).resolve().parents[1]
    / "models"
    / "xgboost.joblib"
)

MODEL_VERSION = "xgboost"

MODEL_FEATURES = [
    "admission_type",
    "age_at_admission",
    "prior_admissions",
    "previous_heart_failure",
    "previous_diabetes",
    "previous_chronic_kidney_disease",
    "creatinine_mean",
    "bun_mean",
    "sodium_mean",
    "wbc_mean",
    "hemoglobin_mean",
]


@lru_cache(maxsize=1)
def load_model():
    """Load and cache the trained XGBoost pipeline."""
    return joblib.load(MODEL_PATH)


def predict(patient_data: dict):
    """Generate a prediction using the 11-feature XGBoost model."""

    model = load_model()

    model_input = pd.DataFrame(
        [
            {
                feature: patient_data.get(feature)
                for feature in MODEL_FEATURES
            }
        ]
    )

    # None -> NaN, so the imputer in the pipeline fills missing lab values like in training
    numeric_features = [f for f in MODEL_FEATURES if f != "admission_type"]
    model_input[numeric_features] = model_input[numeric_features].astype(float)

    prediction = int(model.predict(model_input)[0])
    probabilities = model.predict_proba(model_input)[0]

    return {
        "model_version": MODEL_VERSION,
        "prediction": prediction,
        "predicted_category": (
            "long_stay" if prediction == 1 else "short_stay"
        ),
        "probabilities": {
            "short_stay": float(probabilities[0]),
            "long_stay": float(probabilities[1]),
        },
    }

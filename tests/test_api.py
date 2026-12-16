import pytest

from pydantic import ValidationError
from schemas.patient import PatientFeatures
from fastapi.testclient import TestClient

from api.main import app
from unittest.mock import patch

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["model_loaded"] is True
    assert response.json()["model_version"] == "xgboost"


def test_prediction_endpoint():
    payload = {
        "patient_data": {
            "admission_type": "URGENT",
            "age_at_admission": 65,
            "prior_admissions": 2,
            "previous_heart_failure": 0,
            "previous_diabetes": 1,
            "previous_chronic_kidney_disease": 0,
            "creatinine_mean": 1.2,
            "bun_mean": 20.0,
            "sodium_mean": 138.0,
            "wbc_mean": 8.5,
            "hemoglobin_mean": 13.5,
        }
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    result = response.json()

    assert result["status"] == "experimental"
    assert result["model_version"] == "xgboost"
    assert result["prediction"] in [0, 1]
    assert result["predicted_category"] in ["short_stay", "long_stay"]

    probabilities = result["probabilities"]

    assert 0 <= probabilities["short_stay"] <= 1
    assert 0 <= probabilities["long_stay"] <= 1
    assert abs(sum(probabilities.values()) - 1) < 1e-6


def test_prediction_rejects_missing_patient_data():
    payload = {
        "patient_id": "TEST001",
        "age": 65,
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


def test_prediction_rejects_unsupported_model():
    payload = {
        "model_version": "model_allf_logreg",
        "patient_data": {
            "admission_type": "URGENT",
            "age_at_admission": 65,
            "prior_admissions": 2,
        },
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 400


def test_prediction_rejects_invalid_admission_type():
    payload = {
        "patient_data": {
            "admission_type": "EMERGENCY",
            "age_at_admission": 65,
            "prior_admissions": 2,
        }
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


def test_prediction_rejects_invalid_medical_history_value():
    payload = {
        "patient_data": {
            "admission_type": "URGENT",
            "age_at_admission": 65,
            "prior_admissions": 2,
            "previous_diabetes": 2,
        }
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422

def test_schema_rejects_nan_lab_value():
    with pytest.raises(ValidationError):
        PatientFeatures(
            admission_type="URGENT",
            age_at_admission=65,
            prior_admissions=2,
            creatinine_mean=float("nan"),
        )


def test_prediction_rejects_negative_age():
    payload = {
        "patient_data": {
            "admission_type": "URGENT",
            "age_at_admission": -5,
            "prior_admissions": 2,
        }
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422

def test_health_endpoint_returns_503_when_model_fails():
    with patch("api.main.load_model", side_effect=Exception("Model unavailable")):
        response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["detail"] == "Model could not be loaded"

def test_missing_lab_values_are_imputed_like_in_training():
    # the current model fills missing numeric values with -1, so "no labs" must equal "labs = -1"
    base = {"admission_type": "EW EMER.", "age_at_admission": 67, "prior_admissions": 2,
            "previous_heart_failure": 0, "previous_diabetes": 0, "previous_chronic_kidney_disease": 0}
    labs_missing = {"patient_data": base}
    labs_minus_one = {"patient_data": {**base, "creatinine_mean": -1, "bun_mean": -1,
                                       "sodium_mean": -1, "wbc_mean": -1, "hemoglobin_mean": -1}}

    r1 = client.post("/predict", json=labs_missing).json()
    r2 = client.post("/predict", json=labs_minus_one).json()

    assert abs(r1["probabilities"]["long_stay"] - r2["probabilities"]["long_stay"]) < 1e-6

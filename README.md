# PatientLOS Backend

Backend API for the Patient Length of Stay (PatientLOS) prediction application. Built with FastAPI and scikit-learn.

The API accepts patient admission information and returns an experimental prediction of whether the patient's **hospital length of stay (LOS)** will be shorter than four days or four days or longer.

## Current Model

The current API uses `model_3f_logreg`, a trained logistic regression pipeline.

**Prediction target:**

- `0` — Short stay: hospital LOS under 4 days.
- `1` — Long stay: hospital LOS of 4 days or longer.

The API accepts all 11 agreed patient features, but the current model uses only these three:

1. `admission_type`
2. `age_at_admission`
3. `prior_admissions`

The remaining eight features are accepted by the API but do not currently influence predictions. They are included to maintain a consistent API contract while the team develops the next model.

Predictions are experimental and are not intended for clinical decision-making.

## Technology Stack

- Python 3.12+
- FastAPI
- Uvicorn
- scikit-learn
- pandas
- Joblib
- Pydantic
- uv

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/RamanBaghel/patientlosBE.git
cd patientlosBE
```

### 2. Install dependencies

Install `uv` if it is not already available, then run:

```bash
uv sync --locked --dev
```

This creates the project environment and installs the dependencies specified in the project configuration and lockfile.

### 3. Obtain the model artifact

Model files are intentionally excluded from this repository.

Obtain `model_3f_logreg.joblib` from the team member responsible for maintaining the trained models.

Place the file in:

```text
models/model_3f_logreg.joblib
```

The API requires this file to load the prediction model. Without it, the health check and prediction endpoint will not work.

### 4. Start the API

For local development:

```bash
uv run uvicorn api.main:app --reload
```

For a container environment:

```bash
uv run uvicorn api.main:app --host 0.0.0.0 --port 8000
```

The API will be available at:

`http://127.0.0.1:8000`

## API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API status |
| GET | `/health` | Model loading health check |
| POST | `/predict` | Generate a patient LOS prediction |

### Health Check

```http
GET /health
```

Returns the API and model loading status.

### Prediction

```http
POST /predict
```

Example request:

```json
{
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
    "hemoglobin_mean": 13.5
  }
}
```

Example response:

```json
{
  "status": "experimental",
  "model_version": "model_3f_logreg",
  "prediction": 1,
  "predicted_category": "long_stay",
  "probabilities": {
    "short_stay": 0.4366,
    "long_stay": 0.5634
  },
  "message": "Experimental prediction only. Not intended for clinical decision-making."
}
```

The numerical probabilities above are illustrative.

The `model_version` field defaults to `model_3f_logreg`. The API currently supports this model version.

## Running Tests

Run the automated test suite:

```bash
uv run pytest -v
```

## Project Structure

```text
patientlosBE/
├── api/
│   ├── main.py
│   └── fast.py
├── data/
├── docs/
├── models/
│   └── README.md
├── notebooks/
├── schemas/
│   └── patient.py
├── services/
│   └── prediction.py
├── tests/
│   └── test_api.py
├── pyproject.toml
├── README.md
└── uv.lock
```

## Frontend Integration

The frontend should communicate with this backend through HTTP requests.

For predictions, send a `POST` request to `/predict` with the patient data in the JSON request body.

The frontend should not load or access the model file directly.

## Disclaimer

This application is an experimental machine learning project. Predictions are not clinically validated and must not be used as a substitute for professional medical judgement or clinical decision-making.

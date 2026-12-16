# PatientLOS Backend

Backend API for the Patient Length of Stay (PatientLOS) prediction application. Built with FastAPI and scikit-learn.

The API accepts patient admission information and returns an experimental prediction of whether the patient's **hospital length of stay (LOS)** will be shorter than four days or four days or longer.

## Current Model

The current API uses `xgboost`, a trained XGBoost pipeline (preprocessing + classifier), trained in `notebooks/common_notebooks/6. model_final.ipynb`.

**Prediction target:**

- `0` — Short stay: hospital LOS under 4 days.
- `1` — Long stay: hospital LOS of 4 days or longer.

The model uses all 11 patient features. `admission_type`, `age_at_admission` and `prior_admissions` are required. Medical history and lab values are optional: missing values are filled inside the model pipeline exactly as in training.

Predictions are experimental and are not intended for clinical decision-making.

## Technology Stack

- Python 3.12+
- FastAPI
- Uvicorn
- scikit-learn
- XGBoost
- Docker
- Google Cloud Run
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

### 3. Model artifact

The trained model is included in this repository:

```text
models/xgboost.joblib
```

The API loads this file at startup. Without it, the health check and prediction endpoint will not work.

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
  "model_version": "xgboost",
  "prediction": 1,
  "predicted_category": "long_stay",
  "probabilities": {
    "short_stay": 0.4366,
    "long_stay": 0.5634
  },
  "message": "Experimental prediction only. Not intended for clinical decision-making."
}
```

Optional fields can be omitted or sent as `null`. Do not send `0` for a missing lab value: `0` is treated as a real measurement.

The `model_version` field defaults to `xgboost`. The API currently supports this model version.

## Running Tests

Run the automated test suite:

```bash
uv run pytest -v
```

## Deployment (Docker & Cloud Run)

The API runs as a Docker container on Google Cloud Run (project `hospital-stay-prediction`, region `europe-west1`).

Live API: `https://patientlos-api-953315719303.europe-west1.run.app`

1. Copy `.env.sample` to `.env`, set `GCP_PROJECT_ID` and a new `DOCKER_IMAGE_VERSION`, then run `direnv allow`.
2. Build and test locally:

```bash
make docker_build_local
make docker_run_local
```

The local API is then available at `http://localhost:8111`.

3. Build, push and deploy to Cloud Run:

```bash
make docker_build
make docker_push
make docker_deploy
```

Deploy only from `master`, so the cloud version always matches the repository.

## Project Structure

```text
patientlosBE/
├── api/
│   ├── main.py
│   └── fast.py
├── data/
├── docs/
├── models/
│   ├── README.md
│   └── xgboost.joblib
├── notebooks/
├── schemas/
│   └── patient.py
├── services/
│   └── prediction.py
├── tests/
│   └── test_api.py
├── .env.sample
├── Dockerfile
├── Makefile
├── pyproject.toml
├── README.md
└── uv.lock
```

## Frontend Integration

The frontend should communicate with this backend through HTTP requests.

For predictions, send a `POST` request to `/predict` with the patient data in the JSON request body.

The frontend should not load or access the model file directly.

Live frontend (Streamlit): `https://pierre-35-23-patient-los-fe-app-neojpr.streamlit.app/`

The frontend sends requests to the live API (see Deployment), with `"model_version": "xgboost"`. Empty input fields must be sent as `null` (not `0`).

## Disclaimer

This application is an experimental machine learning project. Predictions are not clinically validated and must not be used as a substitute for professional medical judgement or clinical decision-making.

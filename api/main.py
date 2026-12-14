
from fastapi import FastAPI, HTTPException

from schemas.patient import PredictionRequest
from services.prediction import load_model, predict as make_prediction, MODEL_VERSION


app = FastAPI(
    title="PatientLOS API",
    description="Backend API for the Patient Length of Stay prediction application.",
    version="0.2.0",
)


@app.get("/")
def root():
    return {
        "message": "PatientLOS API is running",
        "status": "ok",
    }


@app.get("/health")
def health():
    try:
        load_model()
        return {
            "status": "ok",
            "model_loaded": True,
            "model_version": MODEL_VERSION,
        }
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Model could not be loaded",
        )


@app.post("/predict")
def predict(request: PredictionRequest):
    if request.model_version != MODEL_VERSION:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported model version: {request.model_version}",
        )

    result = make_prediction(request.patient_data.model_dump())

    return {
        "status": "experimental",
        **result,
        "message": (
            "Experimental prediction only. "
            "Not intended for clinical decision-making."
        ),
    }

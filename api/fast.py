"""
FASTAPI application
"""

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    """Root endpoint returning a greeting."""
    return {"greeting": "Servus und hallo"}

@app.get("/predict")
def predict_endpoint(
    admission_type: str,
    admission_location: str,
    age_at_admission: int,
    via_ed: bool,
):
    """Dummy prediction until the model is trained."""
    return {"prediction":"short"}

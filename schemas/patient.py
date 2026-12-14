from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class PatientFeatures(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # Admission information
    admission_type: Literal[
        "AMBULATORY OBSERVATION",
        "DIRECT EMER.",
        "DIRECT OBSERVATION",
        "ELECTIVE",
        "EU OBSERVATION",
        "EW EMER.",
        "OBSERVATION ADMIT",
        "SURGICAL SAME DAY ADMISSION",
        "URGENT",
    ]
    age_at_admission: float = Field(..., ge=0)
    prior_admissions: int = Field(..., ge=0)

    # Medical history
    previous_heart_failure: Optional[Literal[0, 1]] = None
    previous_diabetes: Optional[Literal[0, 1]] = None
    previous_chronic_kidney_disease: Optional[Literal[0, 1]] = None

    # Laboratory measurements
    creatinine_mean: Optional[float] = Field(default=None, allow_inf_nan=False)
    bun_mean: Optional[float] = Field(default=None, allow_inf_nan=False)
    sodium_mean: Optional[float] = Field(default=None, allow_inf_nan=False)
    wbc_mean: Optional[float] = Field(default=None, allow_inf_nan=False)
    hemoglobin_mean: Optional[float] = Field(default=None, allow_inf_nan=False)


class PredictionRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    patient_data: PatientFeatures
    model_version: str = "model_3f_logreg"

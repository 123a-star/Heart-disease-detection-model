from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.schemas import PatientData, PredictionResponse
from backend.services.prediction_service import predict_heart_disease

from database.db import SessionLocal, PredictionHistory


router = APIRouter()


# Database session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/predict", response_model=PredictionResponse)
def predict(
    patient: PatientData,
    db: Session = Depends(get_db)
):

    # Generate prediction
    result = predict_heart_disease(patient)

    # Create database record
    record = PredictionHistory(
        **patient.model_dump(),
        prediction=result["prediction"],
        disease_probability=result["disease_probability"]
    )

    # Save record
    db.add(record)
    db.commit()
    db.refresh(record)

    return result
from typing import List
from datetime import datetime
from pydantic import BaseModel


class HistoryResponse(BaseModel):
    id: int
    age: int
    sex: int
    prediction: int
    disease_probability: float
    created_at: datetime

    class Config:
        from_attributes = True


@router.get("/history", response_model=List[HistoryResponse])
def get_prediction_history(db: Session = Depends(get_db)):

    records = (
        db.query(PredictionHistory)
        .order_by(PredictionHistory.created_at.desc())
        .all()
    )

    return records
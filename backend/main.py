from fastapi import FastAPI
from backend.routes.prediction import router as prediction_router

app = FastAPI(
    title="Heart Disease Detection API",
    description="API for predicting heart disease using Machine Learning",
    version="1.0.0"
)


app.include_router(
    prediction_router,
    prefix="/api",
    tags=["Heart Disease Prediction"]
)


@app.get("/")
def home():
    return {
        "message": "Heart Disease Detection API is running!"
    }
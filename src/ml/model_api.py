from __future__ import annotations

from fastapi import FastAPI

from src.ml.predictor import SatisfactionPredictor


app = FastAPI(title="Employee Satisfaction ML API")
predictor = SatisfactionPredictor()


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "satisfaction-model"}


@app.post("/predict-satisfaction")
def predict_satisfaction(features: dict) -> dict:
    return predictor.predict_one(features)

"""FastAPI app for model serving.

Loads the current model from the shared artifact path and exposes prediction endpoints.
"""

import os
import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="MLOps Pipeline Orchestrator - Model API")

# Path where the deploy job places the model
MODEL_PATH = "/artifacts/current_model.pkl"
model = None

class PredictionRequest(BaseModel):
    features: List[float]

class PredictionResponse(BaseModel):
    prediction: int

@app.on_event("startup")
def load_model():
    global model
    if os.path.exists(MODEL_PATH):
        print(f"Loading model from {MODEL_PATH}...")
        model = joblib.load(MODEL_PATH)
        print("Model loaded successfully.")
    else:
        print(f"Warning: No model found at {MODEL_PATH}. API will return errors for predictions.")

@app.get("/health")
async def health():
    status = "healthy" if model else "model_not_loaded"
    return {"status": status}

@app.post("/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest):
    if not model:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Reshape for single prediction
        data = np.array(request.features).reshape(1, -1)
        prediction = model.predict(data)[0]
        return {"prediction": int(prediction)}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

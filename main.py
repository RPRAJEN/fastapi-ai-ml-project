from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

app = FastAPI()

# Load trained ML model
model = joblib.load("delivery_model.pkl")

# Request data structure
class DeliveryRequest(BaseModel):
    distance: float
    weight: float
    vehicle: int

@app.get("/")
def home():
    return {
        "message": "Delivery Prediction API is running"
    }

@app.post("/predict")
def predict_delivery(data: DeliveryRequest):

    # Prepare input data
    input_data = pd.DataFrame([{
        "distance": data.distance,
        "weight": data.weight,
        "vehicle": data.vehicle
    }])

    # Predict delivery time
    prediction = model.predict(input_data)

    return {
        "distance": data.distance,
        "weight": data.weight,
        "vehicle": data.vehicle,
        "predicted_delivery_time": round(float(prediction[0]), 2),
        "unit": "minutes"
    }
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
import pandas as pd
import joblib
import os
from contextlib import asynccontextmanager
import numpy as np

MODEL_PATH = "delivery_model.pkl"

@asynccontextmanager
async def lifespan(app: FastAPI):

    app.state.model = None
    app.state.model_loaded = False
    app.state.model_error = None

    try:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

        # Load trained ML model
        model = joblib.load(MODEL_PATH)

        # Validate model
        if not callable(getattr(model, "predict", None)):
            raise ValueError("Invalid model: predict() method is missing")

        app.state.model = model
        app.state.model_loaded = True

        print("ML Model loaded successfully")

    except Exception as e:
        app.state.model_error = str(e)
        print(f"ML Model loading failed: {e}")

    yield


app = FastAPI(lifespan=lifespan)

# Load trained ML model
model = joblib.load("delivery_model.pkl")

# Request data structure
class DeliveryRequest(BaseModel):
    distance: float = Field(gt=0, le=100)
    weight: float = Field(gt=0, le=50)
    vehicle: int = Field(ge=1, le=2)

# Request data structure
class VehicleTypeRequest(BaseModel):
    vehicle_code: int
    vehicletype: str

@app.get("/")
def home():
    return {
        "message": "Delivery Prediction API is running"
    }

@app.post("/predict")
def predict_delivery(data: DeliveryRequest, request: Request):

    # Get trained ML model
    model = request.app.state.model
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="ML model is not available"
        )

    # Prepare input data
    input_data = pd.DataFrame([{
        "distance": data.distance,
        "weight": data.weight,
        "vehicle": data.vehicle
    }])

    try:
        # Predict delivery time
        prediction = model.predict(input_data)[0]
        # Validate prediction
        if not np.isfinite(prediction) or prediction <= 0:
            raise HTTPException(
                status_code=500,
                detail="Model returned an invalid delivery time"
            )
    
        return {
            "status": "success",
            "distance": data.distance,
            "weight": data.weight,
            "vehicle": data.vehicle,
            "predicted_delivery_time": round(float(prediction), 2),
            "unit": "minutes"
        }
    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )

@app.post("/vehicle_type")
def vehicle_type(data: VehicleTypeRequest):

    # Prepare vehicle data
    input_data = pd.DataFrame([{
        "vehicle_code": data.vehicle_code,
        "vehicletype": data.vehicletype.capitalize()
    }])
    file_path = "vehicle_type_data.csv"

    # Check whether CSV file exists
    if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
        # Read existing data
        df = pd.read_csv(file_path)
         # Check duplicate code
        if (df["vehicle_code"] == data.vehicle_code).any():
            raise HTTPException(status_code=409, detail="Vehicle code already exists")
        
        # Check duplicate vehicle name
        if df["vehicletype"].str.strip().str.lower().eq(data.vehicletype.strip().lower()).any():
            raise HTTPException(
                status_code=409,
                detail=f"{data.vehicletype} already exists"
            )

        # Append new vehicle data
        df = pd.concat([df, input_data], ignore_index=True)

    else:
        df = input_data

    # Save data into CSV
    df.to_csv(file_path, index=False)

    return {
        "status": "success",
        "message": "Vehicle type saved successfully",
        "data": {
            "vehicle_code": data.vehicle_code,
            "vehicletype": data.vehicletype.capitalize()
        }
    }
@app.get("/vehicles")
def get_vehicles(vehicletype: str = None):

    file_path = "vehicle_type_data.csv"
    if not os.path.exists(file_path) or os.path.getsize(file_path) <= 0:
        return {
            "status": "success",
            "total_vehicles": 0,
            "vehicles": []
        }
        

    data = pd.read_csv("vehicle_type_data.csv")

    # if vehicletype:
    #     data = data[
    #         data["vehicletype"].str.lower() == vehicletype.lower()
    #     ]
    vehicles = data.to_dict(orient="records")

    return {
        "status": "success",
        "total_vehicles": len(vehicles),
        "vehicles": vehicles
    }
@app.get("/health")
def health(request: Request):

    if not request.app.state.model_loaded:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unavailable",
                "model_loaded": False,
                "message": request.app.state.model_error
            }
        )

    return {
        "status": "healthy",
        "model_loaded": True
    }
@app.post("/generate_data")
def generate_data():
    try:
        # Fixed random seed
        np.random.seed(42)

        # Generate 500 records
        records = 500

        # Generate input features
        distance = np.random.uniform(1, 100, records)
        weight = np.random.uniform(0.5, 50, records)

        # Vehicle: 1 = Bike, 2 = Car
        vehicle = np.random.choice([1, 2], records)

        # Vehicle contribution
        vehicle_time = np.where(vehicle == 1, 10, 5)

        # Generate delivery time with feature contributions
        time = (
            10
            + distance * 2.0
            + weight * 0.3
            + vehicle_time
            + np.random.normal(0, 5, records)
        )

        # Ensure positive delivery time
        time = np.maximum(time, 1)

        # Create DataFrame
        df = pd.DataFrame({
            "distance": distance,
            "weight": weight,
            "vehicle": vehicle,
            "time": time
        })

        # Save CSV
        df.to_csv("delivery_data.csv", index=False)

        return {
                "status": "success",
                "message": "Delivery dataset generated successfully",
                "Total records:": len(df),
                "Columns": df.columns.tolist()
            }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Data generation failed: {str(e)}"
        )
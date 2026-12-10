
import pytest
import math

from fastapi.testclient import TestClient
from main import app


# Create TestClient
@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


# 1. Test Home API
def test_home(client):

    response = client.get("/")

    assert response.status_code == 200
    assert isinstance(response.json(), dict)


# 2. Test Health API
def test_health(client):

    response = client.get("/health")

    assert response.status_code == 200

    result = response.json()

    assert result["status"] == "healthy"
    assert result["model_loaded"] is True


# 3. Test Vehicles API
def test_vehicles(client):

    response = client.get("/vehicles")

    assert response.status_code == 200

    result = response.json()

    assert result["status"] == "success"
    assert "total_vehicles" in result
    assert "vehicles" in result

    assert result["total_vehicles"] == len(result["vehicles"])

    for vehicle in result["vehicles"]:
        assert "vehicle_code" in vehicle
        assert "vehicletype" in vehicle


# 4. Test Successful Prediction
def test_predict_success(client):

    payload = {
        "distance": 10,
        "weight": 5,
        "vehicle": 1
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    result = response.json()

    assert result["status"] == "success"
    assert result["distance"] == 10
    assert result["weight"] == 5
    assert result["vehicle"] == 1

    assert "predicted_delivery_time" in result
    assert math.isfinite(result["predicted_delivery_time"])
    assert result["predicted_delivery_time"] > 0

    assert result["unit"] == "minutes"


# 5. Test Invalid Distance
@pytest.mark.parametrize("distance", [0, -5, 101])
def test_invalid_distance(client, distance):

    payload = {
        "distance": distance,
        "weight": 5,
        "vehicle": 1
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


# 6. Test Invalid Weight
@pytest.mark.parametrize("weight", [0, -2, 51])
def test_invalid_weight(client, weight):

    payload = {
        "distance": 10,
        "weight": weight,
        "vehicle": 1
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


# 7. Test Invalid Vehicle
@pytest.mark.parametrize("vehicle", [0, 3, -1])
def test_invalid_vehicle(client, vehicle):

    payload = {
        "distance": 10,
        "weight": 5,
        "vehicle": vehicle
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


# 8. Test Missing Required Field
def test_missing_field(client):

    payload = {
        "distance": 10,
        "weight": 5
        # vehicle is missing
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422

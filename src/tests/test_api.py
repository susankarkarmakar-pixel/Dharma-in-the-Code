from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["model_trained"] == True

def test_evaluate_scheme_eligible():
    payload = {
        "Citizen_ID": "T001",
        "Age": 30,
        "Annual_Income_INR": 150000,
        "Occupation_Code": 1, # Farmer
        "Region": "North",
        "Number_of_Dependents": 2
    }
    response = client.post("/api/v1/evaluate-scheme", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["Citizen_ID"] == "T001"
    assert data["Is_Eligible"] == True
    assert "Eligible" in data["Message"]

def test_evaluate_scheme_not_eligible():
    payload = {
        "Citizen_ID": "T002",
        "Age": 45,
        "Annual_Income_INR": 900000,
        "Occupation_Code": 4, # Business
        "Region": "South",
        "Number_of_Dependents": 0
    }
    response = client.post("/api/v1/evaluate-scheme", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["Citizen_ID"] == "T002"
    assert data["Is_Eligible"] == False
    assert "Not eligible" in data["Message"]

def test_evaluate_scheme_invalid_input():
    payload = {
        "Citizen_ID": "T003",
        "Age": 10, # Invalid age based on Pydantic constraints
        "Annual_Income_INR": 150000,
        "Occupation_Code": 1,
        "Region": "North",
        "Number_of_Dependents": 2
    }
    response = client.post("/api/v1/evaluate-scheme", json=payload)
    assert response.status_code == 422 # Unprocessable Entity

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import pandas as pd

from src.models.beneficiary_selector import BeneficiarySelector

app = FastAPI(
    title="Dharma in the Code API",
    description="API for evaluating citizen eligibility for social welfare programs.",
    version="1.0.0"
)

# Initialize the ML model
# Ideally this would be done on startup and shared, but for simplicity here we initialize it once
selector = BeneficiarySelector()

class CitizenProfile(BaseModel):
    Citizen_ID: str = Field(..., description="Unique identifier for the citizen")
    Age: int = Field(..., ge=18, le=120, description="Age of the citizen")
    Annual_Income_INR: int = Field(..., ge=0, description="Annual income in INR")
    Occupation_Code: int = Field(..., ge=1, le=4, description="Occupation Code: 1 (Farmer), 2 (Unemployed), 3 (Salaried), 4 (Business)")
    Region: str = Field(..., description="Region of residence")
    Number_of_Dependents: int = Field(0, ge=0, description="Number of dependents")

class EligibilityResponse(BaseModel):
    Citizen_ID: str
    Is_Eligible: bool
    Message: str

@app.post("/api/v1/evaluate-scheme", response_model=EligibilityResponse)
async def evaluate_scheme(profile: CitizenProfile):
    try:
        # Convert Pydantic model to a DataFrame format expected by the model
        data = {
            "Citizen_ID": [profile.Citizen_ID],
            "Income": [profile.Annual_Income_INR],  # Note the model expects 'Income' not 'Annual_Income_INR'
            "Age": [profile.Age],
            "Occupation_Code": [profile.Occupation_Code],
            "Region": [profile.Region]
        }
        df = pd.DataFrame(data)

        # We temporarily silence the standard output from training for API response clarity
        # (Alternatively, could have trained it silently in __init__)

        # Process the single record through the beneficiary_selector
        # We need to run the prediction differently since the function currently returns a filtered dataframe.
        # Let's adapt it to check a single record if needed, but using the provided function works too:

        # Prepare features for prediction exactly as the model expects
        X_test = df[['Income', 'Age', 'Occupation_Code']]
        prediction = selector.model.predict(X_test)[0]

        is_eligible = bool(prediction == 1)

        message = "Eligible for social welfare scheme." if is_eligible else "Not eligible based on current criteria."

        return EligibilityResponse(
            Citizen_ID=profile.Citizen_ID,
            Is_Eligible=is_eligible,
            Message=message
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "ok", "model_trained": selector.is_trained}

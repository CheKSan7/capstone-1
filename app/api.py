from fastapi import FastAPI
from pydantic import BaseModel
import httpx
import os

app = FastAPI(title="Loan Application API")

ORCHESTRATOR_URL = os.environ.get("ORCHESTRATOR_URL", "http://localhost:8200/process")


@app.get("/")
def health_check():
    return {"service": "Loan Application API", "status": "ok"}


class Application(BaseModel):
    applicant_id: str
    age: int
    income: float
    employment_type: str
    credit_score: int
    loan_amount: float
    tenure_months: int
    existing_liabilities: float
    location: str = None
    application_timestamp: str = None


@app.post("/submit")
def submit(application: Application):
    # Basic validation could be added here
    with httpx.Client(timeout=15) as client:
        resp = client.post(ORCHESTRATOR_URL, json=application.dict())
        resp.raise_for_status()
        return resp.json()

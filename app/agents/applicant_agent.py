from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Applicant Profile Agent")


@app.get("/")
def health_check():
    return {"service": "Applicant Profile Agent", "status": "ok"}


class Application(BaseModel):
    applicant_id: str
    age: int
    income: float
    employment_type: str
    credit_score: int
    loan_amount: float
    tenure_months: int
    existing_liabilities: float
    location: Optional[str]
    application_timestamp: Optional[str]


@app.post("/analyze")
def analyze(app_data: Application):
    # Simple heuristic scoring for demo purposes
    income = app_data.income
    employment = app_data.employment_type.lower()
    completeness_flags = []
    if not app_data.location:
        completeness_flags.append("missing_location")

    income_stability = min(100, int((income / 1000) + (0 if employment == 'contract' else 10)))
    employment_risk = "low" if employment in ("salaried", "permanent") else "medium" if employment == "contract" else "high"

    credit_history_summary = {
        "credit_score": app_data.credit_score,
        "has_prior_defaults": app_data.credit_score < 550
    }

    return {
        "applicant_id": app_data.applicant_id,
        "income_stability_score": income_stability,
        "employment_risk": employment_risk,
        "credit_history_summary": credit_history_summary,
        "completeness_flags": completeness_flags,
    }

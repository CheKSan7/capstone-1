from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Financial Risk Agent")


@app.get("/")
def health_check():
    return {"service": "Financial Risk Agent", "status": "ok"}


class Application(BaseModel):
    applicant_id: str
    income: float
    credit_score: int
    loan_amount: float
    tenure_months: int
    existing_liabilities: float


@app.post("/analyze")
def analyze(app_data: Application):
    # Debt-to-Income Ratio
    dti = (app_data.existing_liabilities + (app_data.loan_amount / max(1, app_data.tenure_months))) / max(1, app_data.income)
    dti = round(dti, 3)

    # Credit score risk
    if app_data.credit_score >= 750:
        credit_risk = "low"
    elif app_data.credit_score >= 650:
        credit_risk = "medium"
    else:
        credit_risk = "high"

    # Loan amount risk (relative to income)
    ratio = app_data.loan_amount / max(1, app_data.income)
    if ratio < 1:
        loan_amount_risk = "low"
    elif ratio < 3:
        loan_amount_risk = "medium"
    else:
        loan_amount_risk = "high"

    anomalies = []
    if app_data.loan_amount <= 0:
        anomalies.append("invalid_loan_amount")
    if app_data.income <= 0:
        anomalies.append("invalid_income")

    return {
        "applicant_id": app_data.applicant_id,
        "dti": dti,
        "credit_risk_level": credit_risk,
        "loan_amount_risk": loan_amount_risk,
        "anomalies": anomalies,
        "reasoning": {
            "dti_logic": "(existing_liabilities + monthly_payment) / income",
            "loan_ratio": ratio,
        },
    }

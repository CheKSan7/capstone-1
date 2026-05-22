from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx
import os
from typing import Any, Dict

app = FastAPI(title="Agent Orchestrator")

AGENT_URLS = {
    "applicant": os.environ.get("APPLICANT_AGENT_URL", "http://localhost:8101/analyze"),
    "risk": os.environ.get("RISK_AGENT_URL", "http://localhost:8102/analyze"),
    "decision": os.environ.get("DECISION_AGENT_URL", "http://localhost:8103/decide"),
}


@app.get("/")
def health_check():
    return {"service": "Agent Orchestrator", "status": "ok", "agent_urls": AGENT_URLS}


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


@app.post("/process")
def process(application: Application):
    # Call Applicant Profile Agent
    try:
        with httpx.Client(timeout=10) as client:
            r1 = client.post(AGENT_URLS["applicant"], json=application.dict())
            r1.raise_for_status()
            profile = r1.json()

            r2 = client.post(AGENT_URLS["risk"], json={
                "applicant_id": application.applicant_id,
                "income": application.income,
                "credit_score": application.credit_score,
                "loan_amount": application.loan_amount,
                "tenure_months": application.tenure_months,
                "existing_liabilities": application.existing_liabilities,
            })
            r2.raise_for_status()
            risk = r2.json()

            # Call Decision Agent
            decision_payload = {
                "applicant_id": application.applicant_id,
                "applicant_profile": profile,
                "financial_risk": risk,
                "raw_application": application.dict(),
            }
            r3 = client.post(AGENT_URLS["decision"], json=decision_payload)
            r3.raise_for_status()
            decision = r3.json()

            # Compliance & Notification would normally happen here via another agent (placeholder)
            response = {
                "applicant_profile": profile,
                "financial_risk": risk,
                "decision": decision,
                "orchestration": {
                    "timestamp": application.application_timestamp
                }
            }
            return response
    except httpx.RequestError as exc:
        raise HTTPException(status_code=500, detail=str(exc))

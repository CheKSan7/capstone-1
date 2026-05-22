from fastapi import FastAPI
from pydantic import BaseModel
from typing import Any, Dict

app = FastAPI(title="Decision Synthesis Agent")


@app.get("/")
def health_check():
    return {"service": "Decision Synthesis Agent", "status": "ok"}


class DecisionInput(BaseModel):
    applicant_id: str
    applicant_profile: Dict[str, Any]
    financial_risk: Dict[str, Any]
    raw_application: Dict[str, Any]


@app.post("/decide")
def decide(payload: DecisionInput):
    profile = payload.applicant_profile
    risk = payload.financial_risk
    app_raw = payload.raw_application

    score = 0
    score += profile.get("income_stability_score", 50) / 20
    score += 20 if profile.get("employment_risk") == "low" else 5 if profile.get("employment_risk") == "medium" else 0
    score += 20 if risk.get("credit_risk_level") == "low" else 10 if risk.get("credit_risk_level") == "medium" else 0
    score -= risk.get("dti", 1) * 10

    classification = "review"
    confidence = 0.5
    reasons = []

    if risk.get("anomalies"):
        classification = "review"
        reasons.append("anomalies_detected")
    elif score >= 40 and risk.get("loan_amount_risk") == "low":
        classification = "approved"
        confidence = min(0.95, score / 60)
        reasons.append("strong_profile_and_low_loan_risk")
    elif score < 20 or risk.get("credit_risk_level") == "high":
        classification = "rejected"
        confidence = min(0.9, (30 - score) / 60 + 0.2)
        reasons.append("weak_profile_or_high_credit_risk")
    else:
        classification = "review"
        confidence = 0.6
        reasons.append("borderline_scores")

    decision = {
        "applicant_id": payload.applicant_id,
        "classification": classification,
        "risk_score": max(0, min(100, int(score * 2))),
        "confidence": round(confidence, 3),
        "key_factors": {
            "income_stability": profile.get("income_stability_score"),
            "employment_risk": profile.get("employment_risk"),
            "credit_risk_level": risk.get("credit_risk_level"),
            "dti": risk.get("dti"),
            "loan_amount_risk": risk.get("loan_amount_risk"),
        },
        "explanation": reasons,
    }

    return decision

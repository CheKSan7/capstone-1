import os
import streamlit as st
import requests
from datetime import datetime

API_URL = os.environ.get("API_URL", "http://localhost:8000/submit")

st.set_page_config(page_title="Agentic Loan Approval Demo")
st.title("Agentic AI Loan Approval — Demo")

with st.form("application_form"):
    applicant_id = st.text_input("Applicant ID", value="applicant_001")
    age = st.number_input("Age", min_value=18, max_value=100, value=30)
    income = st.number_input("Monthly Income", min_value=0.0, value=5000.0)
    employment_type = st.selectbox("Employment Type", ["salaried", "contract", "self-employed", "unemployed"])
    credit_score = st.number_input("Credit Score", min_value=300, max_value=900, value=680)
    loan_amount = st.number_input("Loan Amount", min_value=0.0, value=20000.0)
    tenure_months = st.number_input("Tenure (months)", min_value=1, value=60)
    existing_liabilities = st.number_input("Existing Monthly Liabilities", min_value=0.0, value=500.0)
    location = st.text_input("Location (optional)")
    submitted = st.form_submit_button("Submit Application")

if submitted:
    payload = {
        "applicant_id": applicant_id,
        "age": age,
        "income": income,
        "employment_type": employment_type,
        "credit_score": credit_score,
        "loan_amount": loan_amount,
        "tenure_months": tenure_months,
        "existing_liabilities": existing_liabilities,
        "location": location,
        "application_timestamp": datetime.utcnow().isoformat(),
    }
    try:
        res = requests.post(API_URL, json=payload, timeout=20)
        res.raise_for_status()
        data = res.json()
        st.success("Application processed")
        st.subheader("Decision")
        decision = data.get("decision", {})
        st.write(decision.get("classification"))
        st.write("Confidence:", decision.get("confidence"))
        st.write("Risk Score:", decision.get("risk_score"))
        st.subheader("Explanation & Key Factors")
        st.write(decision.get("key_factors"))
        st.write(decision.get("explanation"))

        st.subheader("Full Response")
        st.json(data)
    except Exception as e:
        st.error(f"Error contacting API: {e}")

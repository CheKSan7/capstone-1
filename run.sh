#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

# Use Python 3 and likely venv-managed dependencies.
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt

# Start backend services.
echo "Starting backend services..."
python3 -m uvicorn app.agents.applicant_agent:app --host 0.0.0.0 --port 8101 --reload &
python3 -m uvicorn app.agents.risk_agent:app --host 0.0.0.0 --port 8102 --reload &
python3 -m uvicorn app.agents.decision_agent:app --host 0.0.0.0 --port 8103 --reload &
python3 -m uvicorn app.orchestrator:app --host 0.0.0.0 --port 8200 --reload &
python3 -m uvicorn app.api:app --host 0.0.0.0 --port 8000 --reload &

# Start Streamlit UI in the foreground so the script shows logs.
export STREAMLIT_SERVER_ADDRESS="0.0.0.0"
export STREAMLIT_SERVER_PORT="8501"

echo "Starting Streamlit UI..."
streamlit run streamlit_app.py --server.address "$STREAMLIT_SERVER_ADDRESS" --server.port "$STREAMLIT_SERVER_PORT"

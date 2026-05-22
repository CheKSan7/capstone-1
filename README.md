# capstone-1

Agentic AI Intelligent Loan Approval System — example microservices + Streamlit UI.

Run instructions (Ubuntu / VS Code):

1. Install dependencies:

```bash
cd /workspaces/capstone-1
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

2. Start the app using the helper script:

```bash
./run.sh
```

This will launch all backend services and the Streamlit UI.

3. Open the Streamlit UI:

- Local Ubuntu machine: `http://localhost:8501`
- VS Code Remote / container: forward port `8501` and open the forwarded address.

If you want to run services manually, use these commands in separate terminals:

```bash
python3 -m uvicorn app.agents.applicant_agent:app --host 0.0.0.0 --port 8101 --reload
python3 -m uvicorn app.agents.risk_agent:app --host 0.0.0.0 --port 8102 --reload
python3 -m uvicorn app.agents.decision_agent:app --host 0.0.0.0 --port 8103 --reload
python3 -m uvicorn app.orchestrator:app --host 0.0.0.0 --port 8200 --reload
python3 -m uvicorn app.api:app --host 0.0.0.0 --port 8000 --reload
streamlit run streamlit_app.py --server.address 0.0.0.0 --server.port 8501
```

This repository contains example implementations for a multi-agent loan approval pipeline. The architecture is simulated locally using FastAPI services. LangGraph / MCP integration points are documented as placeholders.
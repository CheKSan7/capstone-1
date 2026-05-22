Agentic AI Loan Approval — Architecture Notes

This demo implements a simplified multi-agent pipeline locally using FastAPI services. It is intended as a prototype for the full architecture described in the case study.

Components in this repo:

- `app/agents/applicant_agent.py` — Applicant Profile Agent (simulated MCP server).
- `app/agents/risk_agent.py` — Financial Risk Analysis Agent (simulated MCP server).
- `app/agents/decision_agent.py` — Decision Synthesis Agent (simulated MCP server).
- `app/orchestrator.py` — Orchestration layer (synchronous HTTP-based orchestration). Replaceable with LangGraph workflows.
- `app/api.py` — Presentation-facing microservice that validates and forwards applications to the orchestrator.
- `streamlit_app.py` — Streamlit UI for submitting applications and viewing decisions.

Integration points to replace with full Agentic stack:

- LangGraph: Replace `app/orchestrator.py` with a LangGraph workflow that invokes agent endpoints via MCP connectors. Use LangGraph to model state, retries, conditional branching, and explainability hooks.
- MCP (FastMCP): Each agent currently exposes a REST `/analyze` or `/decide` endpoint. To adopt MCP, host an MCP server per agent and register the agent handlers to accept MCP messages. The orchestrator should use the MCP client SDK for standardized messages.
- LLM integration: The `decision_agent` currently synthesizes decisions using heuristics. Swap in calls to Anthropic Claude (via Agent SDK) in `decision_agent` or in a dedicated `explainability_agent` for natural-language explanations and audit logs.

Security, auditing and production readiness:

- Add authentication (mTLS or token-based) between services.
- Persist inputs, agent outputs, and decisions to an append-only audit store.
- Add a Compliance & Notification agent to log actions and emit notifications (webhooks, emails).

This repo is a starting point for live evaluation and modification during interviews.

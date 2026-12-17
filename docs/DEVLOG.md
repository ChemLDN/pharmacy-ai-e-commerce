# Developer Progress Log — Pharmacy AI E-Commerce

## 2026-12-17 — Day 1 & 2: Linux Setup, GitHub Second Brain & Layer 2 Gemini RAG Concierge
- **What I built:** Installed Ubuntu Linux (WSL2) on Windows, initialized and authenticated `ChemLDN/pharmacy-ai-e-commerce` on GitHub, built a project Second Brain (`docs/` + `PROJECT_CONTEXT.md`), configured a Python `venv`, and created a FastAPI backend (`app/main.py`) powered by a Hybrid AI Safety & Commerce engine (`app/services/ai_guardrails.py`) combining deterministic red-flag circuit breakers with `gemini-3.5-flash-lite` structured outputs grounded in verified UK pharmacy knowledge base files (`docs/kb/`).
- **Skills learned:** Ubuntu CLI navigation (`cd`, `~`, `sed`), Git commit authoring and history amending, GitHub CLI (`gh`) authentication, Python `venv` isolation, `.env` API key security, Pydantic structured outputs (`ActionCardType`), and live API testing via Uvicorn & Swagger UI (`/docs`).
- **Next step:** Build the adaptive mobile/desktop conversational storefront UI (`app/templates/index.html`) so customers can chat and click interactive `action_card` workflows directly in the browser.

# Project Context: Pharmacy AI E-Commerce (ChemLDN)

## Overview
- **Goal:** Build a £0, open-source Python & AI proof-of-concept demonstrating an adaptive conversational storefront for a GPhC-registered Central London private pharmacy.
- **Commercial Model:** B2B SaaS / Managed Tech Platform (no NHS contracts; partner pharmacy holds GPhC dispensing liability).
- **Core Workflows:**
  1. Pharmacy (P) medicines with mandatory pre-sale clinical questionnaires.
  2. Private prescription uploads (electronic tokens + physical paper verification).
  3. Pharmacy-owned private Patient Group Directions (PGDs) with versioned audit logging.
  4. Central London same-day courier & GB tracked cold-chain logistics.
  5. Guardrailed 24/7 AI Concierge (drives compliant conversion; escalates clinical red flags).

## Tech Stack
- **OS:** Ubuntu Linux (WSL2 on Windows)
- **Backend:** Python 3, FastAPI, Pydantic, Pytest
- **Frontend:** Adaptive mobile-first UI (Jinja2 + HTMX + Tailwind CSS)
- **AI Layer:** Free-tier LLM API (Gemini / Groq) with deterministic red-flag circuit breakers

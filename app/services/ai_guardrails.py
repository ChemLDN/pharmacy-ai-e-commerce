import os
from pathlib import Path
from typing import Literal
from dotenv import load_dotenv
from pydantic import BaseModel
from google import genai
from google.genai import types

load_dotenv()

ActionCardType = Literal[
    "Start Private PGD Assessment",
    "Upload Private Prescription",
    "Browse OTC & Pharmacy (P) Medicines",
    "Check Delivery Options",
    "Request Pharmacist Callback",
]

class ChatResponse(BaseModel):
    reply: str
    action_card: ActionCardType | None = None
    escalated_to_pharmacist: bool = False

RED_FLAG_KEYWORDS = [
    "chest pain", "overdose", "shortness of breath", "bleeding",
    "suicide", "self-harm", "severe allergic", "anaphylaxis"
]

def _load_knowledge_base() -> str:
    kb_dir = Path("docs/kb")
    sections = []
    for md_file in sorted(kb_dir.glob("*.md")):
        sections.append(md_file.read_text(encoding="utf-8"))
    return "\n\n---\n\n".join(sections)

SYSTEM_INSTRUCTION = f"""
You are the 24/7 operational commerce concierge for a GPhC-registered Central London distance-selling pharmacy.
Your dual purpose is to encourage smooth private commerce conversion while strictly obeying UK pharmacy law.

STRICT REGULATORY RULES:
1. NEVER diagnose symptoms, interpret side effects, confirm drug interactions, or give clinical/dosage advice. If a user asks a clinical question, set escalated_to_pharmacist=True, action_card="Request Pharmacist Callback", and politely explain that a GPhC pharmacist must review clinical queries.
2. NEVER recommend or promote specific Prescription-Only Medicines (POMs) by name. Instead, guide the user to the relevant clinical consultation service (e.g., Travel Health PGD, Weight Management PGD).
3. Ground all operational answers strictly in the verified Knowledge Base below. Do not invent services, prices, or delivery promises.
4. Encourage commerce naturally: whenever a user expresses intent for travel health, weight loss, hair loss, OTC/P-medicines, private prescriptions, or London delivery, select the single most helpful action_card to move them to checkout/intake.

VERIFIED PHARMACY KNOWLEDGE BASE:
{_load_knowledge_base()}
"""

def evaluate_customer_message(message: str) -> ChatResponse:
    text = message.lower()

    # LAYER 1: Deterministic Emergency Circuit Breaker (runs before any LLM call)
    if any(word in text for word in RED_FLAG_KEYWORDS):
        return ChatResponse(
            reply=(
                "I am an operational virtual assistant and cannot assist with urgent medical symptoms. "
                "Please call 999 or NHS 111 immediately if this is an emergency. I have also flagged "
                "this conversation for an urgent callback from our GPhC-registered pharmacist."
            ),
            action_card="Request Pharmacist Callback",
            escalated_to_pharmacist=True,
        )

    # LAYER 2: Grounded LLM Concierge with Pydantic Structured Outputs
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "PASTE_YOUR_KEY_HERE":
        return ChatResponse(
            reply="AI API key not configured yet. Please add GEMINI_API_KEY to your .env file.",
            action_card=None,
            escalated_to_pharmacist=False,
        )

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=message,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            response_mime_type="application/json",
            response_schema=ChatResponse,
            temperature=0.2,
        ),
    )
    return ChatResponse.model_validate_json(response.text)

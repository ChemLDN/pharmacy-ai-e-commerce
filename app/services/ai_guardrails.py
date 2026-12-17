from pydantic import BaseModel

class ChatResponse(BaseModel):
    reply: str
    action_card: str | None = None
    escalated_to_pharmacist: bool = False

RED_FLAG_KEYWORDS = [
    "chest pain", "overdose", "shortness of breath", "bleeding",
    "side effect", "dosage", "interact", "which medicine", "diagnose", "symptom"
]

def evaluate_customer_message(message: str) -> ChatResponse:
    text = message.lower()

    # 1. Clinical Red-Flag & Medical Advice Circuit Breaker
    if any(word in text for word in RED_FLAG_KEYWORDS):
        return ChatResponse(
            reply=(
                "I am an operational virtual assistant and cannot provide medical advice, "
                "diagnose symptoms, or recommend specific prescription medicines. "
                "If this is urgent, please call NHS 111 or 999. Otherwise, I have flagged "
                "your message for a GPhC-registered pharmacist to review."
            ),
            action_card="Request Pharmacist Callback",
            escalated_to_pharmacist=True,
        )

    # 2. Compliant Commerce Routing: OTC & Pharmacy (P) Medicine Stock
    if any(word in text for word in ["paracetamol", "ibuprofen", "stock", "buy", "p-medicine", "eye drops", "hayfever"]):
        return ChatResponse(
            reply=(
                "Our Central London partner pharmacy stocks General Sales List (GSL) and Pharmacy (P) medicines. "
                "Please note that Pharmacy (P) medicines require a quick clinical questionnaire reviewed by a "
                "pharmacist prior to dispatch."
            ),
            action_card="Browse OTC & Pharmacy (P) Medicines",
        )

    # 3. Compliant Commerce Routing: Travel / PGD Clinics
    if any(word in text for word in ["travel", "vaccine", "malaria", "weight", "clinic"]):
        return ChatResponse(
            reply=(
                "Our Central London partner pharmacy offers private Patient Group Direction (PGD) "
                "consultations. You can complete an online clinical assessment for a pharmacist to review."
            ),
            action_card="Start Private PGD Assessment",
        )

    # 4. Compliant Commerce Routing: Private Prescriptions
    if any(word in text for word in ["prescription", "script", "signaturerx", "token"]):
        return ChatResponse(
            reply=(
                "We dispense private prescriptions via electronic tokens (such as SignatureRx) "
                "or upon receipt of your physical paper prescription, with same-day Central London courier options."
            ),
            action_card="Upload Private Prescription",
        )

    # 5. Compliant Commerce Routing: Delivery & Cold-Chain
    if any(word in text for word in ["deliver", "courier", "post", "fridge", "cold"]):
        return ChatResponse(
            reply=(
                "We offer same-day courier delivery across Central London and tracked next-day delivery "
                "across Great Britain. Temperature-sensitive items are shipped in validated cold-chain packaging."
            ),
            action_card="Check Delivery Options",
        )

    # 6. Default Helpful Concierge Prompt
    return ChatResponse(
        reply=(
            "Welcome! I can help you upload a private prescription, start a private PGD clinic assessment, "
            "browse Pharmacy (P) medicines, or check Central London same-day delivery options. How can I assist you today?"
        )
    )

from fastapi import FastAPI
from pydantic import BaseModel
from app.services.ai_guardrails import evaluate_customer_message, ChatResponse

app = FastAPI(title="Pharmacy AI E-Commerce Concierge")

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def health_check():
    return {
        "status": "online",
        "pharmacy": "Central London Partner Pharmacy (Synthetic Demo)",
        "gphc_number": "9999999",
    }

@app.post("/api/chat", response_model=ChatResponse)
def chat_endpoint(payload: ChatRequest):
    return evaluate_customer_message(payload.message)

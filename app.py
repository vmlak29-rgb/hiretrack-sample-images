from fastapi import FastAPI
from document_verification.verifier import verify_document
from chatbot.chatbot import chat_reply

app = FastAPI(title="HireTrack AI Service")

# ---------- HEALTH CHECK ----------
@app.get("/health")
def health():
    return {"status": "ok"}

# ---------- DOCUMENT VERIFICATION ----------
@app.post("/verify-document")
def verify(data: dict):
    return verify_document(data)

# ---------- CHATBOT ----------
@app.post("/chat")
def chat(data: dict):
    return chat_reply(data["message"])

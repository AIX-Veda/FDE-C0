"""Build 1: the Support Bot as an API.
Run from the support_bot folder:  uvicorn app.api:app --reload
Then open http://localhost:8000/docs
"""
from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.faqs import load_faqs, search_faqs
from app.settings import FAQ_PATH

app = FastAPI(title="Support Bot")
FAQS = load_faqs(FAQ_PATH)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)


class ChatResponse(BaseModel):
    reply: str
    sources: list[int] = []


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/faqs/search")
def search(q: str, limit: int = 5) -> list[dict]:
    return search_faqs(q, FAQS, limit)


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest) -> ChatResponse:
    hits = search_faqs(req.message, FAQS, limit=1)
    if not hits:
        return ChatResponse(reply="Sorry, I don't know yet")
    return ChatResponse(reply=hits[0]["answer"], sources=[hits[0]["id"]])

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Support Bot")

FAQS = [
    {"id": 1, "question": "How do I request a refund?", "answer": "Go to Orders, choose the item and click Request refund."},
    {"id": 3, "question": "Where is my order?", "answer": "Open Orders and click Track."},
]


def search_faqs(query: str, faqs: list[dict], limit: int = 5) -> list[dict]:
    q = query.lower()
    return [f for f in faqs if q in f["question"].lower() or q in f["answer"].lower()][:limit]


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)
    conversation_id: str | None = None


class ChatResponse(BaseModel):
    reply: str
    sources: list[int] = []


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest) -> ChatResponse:
    hits = search_faqs(req.message, FAQS, limit=1)
    if not hits:
        return ChatResponse(reply="Sorry, I don't know yet")
    return ChatResponse(reply=hits[0]["answer"], sources=[hits[0]["id"]])

# Try in /docs:  {"message": "refund"}   then   {"message": ""}  -> 422

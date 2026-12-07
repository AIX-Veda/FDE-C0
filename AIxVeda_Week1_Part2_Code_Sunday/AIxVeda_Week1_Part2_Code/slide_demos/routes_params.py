from fastapi import FastAPI, HTTPException

app = FastAPI(title="Support Bot")

FAQS = [
    {"id": 1, "question": "How do I request a refund?", "answer": "Go to Orders, choose the item and click Request refund."},
    {"id": 2, "question": "When will my refund arrive?", "answer": "5-7 business days."},
    {"id": 3, "question": "Where is my order?", "answer": "Open Orders and click Track."},
]


def search_faqs(query: str, faqs: list[dict], limit: int = 5) -> list[dict]:
    q = query.lower()
    return [f for f in faqs if q in f["question"].lower() or q in f["answer"].lower()][:limit]


@app.get("/faqs/search")                      # query parameters
def search(q: str, limit: int = 5) -> list[dict]:
    return search_faqs(q, FAQS, limit)


@app.get("/faqs/{faq_id}")                    # path parameter
def get_faq(faq_id: int) -> dict:             # "3" becomes 3, "abc" gives 422
    for f in FAQS:
        if f["id"] == faq_id:
            return f
    raise HTTPException(status_code=404, detail="FAQ not found")

# Try:  /faqs/3   /faqs/abc   /faqs/search?q=refund&limit=1
# Gotcha: move the /faqs/search route BELOW /faqs/{faq_id} and see what breaks.

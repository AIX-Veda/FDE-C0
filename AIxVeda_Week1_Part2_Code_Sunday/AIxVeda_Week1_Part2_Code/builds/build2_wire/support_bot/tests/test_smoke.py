"""Smoke test: is every endpoint alive and the right shape? (Example of what a coding agent should write.)
Run from the support_bot folder:  pytest -q
"""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_info():
    r = client.get("/info")
    assert r.status_code == 200
    assert "app" in r.json()


def test_search_returns_list():
    r = client.get("/faqs/search", params={"q": "refund", "limit": 2})
    assert r.status_code == 200
    body = r.json()
    assert isinstance(body, list) and 1 <= len(body) <= 2
    assert {"id", "question", "answer"} <= set(body[0])


def test_search_requires_q():
    assert client.get("/faqs/search").status_code == 422


def test_get_faq_found_and_missing():
    ok = client.get("/faqs/3")
    assert ok.status_code == 200 and ok.json()["id"] == 3
    assert client.get("/faqs/9999").status_code == 404
    assert client.get("/faqs/abc").status_code == 422


def test_chat_answers_and_cites_source():
    r = client.post("/chat", json={"message": "refund"})
    assert r.status_code == 200
    body = r.json()
    assert body["reply"] and body["sources"]


def test_chat_unknown_question():
    r = client.post("/chat", json={"message": "zzzzqqq"})
    assert r.status_code == 200
    assert r.json() == {"reply": "Sorry, I don't know yet", "sources": []}


def test_chat_empty_message_is_422():
    assert client.post("/chat", json={"message": ""}).status_code == 422


def test_chat_stream_ends_with_done():
    r = client.get("/chat/stream", params={"q": "order"})
    assert r.status_code == 200
    assert r.headers["content-type"].startswith("text/event-stream")
    assert r.text.strip().endswith("data: [DONE]")


def test_request_id_header_present():
    assert client.get("/health").headers.get("x-request-id")

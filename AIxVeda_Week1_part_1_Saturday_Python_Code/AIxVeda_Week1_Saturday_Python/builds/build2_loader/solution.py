"""Build 2 · Typed FAQ loader + message scanner (slide 25) · SOLUTION"""
import json
import re
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"

ORDER_ID = re.compile(r"ORD-\d{5}")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")


def load_faqs(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def search_faqs(query: str, faqs: list[dict]) -> list[dict]:
    q = query.lower()
    return [f for f in faqs if q in f["question"].lower()]


def extract_ids(message: str) -> dict:
    return {
        "order_ids": ORDER_ID.findall(message),
        "emails": EMAIL.findall(message),
    }


if __name__ == "__main__":
    faqs = load_faqs(DATA / "faqs.json")
    for faq in search_faqs("refund", faqs):
        print(faq["id"], faq["question"])
    print(extract_ids("Order ORD-48213 never arrived. Email me: priya@example.com"))

"""Build 2 · Typed FAQ loader + message scanner (slide 25) · STARTER

Steps
1. Write load_faqs(path: str) -> list[dict] that reads data/faqs.json
2. Move your search into search_faqs(query: str, faqs: list[dict]) -> list[dict]
3. Write extract_ids(message: str) -> dict that finds order IDs and emails with regex

Expected output:
{"order_ids": ["ORD-48213"], "emails": ["priya@example.com"]}
"""
import json  # noqa: F401
import re  # noqa: F401
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"


def load_faqs(path: str) -> list[dict]:
    # TODO 1: open the file with `with open(...)` and return json.load(f)
    ...


def search_faqs(query: str, faqs: list[dict]) -> list[dict]:
    # TODO 2: return the FAQs whose question contains the query (case-insensitive)
    ...


def extract_ids(message: str) -> dict:
    # TODO 3: use re.findall with r"ORD-\d{5}" and r"[\w.+-]+@[\w-]+\.[\w.]+"
    ...


if __name__ == "__main__":
    faqs = load_faqs(DATA / "faqs.json")
    print(search_faqs("refund", faqs))
    print(extract_ids("Order ORD-48213 never arrived. Email me: priya@example.com"))

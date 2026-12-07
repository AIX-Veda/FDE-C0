"""Load and search FAQs, and pull IDs out of customer messages."""
import json
import re
from pathlib import Path

ORDER_ID = re.compile(r"ORD-\d{5}")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")


def load_faqs(path: str | Path) -> list[dict]:
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Missing file: {path}")
        return []
    except json.JSONDecodeError as e:
        print(f"Broken JSON in {path}: {e}")
        return []


def search_faqs(query: str, faqs: list[dict], limit: int = 5) -> list[dict]:
    q = query.lower()
    hits = [f for f in faqs
            if q in f["question"].lower() or q in f["answer"].lower()]
    return hits[:limit]


def extract_ids(message: str) -> dict:
    return {"order_ids": ORDER_ID.findall(message), "emails": EMAIL.findall(message)}

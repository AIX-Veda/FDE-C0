"""Shared helpers for the slide demos: project paths and sample data."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent      # the course folder
DATA = ROOT / "data"

if str(ROOT) not in sys.path:                        # lets demos import faqs_data.py
    sys.path.insert(0, str(ROOT))


def load_sample_faqs() -> list[dict]:
    with open(DATA / "faqs.json", encoding="utf-8") as f:
        return json.load(f)


SAMPLE_TICKETS = [
    {"id": 101, "subject": "Refund not received", "status": "open", "priority": "normal", "created_at": "2026-12-01T10:15"},
    {"id": 102, "subject": "Wrong item delivered", "status": "closed", "priority": "normal", "created_at": "2026-12-02T09:00"},
    {"id": 103, "subject": "Cannot log in", "status": "open", "priority": "normal", "created_at": "2026-11-28T14:30"},
    {"id": 104, "subject": "Payment failed twice", "status": "open", "priority": "urgent", "created_at": "2026-12-03T18:45"},
    {"id": 105, "subject": "Change delivery address", "status": "open", "priority": "low", "created_at": "2026-12-04T11:20"},
]

"""Slide 24 · Files and data formats: text, JSON, CSV, pathlib."""
import csv
import json
from pathlib import Path

from _common import DATA, ROOT

# JSON: read
with open(DATA / "faqs.json", encoding="utf-8") as f:   # file closes itself
    faqs = json.load(f)
print("FAQs loaded:", len(faqs))

# CSV: every row becomes a dict
with open(DATA / "tickets.csv", newline="", encoding="utf-8") as f:
    tickets = list(csv.DictReader(f))
print("First ticket:", tickets[0])

# Write JSON and a text file into an output folder
out = ROOT / "output"
out.mkdir(exist_ok=True)
urgent = [t for t in tickets if t["priority"] == "urgent"]
with open(out / "urgent_tickets.json", "w", encoding="utf-8") as f:
    json.dump(urgent, f, indent=2)
(out / "notes.txt").write_text("Urgent tickets exported.\n", encoding="utf-8")
print("Wrote:", sorted(p.name for p in out.iterdir()))

# pathlib builds paths that work on Mac, Linux and Windows
print(Path("data") / "faqs.json")

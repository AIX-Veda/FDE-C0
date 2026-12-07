"""Slide 12 · Comprehensions: same result, one line."""
from _common import load_sample_faqs

faqs = load_sample_faqs()

# Loop
matches = []
for f in faqs:
    if "refund" in f["question"].lower():
        matches.append(f["question"])
print("loop         :", matches)

# Comprehension
matches = [f["question"] for f in faqs if "refund" in f["question"].lower()]
print("comprehension:", matches)

# Dict comprehension
by_id = {f["id"]: f for f in faqs}
print("by_id[3]     :", by_id[3]["question"])

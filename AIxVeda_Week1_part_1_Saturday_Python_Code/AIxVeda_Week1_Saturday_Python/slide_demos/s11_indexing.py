"""Slide 11 · Indexing, slicing and sorting."""
from _common import SAMPLE_TICKETS as tickets, load_sample_faqs

faqs = load_sample_faqs()
faq = faqs[0]

print(faqs[0]["question"])          # first
print(faqs[-1]["question"])         # last
print([f["id"] for f in faqs[1:4]]) # items 1, 2, 3
print(faq["question"])              # dict lookup
print(faq.get("tags", []))          # safe lookup with a default
print(faq.get("owner", "nobody"))   # missing key -> default, no KeyError

newest_first = sorted(tickets, key=lambda t: t["created_at"], reverse=True)
print([t["id"] for t in newest_first])

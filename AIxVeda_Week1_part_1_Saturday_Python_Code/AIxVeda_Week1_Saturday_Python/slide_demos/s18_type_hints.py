"""Slide 18 · Type hints."""
from _common import load_sample_faqs


def search_faqs(
    query: str,
    faqs: list[dict],
    limit: int = 5,
) -> list[dict]:
    q = query.lower()
    hits = [f for f in faqs
            if q in f["question"].lower()]
    return hits[:limit]


faqs = load_sample_faqs()
for faq in search_faqs("refund", faqs):
    print(faq["id"], faq["question"])

# Type hints are readable at runtime too: this is what LLM tool-calling SDKs read
print(search_faqs.__annotations__)

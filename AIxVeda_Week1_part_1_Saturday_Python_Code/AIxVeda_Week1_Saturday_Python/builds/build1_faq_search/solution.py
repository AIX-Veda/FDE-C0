"""Build 1 · Search 10 FAQs by keyword (slide 14) · SOLUTION"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from faqs_data import FAQS  # noqa: E402

keyword = "refund"

# 2. Loop version
print("Loop:")
for faq in FAQS:
    if keyword in faq["question"].lower():
        print(" -", faq["question"])

# 3. List comprehension version
matches = [faq["question"] for faq in FAQS if keyword in faq["question"].lower()]
print("Comprehension:", matches)
print(f'search("{keyword}") -> {len(matches)} matching questions')

# 4. Bonus: also search the answer field
both = [f["question"] for f in FAQS
        if keyword in f["question"].lower() or keyword in f["answer"].lower()]
print("Question or answer:", both)

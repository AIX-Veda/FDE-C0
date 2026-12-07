"""Build 1 · Search 10 FAQs by keyword (slide 14) · STARTER

Steps
1. FAQS (imported below) holds 10 FAQs as a list of dicts.
2. Write a loop that prints every FAQ whose question contains a keyword.
3. Rewrite it as a list comprehension.
4. Bonus: also search the "answer" field.

Expected output: search("refund") finds 2 matching questions.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from faqs_data import FAQS  # noqa: E402

keyword = "refund"

# TODO 2: loop version
# for faq in FAQS:
#     ...

# TODO 3: list comprehension version
# matches = [...]
# print(matches)

# TODO 4 (bonus): also search faq["answer"]

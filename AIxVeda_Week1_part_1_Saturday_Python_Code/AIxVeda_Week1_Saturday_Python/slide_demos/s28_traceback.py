"""Slide 28 · How to read a traceback.

This file CRASHES ON PURPOSE. Run it and read the traceback bottom-up:
  1. last line = error type + message
  2. lines above = where in your code
The bug: "faq.json" instead of "faqs.json".
"""
import json


def load_faqs(path):
    with open(path) as f:
        return json.load(f)


faqs = load_faqs("data/faq.json")

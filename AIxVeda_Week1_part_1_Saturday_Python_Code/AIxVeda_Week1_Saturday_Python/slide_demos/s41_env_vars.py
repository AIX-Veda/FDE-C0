"""Slide 41 · .env and environment variables.

Before running: copy `.env.example` to `.env` in the course folder.
Without a .env file the defaults below are used, so this still runs.
"""
import os

from dotenv import load_dotenv

from _common import ROOT

load_dotenv(ROOT / ".env")
app_name = os.getenv("APP_NAME", "dev")
faq_path = os.getenv("FAQ_PATH", "data/faqs.json")

print("APP_NAME =", app_name)
print("FAQ_PATH =", faq_path)
print(".env found:", (ROOT / ".env").exists())

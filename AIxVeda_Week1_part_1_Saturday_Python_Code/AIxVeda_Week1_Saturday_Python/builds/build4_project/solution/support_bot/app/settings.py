"""Settings read from .env (with safe defaults)."""
import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

APP_NAME = os.getenv("APP_NAME", "support-bot")
FAQ_PATH = PROJECT_ROOT / os.getenv("FAQ_PATH", "data/faqs.json")

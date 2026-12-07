"""Settings, read from .env. Use get_settings() with Depends()."""
from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=PROJECT_ROOT / ".env", extra="ignore")

    app_name: str = "support-bot"
    faq_path: str = "data/faqs.json"
    cors_origins: list[str] = ["http://localhost:8501"]      # Streamlit UI in Part 3

    @property
    def faq_file(self) -> Path:
        return PROJECT_ROOT / self.faq_path


@lru_cache
def get_settings() -> Settings:
    return Settings()

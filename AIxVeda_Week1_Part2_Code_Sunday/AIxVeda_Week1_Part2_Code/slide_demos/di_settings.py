from functools import lru_cache

from fastapi import Depends, FastAPI
from pydantic_settings import BaseSettings

app = FastAPI(title="Support Bot")


class Settings(BaseSettings):
    model_config = {"env_file": ".env"}
    app_name: str = "support-bot"
    faq_path: str = "data/faqs.json"


@lru_cache
def get_settings() -> Settings:
    return Settings()


@app.get("/info")
def info(
    s: Settings = Depends(get_settings),
) -> dict:
    return {"app": s.app_name}

# Try:  APP_NAME=demo uvicorn di_settings:app    (Mac / WSL)  then open /info

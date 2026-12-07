"""Business logic. Routers call these functions. They know nothing about HTTP."""
from fastapi import Depends

from app.config import Settings, get_settings
from app.faqs import load_faqs, search_faqs

_cache: dict[str, list[dict]] = {}


def get_faqs(settings: Settings = Depends(get_settings)) -> list[dict]:
    """Dependency: load the FAQ file once and reuse it."""
    key = str(settings.faq_file)
    if key not in _cache:
        _cache[key] = load_faqs(settings.faq_file)
    return _cache[key]


def best_match(message: str, faqs: list[dict]) -> dict | None:
    """Try the whole message first, then each longer word on its own."""
    hits = search_faqs(message, faqs, limit=1)
    if hits:
        return hits[0]
    for word in message.lower().replace("?", " ").split():
        if len(word) > 3:
            hits = search_faqs(word, faqs, limit=1)
            if hits:
                return hits[0]
    return None


def answer_for(message: str, faqs: list[dict]) -> tuple[str, list[int]]:
    faq = best_match(message, faqs)
    if faq is None:
        return "Sorry, I don't know yet", []
    return faq["answer"], [faq["id"]]


def log_conversation(message: str, reply: str) -> None:
    """Runs AFTER the response is sent (BackgroundTasks). A file today, a database in Part 3."""
    from pathlib import Path
    log = Path(__file__).resolve().parent.parent.parent / "logs" / "conversations.log"
    log.parent.mkdir(exist_ok=True)
    with open(log, "a", encoding="utf-8") as f:
        f.write(f"{message!r} -> {reply!r}\n")

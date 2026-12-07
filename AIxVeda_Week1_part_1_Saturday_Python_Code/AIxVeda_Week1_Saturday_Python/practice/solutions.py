"""Practice set · solutions."""
import asyncio
import time

from pydantic import BaseModel, Field, ValidationError


# 1. Lists
def open_ticket_ids(tickets: list[dict]) -> list[int]:
    return [t["id"] for t in tickets if t["status"] == "open"]


# 2. Dicts
def count_tags(faqs: list[dict]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for faq in faqs:
        for tag in faq.get("tags", []):
            counts[tag] = counts.get(tag, 0) + 1
    return counts


# 3. Functions
def preview(text: str, limit: int = 5) -> str:
    words = text.split()
    short = " ".join(words[:limit])
    return short + "..." if len(words) > limit else short


# 4. Pydantic
class TicketIn(BaseModel):
    subject: str = Field(min_length=1)
    priority: int = Field(ge=1, le=5)


# 5. Async
async def fetch(name: str) -> str:
    await asyncio.sleep(0.5)
    return name.upper()


async def fetch_all(names: list[str]) -> list[str]:
    return list(await asyncio.gather(*(fetch(n) for n in names)))


def check(label, ok):
    print(f"{'PASS' if ok else 'FAIL'}  {label}")


if __name__ == "__main__":
    tickets = [{"id": 1, "status": "open"}, {"id": 2, "status": "closed"}, {"id": 3, "status": "open"}]
    check("1 open_ticket_ids", open_ticket_ids(tickets) == [1, 3])
    check("2 count_tags", count_tags([{"tags": ["a", "b"]}, {"tags": ["a"]}]) == {"a": 2, "b": 1})
    check("3 preview short", preview("hello world") == "hello world")
    check("3 preview cut", preview("one two three four five six seven", 3) == "one two three...")
    try:
        TicketIn(subject="", priority=9)
        check("4 TicketIn rejects bad data", False)
    except ValidationError:
        check("4 TicketIn rejects bad data", True)
    start = time.perf_counter()
    result = asyncio.run(fetch_all(["a", "b", "c"]))
    check(f"5 fetch_all ({time.perf_counter() - start:.1f}s, not 1.5s)", result == ["A", "B", "C"])

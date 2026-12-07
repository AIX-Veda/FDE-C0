"""Practice set · 5 short exercises (homework before Sunday).

Fill in each function, then run this file. Every exercise prints PASS or FAIL.
Solutions are in solutions.py (try first!).
"""
import asyncio

from pydantic import BaseModel, Field, ValidationError  # noqa: F401


# 1. Lists: return the ids of tickets whose status is "open", in the same order.
def open_ticket_ids(tickets: list[dict]) -> list[int]:
    ...


# 2. Dicts: count how many FAQs carry each tag.
#    [{"tags": ["a", "b"]}, {"tags": ["a"]}]  ->  {"a": 2, "b": 1}
def count_tags(faqs: list[dict]) -> dict[str, int]:
    ...


# 3. Functions: return the first `limit` words of `text`, joined by spaces,
#    with "..." added only when words were cut off.
def preview(text: str, limit: int = 5) -> str:
    ...


# 4. Pydantic: complete this model so that priority must be 1-5 and subject can't be empty.
class TicketIn(BaseModel):
    subject: str
    priority: int


# 5. Async: run fetch() for every name at the same time and return the results in order.
async def fetch(name: str) -> str:
    await asyncio.sleep(0.5)
    return name.upper()


async def fetch_all(names: list[str]) -> list[str]:
    ...


# ---------- checks (don't edit below) ----------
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
    check("5 fetch_all", asyncio.run(fetch_all(["a", "b", "c"])) == ["A", "B", "C"])

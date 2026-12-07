"""Entry point. Run from the support_bot folder with:  python -m app.cli_demo"""
import asyncio
import time

from pydantic import ValidationError

from app.faqs import extract_ids, load_faqs, search_faqs
from app.models import Customer, Ticket
from app.settings import APP_NAME, FAQ_PATH


async def fake_api_call(name: str) -> str:
    await asyncio.sleep(2)        # pretend: an LLM or API call
    return f"{name} done"


async def compare_timings() -> None:
    start = time.perf_counter()
    for name in ("A", "B", "C"):
        await fake_api_call(name)
    print(f"sequential: {time.perf_counter() - start:.1f}s")

    start = time.perf_counter()
    await asyncio.gather(fake_api_call("A"), fake_api_call("B"), fake_api_call("C"))
    print(f"async:      {time.perf_counter() - start:.1f}s")


def main() -> None:
    print(f"== {APP_NAME} ==")

    faqs = load_faqs(FAQ_PATH)
    print(f"Loaded {len(faqs)} FAQs from {FAQ_PATH.name}")
    for faq in search_faqs("refund", faqs):
        print(" -", faq["question"])

    print(extract_ids("Order ORD-48213 never arrived. Email me: priya@example.com"))

    print(Ticket(id=1, subject="Refund not received", tags=["refund"]))
    try:
        Customer(name="", email="a@b.com", age=-5)
    except ValidationError as e:
        print(f"Customer rejected: {e.error_count()} validation errors")

    asyncio.run(compare_timings())


if __name__ == "__main__":
    main()

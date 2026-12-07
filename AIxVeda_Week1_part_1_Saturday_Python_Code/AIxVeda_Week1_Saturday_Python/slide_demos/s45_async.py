"""Slide 43 + 45 · Sync vs async, and async / await basics."""
import asyncio
import time


async def fake_api_call(name: str) -> str:
    await asyncio.sleep(2)        # pretend: an LLM or API call
    return f"{name} done"


async def sequential():
    start = time.perf_counter()
    results = [await fake_api_call("A"), await fake_api_call("B"), await fake_api_call("C")]
    print(results, f"sequential: {time.perf_counter() - start:.1f}s")   # ~6.0s


async def main():
    start = time.perf_counter()
    results = await asyncio.gather(
        fake_api_call("A"), fake_api_call("B"), fake_api_call("C")
    )
    print(results, f"{time.perf_counter() - start:.1f}s")   # ~2.0s, not 6.0s


asyncio.run(sequential())
asyncio.run(main())

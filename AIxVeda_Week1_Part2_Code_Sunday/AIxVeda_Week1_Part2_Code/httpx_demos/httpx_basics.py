"""httpx: one sync call, then many async calls at once.
Run:  python httpx_basics.py
Offline / blocked network?  start local_flaky_server.py in another terminal and run:
    BASE_URL=http://localhost:9000 python httpx_basics.py      (Mac / WSL)
"""
import asyncio
import os
import time

import httpx

BASE_URL = os.getenv("BASE_URL", "https://httpbin.org")


def sync_call() -> None:
    r = httpx.get(f"{BASE_URL}/json", timeout=10)
    r.raise_for_status()                      # 4xx/5xx raises an exception
    data = r.json()
    print("sync: status", r.status_code, "| keys:", list(data)[:3])


async def fetch_all(urls: list[str]) -> list[dict]:
    async with httpx.AsyncClient(timeout=10) as client:
        rs = await asyncio.gather(*(client.get(u) for u in urls))
        return [r.json() for r in rs]


async def async_calls() -> None:
    urls = [f"{BASE_URL}/delay/1"] * 3
    start = time.perf_counter()
    await fetch_all(urls)
    print(f"async: 3 calls of 1s each took {time.perf_counter() - start:.1f}s (one after another would be 3s)")


if __name__ == "__main__":
    sync_call()
    asyncio.run(async_calls())

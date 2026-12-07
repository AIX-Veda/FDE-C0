"""Retry with backoff.
Run:  python retry_backoff.py                 (uses httpbin.org)
      BASE_URL=http://localhost:9000 python retry_backoff.py   (local fallback)
"""
import os
import random
import time

import httpx

BASE_URL = os.getenv("BASE_URL", "https://httpbin.org")
RETRY_ON = {429, 500, 502, 503, 504}


def get_with_retry(url: str, tries: int = 4, timeout: float = 10) -> httpx.Response:
    for attempt in range(tries):
        try:
            r = httpx.get(url, timeout=timeout)
            if r.status_code not in RETRY_ON:
                return r
            print(f"  attempt {attempt + 1}: got {r.status_code}, will retry")
        except httpx.TimeoutException:
            print(f"  attempt {attempt + 1}: timeout, will retry")
        time.sleep(2 ** attempt + random.random())      # 1s, 2s, 4s ... + jitter
    raise RuntimeError(f"Gave up after {tries} tries: {url}")


if __name__ == "__main__":
    print("1) A URL that always returns 429 (we expect to give up):")
    try:
        get_with_retry(f"{BASE_URL}/status/429", tries=3)
    except RuntimeError as e:
        print("  ->", e)

    print("2) A URL that is too slow (3 s timeout, 15 s delay):")
    try:
        get_with_retry(f"{BASE_URL}/delay/15", tries=2, timeout=3)
    except RuntimeError as e:
        print("  ->", e)

    print("3) Only local server: fails twice, then works (/flaky):")
    if "localhost" in BASE_URL:
        r = get_with_retry(f"{BASE_URL}/flaky", tries=4)
        print("  ->", r.status_code, r.text)
    else:
        print("  (skipped: /flaky exists only on local_flaky_server.py)")

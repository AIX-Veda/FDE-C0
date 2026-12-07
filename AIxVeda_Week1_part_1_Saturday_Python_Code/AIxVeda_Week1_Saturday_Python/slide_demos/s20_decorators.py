"""Slide 20 · Decorators in 60 seconds."""
import time

from _common import load_sample_faqs

FAQS = load_sample_faqs()


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.perf_counter() - start:.3f}s")
        return result
    return wrapper


@timer
def search_faqs(query):
    time.sleep(0.2)                       # pretend this is slow
    return [f["question"] for f in FAQS if query in f["question"].lower()]


print(search_faqs("refund"))

# Tomorrow, FastAPI uses the same idea:
#   @app.get("/health")
#   def health(): return {"status": "ok"}

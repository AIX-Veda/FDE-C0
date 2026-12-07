"""Slide 29 · try / except / finally."""
import json

from _common import DATA


def load_faqs(path: str) -> list[dict]:
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Missing file: {path}")
        return []
    except json.JSONDecodeError as e:
        print(f"Broken JSON in {path}: {e}")
        return []


print(len(load_faqs(DATA / "faqs.json")), "FAQs from the good file")
print(load_faqs(DATA / "missing.json"))     # -> [] and a message, no crash
print(load_faqs(DATA / "broken.json"))      # -> [] and a message, no crash

# finally always runs: use it for cleanup
try:
    print("Connecting...")
    raise TimeoutError("server took too long")
except TimeoutError as e:
    print("Handled:", e)
finally:
    print("Connection closed (finally always runs)")

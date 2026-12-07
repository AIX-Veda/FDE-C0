"""Slide 17 · Arguments: default, keyword, *args, **kwargs."""
from _common import load_sample_faqs

FAQS = load_sample_faqs()


def search(q, limit=5):                       # default argument
    return [f["question"] for f in FAQS if q.lower() in f["question"].lower()][:limit]


print(search("order"))                        # uses limit=5
print(search("order", limit=1))               # keyword argument


def log(*messages):                           # any number of positional values
    print("[LOG]", " | ".join(messages))


log("ticket created", "agent assigned", "email sent")


def make_ticket(**fields):                    # any number of named values
    return {"status": "open", **fields}


print(make_ticket(id=101, subject="Refund not received", priority="urgent"))

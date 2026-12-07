"""Build 3 · Models + a crash-proof loader (slide 37) · STARTER

Steps
1. Create a Ticket dataclass (id, subject, status="open", tags=[])
2. Create a Pydantic Customer model that rejects an empty name and a negative age
3. Make load_faqs survive a missing file AND a broken JSON file (data/broken.json)

Expected: bad customer -> ValidationError printed · missing file -> [] · no traceback anywhere

Note: run it now and it CRASHES with FileNotFoundError. Fixing that is step 3.
"""
import json
from dataclasses import dataclass, field  # noqa: F401
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError  # noqa: F401

DATA = Path(__file__).resolve().parents[2] / "data"


# TODO 1: Ticket dataclass
# @dataclass
# class Ticket:
#     ...


# TODO 2: Customer model (name: min_length=1, email: str, age: ge=0)
# class Customer(BaseModel):
#     ...


def load_faqs(path) -> list[dict]:
    # TODO 3: wrap this in try/except FileNotFoundError and json.JSONDecodeError
    with open(path, encoding="utf-8") as f:
        return json.load(f)


if __name__ == "__main__":
    # print(Ticket(id=1, subject="Refund not received"))
    # try:
    #     Customer(name="", email="a@b.com", age=-5)
    # except ValidationError as e:
    #     print(e)
    print(load_faqs(DATA / "missing.json"))
    print(load_faqs(DATA / "broken.json"))

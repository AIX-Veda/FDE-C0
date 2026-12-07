"""Build 3 · Models + a crash-proof loader (slide 37) · SOLUTION"""
import json
from dataclasses import dataclass, field
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError

DATA = Path(__file__).resolve().parents[2] / "data"


@dataclass
class Ticket:
    id: int
    subject: str
    status: str = "open"
    tags: list[str] = field(default_factory=list)


class Customer(BaseModel):
    name: str = Field(min_length=1)
    email: str
    age: int = Field(ge=0)


def load_faqs(path) -> list[dict]:
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Missing file: {path}")
        return []
    except json.JSONDecodeError as e:
        print(f"Broken JSON in {path}: {e}")
        return []


if __name__ == "__main__":
    print(Ticket(id=1, subject="Refund not received"))

    print(Customer(name="Priya", email="priya@example.com", age="29"))
    try:
        Customer(name="", email="a@b.com", age=-5)
    except ValidationError as e:
        print("ValidationError:", e.error_count(), "errors")
        print(e)

    print(load_faqs(DATA / "missing.json"))
    print(load_faqs(DATA / "broken.json"))
    print(len(load_faqs(DATA / "faqs.json")), "FAQs loaded from the good file")

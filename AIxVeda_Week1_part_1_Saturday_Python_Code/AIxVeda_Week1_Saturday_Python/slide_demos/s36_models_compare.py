"""Slide 36 · dict vs dataclass vs Pydantic."""
from dataclasses import dataclass

from pydantic import BaseModel, ValidationError

# dict: flexible, no structure, typos fail silently
ticket = {"id": 1, "subject": "Refund"}
ticket["stauts"] = "closed"                 # typo! no error
print("dict      :", ticket)


# dataclass: clear structure, no validation
@dataclass
class TicketDC:
    id: int
    subject: str


print("dataclass :", TicketDC(id="oops", subject="Refund"))   # wrong type accepted


# Pydantic: structure + validation
class TicketModel(BaseModel):
    id: int
    subject: str


try:
    TicketModel(id="oops", subject="Refund")
except ValidationError as e:
    print("pydantic  : rejected ->", e.errors()[0]["msg"])

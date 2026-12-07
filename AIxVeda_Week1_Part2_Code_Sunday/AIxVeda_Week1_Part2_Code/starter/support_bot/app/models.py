"""Data models: a dataclass for internal tickets, Pydantic for data from outside."""
from dataclasses import dataclass, field

from pydantic import BaseModel, Field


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

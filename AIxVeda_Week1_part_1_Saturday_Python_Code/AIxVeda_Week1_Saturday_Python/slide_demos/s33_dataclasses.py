"""Slide 33 · Dataclasses: classes without boilerplate."""
from dataclasses import dataclass, field


@dataclass
class Ticket:
    id: int
    subject: str
    status: str = "open"
    tags: list[str] = field(default_factory=list)


t = Ticket(id=1, subject="Refund not received")
print(t)   # Ticket(id=1, subject='Refund not received', status='open', tags=[])

t.tags.append("refund")
print(t.tags)
print(t == Ticket(id=1, subject="Refund not received", tags=["refund"]))   # comparison for free

# Note: a dataclass does NOT validate. This is accepted silently:
print(Ticket(id="not-a-number", subject=123))

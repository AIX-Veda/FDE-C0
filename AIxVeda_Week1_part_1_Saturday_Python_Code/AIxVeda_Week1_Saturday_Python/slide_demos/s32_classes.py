"""Slide 32 · Classes and objects."""


class Agent:
    def __init__(self, name: str):
        self.name = name
        self.queue = []

    def assign(self, ticket_id: int):
        self.queue.append(ticket_id)


priya = Agent("Priya")
priya.assign(101)
rahul = Agent("Rahul")             # one class, many objects
rahul.assign(102)
rahul.assign(103)
print(priya.name, priya.queue)
print(rahul.name, rahul.queue)


# Inheritance: reuse and extend
class SeniorAgent(Agent):
    def escalate(self, ticket_id: int):
        print(f"{self.name} escalated ticket {ticket_id}")


meera = SeniorAgent("Meera")
meera.assign(104)                  # inherited from Agent
meera.escalate(104)                # new behaviour

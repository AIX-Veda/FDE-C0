"""Slide 8 · Control flow."""
from _common import SAMPLE_TICKETS as tickets

for ticket in tickets:
    if ticket["status"] == "closed":
        continue
    elif ticket["priority"] == "urgent":
        print("Escalate:", ticket["id"])
        break
    else:
        print("Queue:", ticket["id"])

# while: keep going until a condition changes
retries = 0
while retries < 3:
    retries += 1
    print("Retry attempt", retries)

# range
for i in range(1, 4):
    print("Step", i)

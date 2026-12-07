"""Slide 19 · Scope and lambda."""


def count_open(tickets: list[dict]) -> int:
    total = 0                       # `total` only exists inside this function
    for t in tickets:
        if t["status"] == "open":
            total += 1
    return total                    # pass values out with return


tickets = [{"id": 1, "status": "open", "wait": 30}, {"id": 2, "status": "closed", "wait": 5},
           {"id": 3, "status": "open", "wait": 12}]
print("open tickets:", count_open(tickets))

try:
    print(total)                    # not visible out here
except NameError as e:
    print("NameError:", e)

# lambda: a tiny unnamed function, mostly used as key= when sorting
longest_wait_first = sorted(tickets, key=lambda t: t["wait"], reverse=True)
print([t["id"] for t in longest_wait_first])

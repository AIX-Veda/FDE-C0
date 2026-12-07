"""Slide 7 · Variables, operators and f-strings."""

customer = "Priya"
open_tickets = 3
avg_wait_min = 12.5
is_vip = open_tickets > 2 and avg_wait_min > 10

print(f"{customer} has {open_tickets} open tickets (VIP: {is_vip})")

# A few more f-string tricks
print(f"Average wait: {avg_wait_min:.1f} min")
print(f"{customer=}")          # handy for debugging: prints customer='Priya'

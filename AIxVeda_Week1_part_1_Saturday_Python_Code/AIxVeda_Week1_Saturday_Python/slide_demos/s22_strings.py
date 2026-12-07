"""Slide 22 · Working with strings."""

raw = "   REFUND not received for ORD-48213   "

# Clean
clean = raw.strip().lower().replace("not received", "missing")
print(repr(clean))

# Split and join
tags = "refund,orders,urgent".split(",")
print(tags)
print(", ".join(tags))

# Check
text = "I want a refund for my order"
print("refund" in text)
print("ORD-48213".startswith("ORD"))
print("48213".isdigit())

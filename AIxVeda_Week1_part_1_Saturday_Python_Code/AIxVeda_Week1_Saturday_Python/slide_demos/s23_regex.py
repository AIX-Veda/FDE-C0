"""Slide 23 · Regex basics."""
import re

msg = "Order ORD-48213 never arrived. Email me: priya@example.com"

print(re.findall(r"ORD-\d{5}", msg))                  # ['ORD-48213']
print(re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", msg))    # ['priya@example.com']

# \d a digit · \w a letter or digit · + one or more · {5} exactly five
messages = [
    "Two orders: ORD-10001 and ORD-10002",
    "No order id here, sorry",
    "Contact: rahul.k+support@shop.in",
]
for m in messages:
    print(m, "->", re.findall(r"ORD-\d{5}", m), re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", m))

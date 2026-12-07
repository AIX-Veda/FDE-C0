"""Slide 10 · The four collections."""

queue = [101, 102, 103]                 # list: ordered, changeable
queue.append(104)
print("list :", queue)

location = (12.97, 77.59)               # tuple: ordered, fixed
lat, lng = location                     # unpacking
print("tuple:", lat, lng)

tags = {"refund", "orders", "refund"}   # set: unique items only
print("set  :", tags)

faq = {"id": 1, "question": "How do I request a refund?"}   # dict: lookup by key
print("dict :", faq["question"])

# The rule: lists of dicts are most real-world data
tickets = [{"id": 101, "status": "open"}, {"id": 102, "status": "closed"}]
print("open :", [t["id"] for t in tickets if t["status"] == "open"])

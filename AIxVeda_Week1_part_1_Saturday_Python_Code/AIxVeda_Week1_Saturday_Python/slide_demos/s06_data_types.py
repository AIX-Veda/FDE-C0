"""Slide 6 · Data types at a glance."""

# Numbers
count = 42                 # int
price = 3.14               # float
print(type(count), type(price))
print("7 // 2 =", 7 // 2, "| 7 % 2 =", 7 % 2)   # floor division and remainder

# Text
name = "Priya"
print(f"Hi {name}")        # f-string
try:
    name[0] = "p"          # strings can't be changed in place
except TypeError as e:
    print("TypeError:", e)
print(name.lower())        # make a new string instead

# Truth and nothing
is_open = True
assigned_agent = None      # "no value yet"
print(type(is_open), assigned_agent is None)    # check None with `is`

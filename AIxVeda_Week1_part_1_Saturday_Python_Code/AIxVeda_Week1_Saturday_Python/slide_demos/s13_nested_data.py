"""Slide 13 · Nested data = JSON."""
import json

messages = [
    {"role": "system",
     "content": "You are a support agent."},
    {"role": "user",
     "content": "Where is my order?"},
]

as_json = json.dumps(messages, indent=2)    # Python -> JSON text
print(as_json)

back = json.loads(as_json)                  # JSON text -> Python
print(back == messages)                     # True: they map one-to-one
print(back[1]["content"])                   # reach into nested data

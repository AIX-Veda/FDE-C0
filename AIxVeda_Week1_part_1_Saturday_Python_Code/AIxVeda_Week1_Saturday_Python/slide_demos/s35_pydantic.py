"""Slide 35 · Pydantic in action."""
from pydantic import BaseModel, Field, ValidationError


class Customer(BaseModel):
    name: str = Field(min_length=1)
    email: str
    age: int = Field(ge=0)


c = Customer(name="Priya", email="priya@example.com", age="29")   # age -> 29
print(c, "| age type:", type(c.age).__name__)

try:
    Customer(name="", email="a@b.com", age=-5)
except ValidationError as e:
    print(e)   # 2 validation errors: name too short, age < 0

# JSON in and out
print(c.model_dump_json())
print(Customer.model_validate_json('{"name": "Rahul", "email": "r@x.in", "age": 31}'))

from engine.schema import get_schema
from engine.classifier import check_question

schema = get_schema("shop.db")
print("Schema:", schema)

questions = [
    "Show all customers",
    "Show top customers",
    "Delete all orders",
]

for q in questions:
    print(q, "->", check_question(q))
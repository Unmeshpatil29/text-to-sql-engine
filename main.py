import sqlite3
from engine.schema import get_schema
from engine.rules import build_sql
from engine.executor import run_sql

DB = "shop.db"
schema = get_schema(DB)

print("Ask a question about the shop database (type 'quit' to exit)")

while True:
    question = input("\nYou: ")
    if question.lower() == "quit":
        break

    result = build_sql(question, schema)

    if result["action"] == "answer":
        print("SQL:", result["sql"])
        try:
            columns, rows = run_sql(DB, result["sql"])
            print(columns)
            for row in rows:
                print(row)
        except sqlite3.Error as e:
            print("RECOVER: The query failed:", e)
    else:
        print(result["action"].upper() + ":", result["message"])
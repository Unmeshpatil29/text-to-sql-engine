import sqlite3
from engine.schema import get_schema
from engine.rules import build_sql
from engine.executor import run_sql
from evaluation.test_cases import CASES

DB = "shop.db"


def same_rows(sql_a, sql_b):
    """Run both queries and check that they return the same data."""
    try:
        _, rows_a = run_sql(DB, sql_a)
        _, rows_b = run_sql(DB, sql_b)
    except sqlite3.Error:
        return False
    return sorted(rows_a, key=str) == sorted(rows_b, key=str)


def main():
    schema = get_schema(DB)
    total = {"answer": 0, "ask": 0, "reject": 0}
    correct = {"answer": 0, "ask": 0, "reject": 0}

    for case in CASES:
        expected = case["expected"]
        result = build_sql(case["question"], schema)

        ok = False
        if result["action"] == expected:
            if expected == "answer":
                ok = same_rows(result["sql"], case["sql"])
            else:
                ok = True

        total[expected] += 1
        if ok:
            correct[expected] += 1
        print("PASS" if ok else "FAIL", "|", case["question"])

    print("\n--- Results ---")
    for kind in total:
        print(f"{kind}: {correct[kind]}/{total[kind]}")
    all_correct = sum(correct.values())
    all_total = sum(total.values())
    print(f"Overall accuracy: {all_correct}/{all_total} = {100 * all_correct / all_total:.0f}%")


if __name__ == "__main__":
    main()
from engine.rules import build_sql

# A fake schema, so these tests don't need the real database
schema = {
    "customers": ["id", "name", "city"],
    "orders": ["id", "customer_id", "amount", "order_date"],
}


def test_select_all():
    result = build_sql("Show all customers", schema)
    assert result["action"] == "answer"
    assert result["sql"] == "SELECT * FROM customers"


def test_count():
    result = build_sql("How many orders", schema)
    assert result["sql"] == "SELECT COUNT(*) FROM orders"


def test_unknown_table_is_rejected():
    result = build_sql("Show all employees", schema)
    assert result["action"] == "reject"


def test_delete_is_rejected():
    result = build_sql("Delete all orders", schema)
    assert result["action"] == "reject"
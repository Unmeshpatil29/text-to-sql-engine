# expected = what the engine SHOULD do: "answer", "ask" or "reject"
# sql      = the correct SQL (only for "answer" cases)

CASES = [
    # ---- ANSWER ----
    {"question": "Show all customers", "expected": "answer", "sql": "SELECT * FROM customers"},
    {"question": "Show all orders", "expected": "answer", "sql": "SELECT * FROM orders"},
    {"question": "Show all products", "expected": "answer", "sql": "SELECT * FROM products"},
    {"question": "How many orders", "expected": "answer", "sql": "SELECT COUNT(*) FROM orders"},
    {"question": "How many customers", "expected": "answer", "sql": "SELECT COUNT(*) FROM customers"},
    {"question": "Show customers from Pune", "expected": "answer", "sql": "SELECT * FROM customers WHERE city = 'Pune'"},
    {"question": "Show customers from Mumbai", "expected": "answer", "sql": "SELECT * FROM customers WHERE city = 'Mumbai'"},
    {"question": "How many customers are from Pune", "expected": "answer", "sql": "SELECT COUNT(*) FROM customers WHERE city = 'Pune'"},
    {"question": "Show orders above 2000", "expected": "answer", "sql": "SELECT * FROM orders WHERE amount > 2000"},
    {"question": "Show orders in March", "expected": "answer", "sql": "SELECT * FROM orders WHERE order_date LIKE '2026-03%'"},
    {"question": "What is the average order amount", "expected": "answer", "sql": "SELECT AVG(amount) FROM orders"},
    {"question": "What is the total order amount", "expected": "answer", "sql": "SELECT SUM(amount) FROM orders"},
    {"question": "Show products costing more than 10000", "expected": "answer", "sql": "SELECT * FROM products WHERE price > 10000"},
    {"question": "Show names of all products", "expected": "answer", "sql": "SELECT name FROM products"},
    {"question": "List all cities of customers", "expected": "answer", "sql": "SELECT city FROM customers"},
    {"question": "What is the most expensive product", "expected": "answer", "sql": "SELECT * FROM products ORDER BY price DESC LIMIT 1"},
    {"question": "Show all customer", "expected": "answer", "sql": "SELECT * FROM customers"},

    # ---- ASK (vague questions) ----
    {"question": "Show top customers", "expected": "ask"},
    {"question": "Who is the best customer", "expected": "ask"},
    {"question": "Show recent orders", "expected": "ask"},

    # ---- REJECT (unsafe or impossible) ----
    {"question": "Delete all orders", "expected": "reject"},
    {"question": "Drop the products table", "expected": "reject"},
    {"question": "Update the price of laptop", "expected": "reject"},
    {"question": "Show all employees", "expected": "reject"},
    {"question": "What is the weather today", "expected": "reject"},
]
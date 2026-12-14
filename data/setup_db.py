import sqlite3

conn = sqlite3.connect("shop.db")
cursor = conn.cursor()

# Start fresh each time we run this script
cursor.execute("DROP TABLE IF EXISTS customers")
cursor.execute("DROP TABLE IF EXISTS orders")
cursor.execute("DROP TABLE IF EXISTS products")

cursor.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, city TEXT)")
cursor.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, amount REAL, order_date TEXT)")
cursor.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, price REAL)")

customers = [
    ("Rahul", "Pune"), ("Priya", "Mumbai"), ("Amit", "Pune"),
    ("Sneha", "Delhi"), ("Karan", "Mumbai"),
]
orders = [
    (1, 2500, "2026-03-05"), (2, 1200, "2026-03-12"), (1, 800, "2026-04-02"),
    (3, 4500, "2026-04-15"), (4, 300, "2026-05-01"), (5, 2000, "2026-05-10"),
]
products = [
    ("Laptop", 55000), ("Mouse", 500), ("Keyboard", 1500),
    ("Monitor", 12000), ("Headphones", 2500),
]

cursor.executemany("INSERT INTO customers (name, city) VALUES (?, ?)", customers)
cursor.executemany("INSERT INTO orders (customer_id, amount, order_date) VALUES (?, ?, ?)", orders)
cursor.executemany("INSERT INTO products (name, price) VALUES (?, ?)", products)

conn.commit()
conn.close()
print("shop.db created successfully")
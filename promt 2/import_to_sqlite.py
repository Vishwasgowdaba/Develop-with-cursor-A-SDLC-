import sqlite3
import csv

# Create database and connect
conn = sqlite3.connect('ecom.db')
cursor = conn.cursor()

# Enable foreign keys
cursor.execute("PRAGMA foreign_keys = ON")

# Create tables
cursor.execute("""
CREATE TABLE customers(
    customer_id TEXT PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    email TEXT,
    signup_date TEXT,
    country TEXT,
    city TEXT
)
""")

cursor.execute("""
CREATE TABLE products(
    product_id TEXT PRIMARY KEY,
    product_name TEXT,
    category TEXT,
    price REAL,
    sku TEXT,
    in_stock INTEGER
)
""")

cursor.execute("""
CREATE TABLE orders(
    order_id TEXT PRIMARY KEY,
    customer_id TEXT,
    order_date TEXT,
    status TEXT,
    total_amount REAL
)
""")

cursor.execute("""
CREATE TABLE order_items(
    order_item_id TEXT PRIMARY KEY,
    order_id TEXT,
    product_id TEXT,
    quantity INTEGER,
    unit_price REAL
)
""")

cursor.execute("""
CREATE TABLE reviews(
    review_id TEXT PRIMARY KEY,
    product_id TEXT,
    customer_id TEXT,
    rating INTEGER,
    review_text TEXT,
    review_date TEXT
)
""")

# Import CSV files
def import_csv(filename, table_name, cursor):
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            placeholders = ','.join(['?' for _ in row])
            columns = ','.join(row.keys())
            cursor.execute(f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})", list(row.values()))

import_csv('customers.csv', 'customers', cursor)
import_csv('products.csv', 'products', cursor)
import_csv('orders.csv', 'orders', cursor)
import_csv('order_items.csv', 'order_items', cursor)
import_csv('reviews.csv', 'reviews', cursor)

# Add foreign key constraints (SQLite requires recreating tables)
conn.commit()

# Drop and recreate tables with foreign keys
cursor.execute("DROP TABLE IF EXISTS order_items")
cursor.execute("DROP TABLE IF EXISTS reviews")
cursor.execute("DROP TABLE IF EXISTS orders")

cursor.execute("""
CREATE TABLE orders(
    order_id TEXT PRIMARY KEY,
    customer_id TEXT,
    order_date TEXT,
    status TEXT,
    total_amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

cursor.execute("""
CREATE TABLE order_items(
    order_item_id TEXT PRIMARY KEY,
    order_id TEXT,
    product_id TEXT,
    quantity INTEGER,
    unit_price REAL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
""")

cursor.execute("""
CREATE TABLE reviews(
    review_id TEXT PRIMARY KEY,
    product_id TEXT,
    customer_id TEXT,
    rating INTEGER,
    review_text TEXT,
    review_date TEXT,
    FOREIGN KEY (product_id) REFERENCES products(product_id),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

# Re-import data
import_csv('orders.csv', 'orders', cursor)
import_csv('order_items.csv', 'order_items', cursor)
import_csv('reviews.csv', 'reviews', cursor)

# Create indexes
cursor.execute("CREATE INDEX idx_orders_customer_id ON orders(customer_id)")
cursor.execute("CREATE INDEX idx_order_items_order_id ON order_items(order_id)")
cursor.execute("CREATE INDEX idx_order_items_product_id ON order_items(product_id)")
cursor.execute("CREATE INDEX idx_reviews_product_id ON reviews(product_id)")

conn.commit()

# Integrity check - counts
tables = ['customers', 'products', 'orders', 'order_items', 'reviews']
for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"{table}: {count} rows")

# Top 5 orders joined with order_items
print("\nTop 5 orders with order_items:")
cursor.execute("""
SELECT o.order_id, o.customer_id, o.order_date, o.status, o.total_amount,
       oi.order_item_id, oi.product_id, oi.quantity, oi.unit_price
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
LIMIT 5
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()


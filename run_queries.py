import sqlite3
import csv
import os

conn = sqlite3.connect('ecom.db')
cursor = conn.cursor()

os.makedirs('outputs', exist_ok=True)

queries = {
    'top_customers': """
SELECT c.customer_id,
       c.first_name || ' ' || c.last_name AS name,
       c.email,
       ROUND(SUM(o.total_amount),2) AS total_spent,
       COUNT(o.order_id) AS orders_count
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id
ORDER BY total_spent DESC
LIMIT 10
""",
    'monthly_revenue': """
SELECT strftime('%Y-%m', order_date) AS month,
       ROUND(SUM(total_amount),2) AS revenue
FROM orders
WHERE order_date >= date('now','-12 months')
GROUP BY month
ORDER BY month DESC
""",
    'top_products': """
SELECT p.product_id,
       p.product_name,
       p.category,
       ROUND(SUM(oi.quantity * oi.unit_price),2) AS revenue,
       ROUND(AVG(r.rating),2) AS avg_rating,
       COUNT(r.review_id) AS review_count
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
LEFT JOIN reviews r ON p.product_id = r.product_id
GROUP BY p.product_id
ORDER BY revenue DESC
LIMIT 10
""",
    'mismatched_totals': """
SELECT o.order_id,
       ROUND(o.total_amount,2) AS reported_total,
       ROUND(SUM(oi.quantity * oi.unit_price),2) AS computed_total
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.order_id
HAVING ABS(reported_total - computed_total) > 0.01
LIMIT 50
""",
    'category_performance': """
SELECT p.category,
       ROUND(SUM(oi.quantity * oi.unit_price),2) AS total_revenue,
       ROUND(AVG(p.price),2) AS avg_price,
       ROUND(AVG(r.rating),2) AS avg_rating
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
LEFT JOIN reviews r ON p.product_id = r.product_id
GROUP BY p.category
ORDER BY total_revenue DESC
"""
}

for query_name, query in queries.items():
    cursor.execute(query)
    rows = cursor.fetchall()
    columns = [description[0] for description in cursor.description]
    
    print(f"\n{query_name.upper().replace('_', ' ')}:")
    print("-" * 80)
    print(','.join(columns))
    for row in rows:
        print(','.join(str(val) if val is not None else '' for val in row))
    
    filename = f"outputs/{query_name}.csv"
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(rows)
    print(f"\nSaved to {filename}")

conn.close()


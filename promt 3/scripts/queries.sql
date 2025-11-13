-- A) Top 10 customers by total spend
SELECT c.customer_id,
       c.first_name || ' ' || c.last_name AS name,
       c.email,
       ROUND(SUM(o.total_amount),2) AS total_spent,
       COUNT(o.order_id) AS orders_count
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id
ORDER BY total_spent DESC
LIMIT 10;

-- B) Monthly revenue for the last 12 months
SELECT strftime('%Y-%m', order_date) AS month,
       ROUND(SUM(total_amount),2) AS revenue
FROM orders
WHERE order_date >= date('now','-12 months')
GROUP BY month
ORDER BY month DESC;

-- C) Top 10 products by revenue and average rating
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
LIMIT 10;

-- D) Orders with mismatched totals
SELECT o.order_id,
       ROUND(o.total_amount,2) AS reported_total,
       ROUND(SUM(oi.quantity * oi.unit_price),2) AS computed_total
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.order_id
HAVING ABS(reported_total - computed_total) > 0.01
LIMIT 50;

-- E) Product performance by category
SELECT p.category,
       ROUND(SUM(oi.quantity * oi.unit_price),2) AS total_revenue,
       ROUND(AVG(p.price),2) AS avg_price,
       ROUND(AVG(r.rating),2) AS avg_rating
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
LEFT JOIN reviews r ON p.product_id = r.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;


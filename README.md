# E-Commerce Data Analysis

Synthetic e-commerce dataset with SQLite database and analytical queries.

## Structure

- `data/` - CSV files (customers, products, orders, order_items, reviews)
- `scripts/` - Python scripts and SQL queries
- `outputs/` - Query result CSV files
- `ecom.db` - SQLite database

## Dependencies

- Python 3.x
- sqlite3 (included with Python)

## Usage

### Step 1: Generate CSV Data

```bash
python scripts/generate_data.py
```

Generates 5 CSV files in `data/`:
- `customers.csv` (200 rows)
- `products.csv` (100 rows)
- `orders.csv` (500 rows)
- `order_items.csv` (1235 rows)
- `reviews.csv` (300 rows)

### Step 2: Import to SQLite

```bash
python scripts/import_sqlite.py
```

Creates `ecom.db` with tables, foreign keys, and indexes.

### Step 3: Run Queries

```bash
python run_queries.py
```

Executes 5 analytical queries and saves results to `outputs/`:
- `top_customers.csv` - Top 10 customers by spend
- `monthly_revenue.csv` - Last 12 months revenue
- `top_products.csv` - Top 10 products by revenue
- `mismatched_totals.csv` - Data consistency check
- `category_performance.csv` - Revenue by category

## Database Schema

- `customers` - Customer information
- `products` - Product catalog
- `orders` - Order headers
- `order_items` - Order line items
- `reviews` - Product reviews

All tables include foreign key constraints and indexes for performance.


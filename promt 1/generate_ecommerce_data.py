import uuid
import csv
import random
from datetime import datetime, timedelta
from collections import defaultdict

# Set random seed for reproducibility
random.seed(42)

# Generate customers.csv
first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda", "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica", "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa", "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra"]
last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker", "Young"]
countries = ["USA", "UK", "Canada", "Australia", "Germany", "France", "Italy", "Spain", "Netherlands", "Sweden"]
cities_by_country = {
    "USA": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose"],
    "UK": ["London", "Manchester", "Birmingham", "Glasgow", "Liverpool", "Leeds", "Edinburgh", "Bristol", "Cardiff", "Sheffield"],
    "Canada": ["Toronto", "Vancouver", "Montreal", "Calgary", "Ottawa", "Edmonton", "Winnipeg", "Quebec City", "Hamilton", "Kitchener"],
    "Australia": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide", "Gold Coast", "Newcastle", "Canberra", "Sunshine Coast", "Wollongong"],
    "Germany": ["Berlin", "Munich", "Hamburg", "Cologne", "Frankfurt", "Stuttgart", "Düsseldorf", "Dortmund", "Essen", "Leipzig"],
    "France": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice", "Nantes", "Strasbourg", "Montpellier", "Bordeaux", "Lille"],
    "Italy": ["Rome", "Milan", "Naples", "Turin", "Palermo", "Genoa", "Bologna", "Florence", "Bari", "Catania"],
    "Spain": ["Madrid", "Barcelona", "Valencia", "Seville", "Zaragoza", "Málaga", "Murcia", "Palma", "Las Palmas", "Bilbao"],
    "Netherlands": ["Amsterdam", "Rotterdam", "The Hague", "Utrecht", "Eindhoven", "Groningen", "Tilburg", "Almere", "Breda", "Nijmegen"],
    "Sweden": ["Stockholm", "Gothenburg", "Malmö", "Uppsala", "Västerås", "Örebro", "Linköping", "Helsingborg", "Jönköping", "Norrköping"]
}

customers = []
customer_ids = []
start_date = datetime.now() - timedelta(days=730)  # 2 years ago

for i in range(200):
    customer_id = str(uuid.uuid4())
    customer_ids.append(customer_id)
    first_name = random.choice(first_names)
    last_name = random.choice(last_names)
    email = f"{first_name.lower()}.{last_name.lower()}{random.randint(1, 999)}@{random.choice(['gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com', 'icloud.com'])}"
    signup_date = start_date + timedelta(days=random.randint(0, 730))
    country = random.choice(countries)
    city = random.choice(cities_by_country[country])
    customers.append([customer_id, first_name, last_name, email, signup_date.isoformat(), country, city])

# Generate products.csv
categories = ["Apparel", "Electronics", "Home", "Toys", "Sports"]
apparel_products = ["T-Shirt", "Jeans", "Jacket", "Dress", "Sneakers", "Hat", "Sweater", "Shorts", "Pants", "Socks", "Gloves", "Scarf", "Belt", "Watch", "Sunglasses", "Backpack", "Wallet", "Tie", "Blazer", "Boots"]
electronics_products = ["Smartphone", "Laptop", "Tablet", "Headphones", "Speaker", "Camera", "Monitor", "Keyboard", "Mouse", "Charger", "Cable", "USB Drive", "SD Card", "Power Bank", "Smart Watch", "TV", "Router", "Printer", "Scanner", "Webcam"]
home_products = ["Lamp", "Chair", "Table", "Sofa", "Bed", "Pillow", "Blanket", "Curtains", "Rug", "Mirror", "Vase", "Clock", "Frame", "Candle", "Plant Pot", "Towel", "Basket", "Shelf", "Drawer", "Cabinet"]
toys_products = ["Action Figure", "Doll", "Puzzle", "Board Game", "LEGO Set", "RC Car", "Stuffed Animal", "Building Blocks", "Art Set", "Musical Toy", "Educational Toy", "Robot", "Drone", "Kite", "Yo-Yo", "Frisbee", "Jump Rope", "Bubble Blower", "Play Doh", "Train Set"]
sports_products = ["Basketball", "Football", "Soccer Ball", "Tennis Racket", "Golf Club", "Yoga Mat", "Dumbbells", "Running Shoes", "Bicycle", "Helmet", "Water Bottle", "Fitness Tracker", "Jump Rope", "Resistance Bands", "Baseball Glove", "Hockey Stick", "Swimming Goggles", "Tennis Ball", "Volleyball", "Badminton Racket"]

category_products = {
    "Apparel": apparel_products,
    "Electronics": electronics_products,
    "Home": home_products,
    "Toys": toys_products,
    "Sports": sports_products
}

products = []
product_ids = []

for i in range(100):
    product_id = str(uuid.uuid4())
    product_ids.append(product_id)
    category = random.choice(categories)
    product_name = random.choice(category_products[category])
    if random.random() < 0.3:  # 30% chance to add brand/descriptor
        descriptors = ["Premium", "Pro", "Classic", "Deluxe", "Standard", "Elite", "Basic", "Advanced"]
        product_name = f"{random.choice(descriptors)} {product_name}"
    price = round(random.uniform(5.00, 500.00), 2)
    sku = f"{category[:3].upper()}-{random.randint(1000, 9999)}-{random.choice(['A', 'B', 'C', 'D'])}"
    in_stock = random.randint(0, 500)
    products.append([product_id, product_name, category, price, sku, in_stock])

# Generate orders.csv and order_items.csv
orders = []
order_items = []
order_start_date = datetime.now() - timedelta(days=365)  # 12 months ago
statuses = ["placed", "shipped", "delivered", "returned"]
status_weights = [0.05, 0.15, 0.75, 0.05]  # Most orders are delivered

for i in range(500):
    order_id = str(uuid.uuid4())
    customer_id = random.choice(customer_ids)
    order_date = order_start_date + timedelta(days=random.randint(0, 365))
    status = random.choices(statuses, weights=status_weights)[0]
    
    # Generate 1-4 items per order
    num_items = random.randint(1, 4)
    order_total = 0.0
    
    for j in range(num_items):
        order_item_id = str(uuid.uuid4())
        product_id = random.choice(product_ids)
        quantity = random.randint(1, 5)
        # Get unit_price from products list
        product = next(p for p in products if p[0] == product_id)
        unit_price = float(product[3])
        order_items.append([order_item_id, order_id, product_id, quantity, unit_price])
        order_total += quantity * unit_price
    
    total_amount = round(order_total, 2)
    orders.append([order_id, customer_id, order_date.isoformat(), status, total_amount])

# Generate reviews.csv
reviews = []
# Not all customers review, and not all products have reviews
reviewing_customers = random.sample(customer_ids, min(250, len(customer_ids)))
reviewed_products = random.sample(product_ids, min(80, len(product_ids)))

review_texts = [
    "Great product, highly recommend!",
    "Good quality for the price.",
    "Exactly as described, very satisfied.",
    "Fast shipping and good packaging.",
    "Not what I expected, but okay.",
    "Excellent value, will buy again.",
    "Good product but could be better.",
    "Love it! Perfect for my needs.",
    "Decent quality, meets expectations.",
    "Amazing product, exceeded my expectations!",
    "Good but shipping was slow.",
    "Nice product, good quality materials.",
    "Works well, happy with purchase.",
    "Average product, nothing special.",
    "Great design and functionality.",
    "Good customer service experience.",
    "Product arrived damaged but was replaced.",
    "Very happy with this purchase!",
    "Could be improved but overall good.",
    "Best purchase I've made this year!"
]

review_start_date = datetime.now() - timedelta(days=180)  # 6 months ago

for i in range(300):
    review_id = str(uuid.uuid4())
    product_id = random.choice(reviewed_products)
    customer_id = random.choice(reviewing_customers)
    rating = random.randint(1, 5)
    review_text = random.choice(review_texts)
    review_date = review_start_date + timedelta(days=random.randint(0, 180))
    reviews.append([review_id, product_id, customer_id, rating, review_text, review_date.isoformat()])

# Write CSV files
def write_csv(filename, data, headers):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(data)

write_csv('customers.csv', customers, ['customer_id', 'first_name', 'last_name', 'email', 'signup_date', 'country', 'city'])
write_csv('products.csv', products, ['product_id', 'product_name', 'category', 'price', 'sku', 'in_stock'])
write_csv('orders.csv', orders, ['order_id', 'customer_id', 'order_date', 'status', 'total_amount'])
write_csv('order_items.csv', order_items, ['order_item_id', 'order_id', 'product_id', 'quantity', 'unit_price'])
write_csv('reviews.csv', reviews, ['review_id', 'product_id', 'customer_id', 'rating', 'review_text', 'review_date'])

# Print summary
print(f"customers.csv: {len(customers)} rows")
for row in customers[:3]:
    print(f"  {row}")

print(f"\nproducts.csv: {len(products)} rows")
for row in products[:3]:
    print(f"  {row}")

print(f"\norders.csv: {len(orders)} rows")
for row in orders[:3]:
    print(f"  {row}")

print(f"\norder_items.csv: {len(order_items)} rows")
for row in order_items[:3]:
    print(f"  {row}")

print(f"\nreviews.csv: {len(reviews)} rows")
for row in reviews[:3]:
    print(f"  {row}")


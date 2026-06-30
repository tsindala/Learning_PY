import csv
import random
from datetime import datetime, timedelta

NUM_CUSTOMERS = 500
NUM_PRODUCTS = 100
NUM_SALES = 10000

first_names = ["John", "Jane", "Michael", "Emily", "David", "Sarah"]
last_names = ["Smith", "Johnson", "Brown", "Taylor", "Anderson", "Thomas"]
cities = ["New York", "Chicago", "Houston", "Seattle", "Boston"]
product_names = ["Laptop", "Keyboard", "Mouse", "Monitor", "Printer", "Tablet"]
categories = ["Electronics", "Accessories", "Office"]

customers = []
for customer_id in range(1, NUM_CUSTOMERS + 1):
    first = random.choice(first_names)
    last = random.choice(last_names)
    customers.append([
        customer_id,
        f"{first} {last}",
        f"{first.lower()}.{last.lower()}{customer_id}@example.com",
        random.choice(cities)
    ])

with open("customers.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["customer_id", "customer_name", "email", "city"])
    writer.writerows(customers)

products = []
product_price_lookup = {}

for product_id in range(1, NUM_PRODUCTS + 1):
    product_name = f"{random.choice(product_names)} {product_id}"
    category = random.choice(categories)
    unit_price = round(random.uniform(20, 1500), 2)

    products.append([product_id, product_name, category, unit_price])
    product_price_lookup[product_id] = unit_price

with open("products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["product_id", "product_name", "category", "unit_price"])
    writer.writerows(products)

start_date = datetime(2024, 1, 1)
end_date = datetime(2025, 6, 1)
date_range_days = (end_date - start_date).days

sales = []
for sale_id in range(1, NUM_SALES + 1):
    customer_id = random.randint(1, NUM_CUSTOMERS)
    product_id = random.randint(1, NUM_PRODUCTS)
    quantity = random.randint(1, 10)
    unit_price = product_price_lookup[product_id]
    total_amount = round(quantity * unit_price, 2)
    sale_date = start_date + timedelta(days=random.randint(0, date_range_days))

    sales.append([
        sale_id,
        customer_id,
        product_id,
        quantity,
        unit_price,
        total_amount,
        sale_date.strftime("%Y-%m-%d")
    ])

with open("sales.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "sale_id", "customer_id", "product_id",
        "quantity", "unit_price", "total_amount", "sale_date"
    ])
    writer.writerows(sales)

print("customers.csv, products.csv, and sales.csv created.")
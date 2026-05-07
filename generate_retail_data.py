import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

records = []

cities = ["Delhi", "Mumbai", "Bangalore", "Lucknow", "Kolkata"]
customer_segments = ["Student", "Professional", "Family", "Premium"]
categories = {
    "Electronics": [
        ("iPhone 15", "Apple", 79999),
        ("Galaxy S24", "Samsung", 69999),
        ("Nokia G42", "Nokia", 15999),
        ("Sony Headphones", "Sony", 8999)
    ],
    "Grocery": [
        ("Milk", "Amul", 60),
        ("Bread", "Britannia", 45),
        ("Rice", "India Gate", 1200),
        ("Oil", "Fortune", 180)
    ],
    "Fashion": [
        ("T-Shirt", "Puma", 999),
        ("Sneakers", "Nike", 4999),
        ("Jeans", "Levis", 2499)
    ],
    "Home": [
        ("Mixer", "Philips", 3499),
        ("Vacuum Cleaner", "Dyson", 25999),
        ("LED Lamp", "Syska", 799)
    ]
}

payment_methods = ["UPI", "Card", "Cash", "Wallet"]
device_types = ["Mobile", "Web", "Kiosk"]
delivery_types = ["Instant", "Scheduled", "Pickup"]
shelf_zones = ["A1", "A2", "B1", "B2", "C1", "C2"]

for i in range(1500):
    category = random.choice(list(categories.keys()))
    product = random.choice(categories[category])

    quantity = random.randint(1, 5)
    discount = random.choice([0, 5, 10, 15, 20])

    timestamp = fake.date_time_between(
        start_date='-90d',
        end_date='now'
    )

    records.append({
        "transaction_id": f"TXN{i+1:05}",
        "timestamp": timestamp,
        "customer_id": f"CUST{random.randint(1000,9999)}",
        "customer_segment": random.choice(customer_segments),
        "store_id": f"STORE{random.randint(1,10)}",
        "city": random.choice(cities),
        "product_id": f"PROD{random.randint(100,999)}",
        "product_name": product[0],
        "category": category,
        "brand": product[1],
        "quantity": quantity,
        "price": product[2],
        "discount_percent": discount,
        "payment_method": random.choice(payment_methods),
        "device_type": random.choice(device_types),
        "shelf_zone": random.choice(shelf_zones),
        "sensor_temperature": round(random.uniform(18.0, 35.0), 2),
        "customer_rating": round(random.uniform(2.5, 5.0), 1),
        "delivery_type": random.choice(delivery_types),
        "inventory_remaining": random.randint(0, 300),
        "recommendation_clicked": random.choice(["Yes", "No"])
    })


df = pd.DataFrame(records)

# Revenue calculation

df["final_amount"] = (
    df["quantity"] * df["price"]
) * (1 - df["discount_percent"] / 100)

# Save CSV

df.to_csv("smart_retail_bigquery_dataset.csv", index=False)

print("Dataset generated successfully with", len(df), "records")

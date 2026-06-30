"""
Generate realistic e-commerce sales data for portfolio analysis.
Run: python scripts/generate_sample_data.py
"""

from __future__ import annotations

import random
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

RANDOM_SEED = 42
random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

CATEGORIES = {
    "Electronics": [
        ("Wireless Headphones", 79.99),
        ("Smart Watch", 199.99),
        ("USB-C Hub", 34.99),
        ("Bluetooth Speaker", 59.99),
        ("Tablet Stand", 24.99),
    ],
    "Clothing": [
        ("Cotton T-Shirt", 19.99),
        ("Denim Jeans", 49.99),
        ("Winter Jacket", 89.99),
        ("Running Shoes", 69.99),
        ("Baseball Cap", 14.99),
    ],
    "Home & Kitchen": [
        ("Coffee Maker", 59.99),
        ("Air Fryer", 79.99),
        ("Bedding Set", 39.99),
        ("Blender", 44.99),
        ("Storage Bins", 24.99),
    ],
    "Beauty": [
        ("Face Moisturizer", 29.99),
        ("Shampoo Set", 22.99),
        ("Perfume", 54.99),
        ("Skincare Kit", 39.99),
        ("Hair Dryer", 34.99),
    ],
    "Sports": [
        ("Yoga Mat", 29.99),
        ("Dumbbell Set", 89.99),
        ("Resistance Bands", 19.99),
        ("Water Bottle", 12.99),
        ("Fitness Tracker", 49.99),
    ],
}

CITIES = [
    ("Cairo", "Egypt"),
    ("Alexandria", "Egypt"),
    ("Giza", "Egypt"),
    ("Dubai", "UAE"),
    ("Riyadh", "Saudi Arabia"),
    ("Amman", "Jordan"),
    ("Casablanca", "Morocco"),
    ("London", "UK"),
    ("Berlin", "Germany"),
    ("Paris", "France"),
]

SEGMENTS = ["Consumer", "Corporate", "Home Office"]
PAYMENT_METHODS = ["Credit Card", "Debit Card", "PayPal", "Cash on Delivery"]
STATUSES = ["Completed", "Completed", "Completed", "Completed", "Returned", "Cancelled"]


def generate_customers(n: int = 800) -> pd.DataFrame:
    first_names = [
        "Ahmed", "Sara", "Omar", "Fatima", "Youssef", "Nour", "Hassan", "Layla",
        "Mohamed", "Mariam", "Ali", "Dina", "Khaled", "Rania", "Karim", "Hana",
        "James", "Emma", "Lucas", "Sophie", "Thomas", "Anna", "David", "Laura",
    ]
    last_names = [
        "Hassan", "Ibrahim", "Mahmoud", "Ali", "Farouk", "Nabil", "Saleh", "Zaki",
        "Smith", "Johnson", "Brown", "Müller", "Dubois", "Garcia", "Rossi", "Khan",
    ]

    rows = []
    for i in range(1, n + 1):
        rows.append(
            {
                "customer_id": f"C{i:04d}",
                "customer_name": f"{random.choice(first_names)} {random.choice(last_names)}",
                "city": random.choice(CITIES)[0],
                "country": random.choice(CITIES)[1],
                "customer_segment": random.choices(
                    SEGMENTS, weights=[0.6, 0.25, 0.15], k=1
                )[0],
            }
        )
    return pd.DataFrame(rows)


def generate_orders(customers: pd.DataFrame, n_orders: int = 5000) -> pd.DataFrame:
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 12, 31)
    date_range = (end_date - start_date).days

    rows = []
    for i in range(1, n_orders + 1):
        customer = customers.sample(1).iloc[0]
        category = random.choice(list(CATEGORIES.keys()))
        product_name, unit_price = random.choice(CATEGORIES[category])
        quantity = int(np.random.choice([1, 1, 1, 2, 2, 3, 4, 5], p=[0.35, 0.2, 0.15, 0.12, 0.08, 0.05, 0.03, 0.02]))
        discount = round(random.choice([0, 0, 0, 0.05, 0.1, 0.15, 0.2]), 2)
        subtotal = round(unit_price * quantity, 2)
        total_amount = round(subtotal * (1 - discount), 2)
        order_date = start_date + timedelta(days=random.randint(0, date_range))

        # Seasonal boost for Q4
        if order_date.month in (11, 12):
            total_amount = round(total_amount * random.uniform(1.0, 1.3), 2)

        rows.append(
            {
                "order_id": f"ORD{i:05d}",
                "order_date": order_date.strftime("%Y-%m-%d"),
                "customer_id": customer["customer_id"],
                "customer_name": customer["customer_name"],
                "city": customer["city"],
                "country": customer["country"],
                "customer_segment": customer["customer_segment"],
                "product_category": category,
                "product_name": product_name,
                "quantity": quantity,
                "unit_price": unit_price,
                "discount": discount,
                "total_amount": total_amount,
                "payment_method": random.choices(
                    PAYMENT_METHODS, weights=[0.4, 0.3, 0.2, 0.1], k=1
                )[0],
                "order_status": random.choice(STATUSES),
            }
        )

    df = pd.DataFrame(rows)
    # Introduce ~2% missing values for data cleaning demo
    missing_idx = df.sample(frac=0.02, random_state=RANDOM_SEED).index
    df.loc[missing_idx[: len(missing_idx) // 2], "city"] = np.nan
    df.loc[missing_idx[len(missing_idx) // 2 :], "discount"] = np.nan

    return df.sort_values("order_date").reset_index(drop=True)


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    output_path = project_root / "data" / "sales_data.csv"

    customers = generate_customers()
    orders = generate_orders(customers)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    orders.to_csv(output_path, index=False)

    print(f"Generated {len(orders):,} orders -> {output_path}")
    print(f"Date range: {orders['order_date'].min()} to {orders['order_date'].max()}")
    print(f"Total revenue (completed): ${orders.loc[orders['order_status']=='Completed', 'total_amount'].sum():,.2f}")


if __name__ == "__main__":
    main()

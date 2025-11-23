import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker()
n = 5000   # number of rows

products = [
    ("Mobile", "Electronics"), ("Laptop", "Electronics"),
    ("Shoes", "Fashion"), ("Shirt", "Fashion"),
    ("Samosa", "Food"), ("Tea", "Food"),
    ("Headphones", "Electronics"), ("Book", "Stationery")
]

rows = []
for i in range(1, n+1):
    product, category = random.choice(products)

    price = round(abs(np.random.normal(500, 200)), 2)
    if random.random() < 0.02:
        price = None     # missing price

    qty = random.choice([1, 2, 3, -1])  # include negative values

    date = fake.date_between(start_date='-2y', end_date='today')
    if random.random() < 0.01:
        date = "BAD_DATE"

    if random.random() < 0.01:
        product = None

    rows.append([
        1000+i, date, product, category, price, qty,
        fake.random_int(min=1, max=2000), fake.city()
    ])

df = pd.DataFrame(rows, columns=[
    "OrderID","Date","Product","Category",
    "Price","Quantity","CustomerID","City"
])

df.to_excel("../data/sales_raw.xlsx", index=False)
print("Large Excel dataset created: data/sales_raw.xlsx")

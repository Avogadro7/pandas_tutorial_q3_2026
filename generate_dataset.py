"""Generate a deliberately messy sales dataset for Session 1 (Pandas cleaning).

Run:  python generate_dataset.py
Output: data/messy_sales.csv  (~420 rows including injected duplicates)

The messiness is intentional and controlled by a fixed seed so the notebook
solutions stay reproducible. Injected problems:
  - Missing values in city, discount, customer_name
  - Exact duplicate rows and duplicate order_id values
  - Inconsistent city casing / whitespace (Seoul, seoul, SEOUL, " Seoul ")
  - Inconsistent status values (Completed/completed/Complete/Cancelled/Canceled)
  - order_date stored as text, in mixed formats
  - unit_price with currency symbols, commas, and a few junk strings
  - Negative / zero quantities
"""

import csv
import os
import random

random.seed(42)

N_BASE = 400  # base rows before duplicate injection

# --- Reference values -------------------------------------------------------

FIRST_NAMES = [
    "James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael",
    "Linda", "David", "Elizabeth", "Minjun", "Seoyeon", "Jiho", "Hana",
    "Yuna", "Daniel", "Sophia", "Lucas", "Emma", "Noah",
]
LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller",
    "Kim", "Lee", "Park", "Choi", "Jung", "Nguyen", "Davis", "Martinez",
]

# Clean city -> list of messy spellings that should all collapse to it.
CITY_VARIANTS = {
    "Seoul": ["Seoul", "seoul", "SEOUL", " Seoul ", "Seoul "],
    "Busan": ["Busan", "busan", "BUSAN", " Busan"],
    "Incheon": ["Incheon", "incheon", "Incheon "],
    "Daegu": ["Daegu", "daegu", "DAEGU"],
    "Gwangju": ["Gwangju", "gwangju"],
}

# category -> products
CATALOG = {
    "Electronics": ["Laptop", "Smartphone", "Headphones", "Monitor", "Keyboard"],
    "Home": ["Vacuum", "Blender", "Lamp", "Cookware Set", "Air Purifier"],
    "Clothing": ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Cap"],
    "Books": ["Novel", "Cookbook", "Biography", "Textbook", "Comics"],
}
CATEGORY_VARIANTS = {
    "Electronics": ["Electronics", "electronics", "ELECTRONICS", "Electronics "],
    "Home": ["Home", "home", " Home"],
    "Clothing": ["Clothing", "clothing", "CLOTHING"],
    "Books": ["Books", "books"],
}

STATUS_VARIANTS = [
    "Completed", "completed", "Complete",
    "Cancelled", "canceled", "Canceled",
    "Pending", "pending",
]

# Base price range per category
PRICE_RANGE = {
    "Electronics": (80, 1500),
    "Home": (15, 400),
    "Clothing": (10, 200),
    "Books": (5, 60),
}


def messy_date(y, m, d):
    """Return a date as text in one of a few inconsistent formats."""
    fmt = random.choice(["iso", "slash", "us", "junk"])
    if fmt == "iso":
        return f"{y:04d}-{m:02d}-{d:02d}"
    if fmt == "slash":
        return f"{y:04d}/{m:02d}/{d:02d}"
    if fmt == "us":
        return f"{m:02d}/{d:02d}/{y:04d}"
    return "not a date"  # ~junk, will coerce to NaT


def messy_price(value):
    """Return a price as clean float or a messy string (currency/commas/junk)."""
    r = random.random()
    if r < 0.55:
        return f"{value:.2f}"                      # plain numeric string
    if r < 0.75:
        return f"${value:,.2f}"                    # currency + thousands comma
    if r < 0.90:
        return f"{value:,.2f}"                      # thousands comma only
    if r < 0.96:
        return f"$ {value:.2f}"                     # currency with space
    return "N/A"                                    # junk -> NaN after cleaning


def make_row(i):
    clean_cat = random.choice(list(CATALOG.keys()))
    product = random.choice(CATALOG[clean_cat])
    clean_city = random.choice(list(CITY_VARIANTS.keys()))

    # quantity: mostly valid, some zero/negative
    q_roll = random.random()
    if q_roll < 0.05:
        quantity = 0
    elif q_roll < 0.09:
        quantity = -random.randint(1, 3)
    else:
        quantity = random.randint(1, 10)

    lo, hi = PRICE_RANGE[clean_cat]
    base_price = round(random.uniform(lo, hi), 2)

    y, m, d = 2024, random.randint(1, 12), random.randint(1, 28)

    # discount: mostly 0-0.3, sometimes missing
    discount = random.choice([0, 0, 0.05, 0.1, 0.15, 0.2, 0.25])

    customer = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
    # inject inconsistent whitespace / casing into some names
    nr = random.random()
    if nr < 0.10:
        customer = f"  {customer}  "
    elif nr < 0.18:
        customer = customer.lower()
    elif nr < 0.24:
        customer = customer.upper()

    return {
        "order_id": 1000 + i,
        "order_date": messy_date(y, m, d),
        "customer_name": customer,
        "city": random.choice(CITY_VARIANTS[clean_city]),
        "category": random.choice(CATEGORY_VARIANTS[clean_cat]),
        "product": product,
        "quantity": quantity,
        "unit_price": messy_price(base_price),
        "discount": discount,
        "status": random.choice(STATUS_VARIANTS),
    }


def inject_missing(rows):
    for row in rows:
        if random.random() < 0.08:
            row["city"] = ""
        if random.random() < 0.15:
            row["discount"] = ""
        if random.random() < 0.06:
            row["customer_name"] = ""
    return rows


def main():
    rows = [make_row(i) for i in range(N_BASE)]
    rows = inject_missing(rows)

    # Exact-duplicate rows (whole record repeated)
    for _ in range(12):
        rows.append(dict(random.choice(rows)))

    # Duplicate order_id but slightly different record (needs investigation)
    for _ in range(8):
        src = dict(random.choice(rows[:N_BASE]))
        src["quantity"] = random.randint(1, 5)
        rows.append(src)

    random.shuffle(rows)

    fieldnames = [
        "order_id", "order_date", "customer_name", "city", "category",
        "product", "quantity", "unit_price", "discount", "status",
    ]

    out_dir = os.path.join(os.path.dirname(__file__), "data")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "messy_sales.csv")
    with open(out_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {out_path}")


if __name__ == "__main__":
    main()

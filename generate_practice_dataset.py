"""Generate the food-delivery dataset for the Session 1 practice exercise.

Run:  python generate_practice_dataset.py
Output: data/food_delivery_orders.csv  (300 rows)

The practice exercise covers Session 1 up to and including section 10
(inspection -> filtering -> cleaning text -> missing values), so the mess in
this file is limited to what those sections teach:
  - Inconsistent casing / whitespace in city, cuisine, customer_name,
    payment_method and status
  - Alternative spellings that casing alone can't fix (city names written the
    Uzbek way, e.g. "Toshkent"; status typos like "Delivred")
  - Missing values that each mean something different:
        delivery_fee missing -> free-delivery promo   (fill with 0)
        tip missing          -> customer didn't tip    (fill with 0)
        rating missing       -> customer didn't rate   (leave as NaN!)
        city / customer_name -> genuinely unknown      (placeholder)

Numeric columns are already clean numbers and there are no duplicate rows:
type conversion and de-duplication come after section 10, so they are left
out on purpose. Prices are in Uzbek so'm (UZS).

Seeded, so the instructor solutions stay reproducible.
"""

import csv
import os
import random
from datetime import date, timedelta

random.seed(2026)

N_ROWS = 300

FIRST_NAMES = [
    "Aziz", "Dilnoza", "Jasur", "Malika", "Sardor", "Nilufar", "Bekzod",
    "Gulnora", "Otabek", "Kamola", "Timur", "Shahnoza", "Rustam", "Madina",
    "Javohir", "Zarina", "Akmal", "Sevara", "Ulugbek", "Feruza",
]
LAST_NAMES = [
    "Karimov", "Rakhimova", "Tursunov", "Yusupova", "Aliev", "Nazarova",
    "Ismoilov", "Saidova", "Abdullaev", "Ergasheva", "Khodjaev", "Mirzaeva",
]

# Clean city -> spellings that should all end up as the clean city.
# The Uzbek spellings ("Toshkent", "Samarqand", ...) survive .str.title(),
# so participants need a mapping, just like the status column in Session 1.
CITY_VARIANTS = {
    "Tashkent": ["Tashkent", "tashkent", "TASHKENT", " Tashkent ", "Toshkent",
                 "toshkent"],
    "Samarkand": ["Samarkand", "samarkand", "SAMARKAND ", "Samarqand"],
    "Bukhara": ["Bukhara", "bukhara", " Bukhara", "Buxoro"],
    "Namangan": ["Namangan", "namangan", "NAMANGAN"],
    "Andijan": ["Andijan", "andijan", "Andijon"],
}
# Tashkent is the biggest market, so weight it up.
CITY_WEIGHTS = [0.40, 0.18, 0.14, 0.14, 0.14]

# cuisine -> fictional restaurants
RESTAURANTS = {
    "Uzbek": ["Plov Markazi", "Somsa House", "Lagman Lane"],
    "Fast Food": ["Burger Bazaar", "Crispy Corner", "Lavash Lab"],
    "Korean": ["Seoul Bowl", "Kimchi Kitchen"],
    "Turkish": ["Doner Point", "Anatolia Grill"],
    "Italian": ["Pizza Navo", "Pasta Piazza"],
}
CUISINE_VARIANTS = {
    "Uzbek": ["Uzbek", "uzbek", "UZBEK", "Uzbek "],
    "Fast Food": ["Fast Food", "fast food", "FAST FOOD", " Fast food"],
    "Korean": ["Korean", "korean", "KOREAN"],
    "Turkish": ["Turkish", "turkish", " Turkish"],
    "Italian": ["Italian", "italian", "ITALIAN "],
}
CUISINE_WEIGHTS = [0.32, 0.28, 0.14, 0.14, 0.12]

# Typical order value (UZS) per item, per cuisine
PRICE_PER_ITEM = {
    "Uzbek": (25_000, 55_000),
    "Fast Food": (20_000, 45_000),
    "Korean": (45_000, 90_000),
    "Turkish": (30_000, 60_000),
    "Italian": (50_000, 110_000),
}

# Clean status -> messy spellings (lower-casing alone isn't enough)
STATUS_VARIANTS = {
    "delivered": ["Delivered", "delivered", "DELIVERED", "Delivred",
                  " delivered"],
    "cancelled": ["Cancelled", "cancelled", "Canceled", "canceled"],
    "refunded": ["Refunded", "refunded", "Refund"],
}
STATUS_WEIGHTS = [0.78, 0.15, 0.07]

PAYMENT_VARIANTS = {
    "cash": ["Cash", "cash", "CASH"],
    "card": ["Card", "card", "card "],
    "payme": ["Payme", "payme", "PAYME"],
    "click": ["Click", "click", " Click"],
}

START_DATE = date(2026, 10, 1)


def round_to(value, step):
    return int(round(value / step) * step)


def messy_name(name):
    r = random.random()
    if r < 0.10:
        return f"  {name} "
    if r < 0.20:
        return name.lower()
    if r < 0.26:
        return name.upper()
    return name


def make_row(i):
    city = random.choices(list(CITY_VARIANTS), weights=CITY_WEIGHTS)[0]
    cuisine = random.choices(list(RESTAURANTS), weights=CUISINE_WEIGHTS)[0]
    status = random.choices(list(STATUS_VARIANTS), weights=STATUS_WEIGHTS)[0]
    payment = random.choice(list(PAYMENT_VARIANTS))

    items = random.choices(range(1, 9), weights=[18, 24, 20, 14, 10, 7, 4, 3])[0]
    lo, hi = PRICE_PER_ITEM[cuisine]
    order_value = round_to(sum(random.uniform(lo, hi) for _ in range(items)),
                           1_000)

    order_date = START_DATE + timedelta(days=random.randint(0, 60))

    # Missing values, each with its own meaning (see module docstring)
    delivery_fee = round_to(random.uniform(5_000, 18_000), 1_000)
    if random.random() < 0.20:
        delivery_fee = ""                 # free-delivery promo

    tip = round_to(random.uniform(2_000, 15_000), 1_000)
    if random.random() < 0.38:
        tip = ""                          # no tip

    # Ratings skew positive; cancelled/refunded orders are rated less often
    # and lower when they are.
    if status == "delivered":
        rating = random.choices([1, 2, 3, 4, 5], weights=[3, 5, 12, 35, 45])[0]
        if random.random() < 0.22:
            rating = ""                   # customer didn't rate
    else:
        rating = random.choices([1, 2, 3, 4, 5], weights=[40, 30, 15, 10, 5])[0]
        if random.random() < 0.55:
            rating = ""

    customer = messy_name(
        f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
    )
    city_text = random.choice(CITY_VARIANTS[city])
    if random.random() < 0.06:
        city_text = ""
    if random.random() < 0.05:
        customer = ""

    return {
        "delivery_id": 50_001 + i,
        "order_date": order_date.isoformat(),
        "customer_name": customer,
        "city": city_text,
        "restaurant": random.choice(RESTAURANTS[cuisine]),
        "cuisine": random.choice(CUISINE_VARIANTS[cuisine]),
        "items": items,
        "order_value": order_value,
        "delivery_fee": delivery_fee,
        "tip": tip,
        "rating": rating,
        "payment_method": random.choice(PAYMENT_VARIANTS[payment]),
        "status": random.choice(STATUS_VARIANTS[status]),
    }


def main():
    rows = [make_row(i) for i in range(N_ROWS)]

    fieldnames = list(rows[0].keys())
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "food_delivery_orders.csv")
    with open(out_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {out_path}")


if __name__ == "__main__":
    main()

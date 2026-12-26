"""Generate the coffee shop dataset for the Lesson 3 in-class activity.

Run:  python generate_activity_dataset.py
Output: data/coffee_shop_orders.csv  (150 orders)

The data is already clean, so the activity is only about .loc, .iloc and
groupby. A story is planted in it:
  - till Y1 has the MOST refunds, but they are small
  - till S2 has fewer refunds, but they are big and all in the evening, so it
    loses the most money
  - one very large paid order is the single biggest order
Prices are in Uzbek so'm. Seeded.
"""

import csv
import os
import random

random.seed(33)

PRICES = {"Espresso": 15_000, "Latte": 25_000, "Cappuccino": 24_000,
          "Green Tea": 10_000, "Hot Chocolate": 28_000}
TILLS = {"C1": "Chilonzor", "C2": "Chilonzor", "Y1": "Yunusobod",
         "Y2": "Yunusobod", "S1": "Sergeli", "S2": "Sergeli"}
TIMES = ["morning", "afternoon", "evening"]


def order(till, drink=None, cups=None, time=None, status="paid"):
    drink = drink or random.choice(list(PRICES))
    cups = cups or random.randint(1, 5)
    return {
        "branch": TILLS[till],
        "till": till,
        "time_of_day": time or random.choice(TIMES),
        "drink": drink,
        "cups": cups,
        "total": cups * PRICES[drink],
        "status": status,
    }


def main():
    rows = []
    # Till Y1: many small refunds
    for _ in range(11):
        rows.append(order("Y1", random.choice(["Green Tea", "Espresso"]),
                          random.randint(1, 2), status="refunded"))
    # Till S2: a few big evening refunds
    for _ in range(6):
        rows.append(order("S2", random.choice(["Latte", "Hot Chocolate"]),
                          random.randint(7, 10), "evening", "refunded"))
    # Every other till: ordinary refunds, one of them fairly big
    for till, n in {"C1": 3, "C2": 2, "Y2": 3, "S1": 2}.items():
        for _ in range(n):
            rows.append(order(till, cups=random.randint(1, 3), status="refunded"))
    rows.append(order("C1", "Cappuccino", 5, "morning", "refunded"))
    # The single biggest order
    rows.append(order("C2", "Cappuccino", 20, "morning"))
    while len(rows) < 150:
        rows.append(order(random.choice(list(TILLS))))

    random.shuffle(rows)
    rows = [{"order_id": 1001 + i, **r} for i, r in enumerate(rows)]

    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "data", "coffee_shop_orders.csv")
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {path}")


if __name__ == "__main__":
    main()

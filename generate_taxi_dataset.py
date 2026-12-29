"""Generate the taxi dataset for the 20-minute agg/transform practice.

Run:  python generate_taxi_dataset.py
Output: data/taxi_rides.csv  (120 rides)

Already clean, so the practice is only about groupby, .agg() and .transform().
Planted: a few economy and comfort rides cost far more than usual for their
class, but look normal next to a business ride. Fares are in so'm. Seeded.
"""

import csv
import os
import random

random.seed(20)

DRIVERS = ["Bekzod", "Dilshod", "Farrukh", "Gulnora", "Nodira", "Otabek"]
DISTRICTS = ["Chilonzor", "Yunusobod", "Sergeli"]
# class: (start fee, price per km)
PRICES = {"economy": (6_000, 2_000), "comfort": (10_000, 3_000),
          "business": (40_000, 8_000)}


def ride(car_class, km):
    start, per_km = PRICES[car_class]
    return {
        "driver": random.choice(DRIVERS),
        "district": random.choice(DISTRICTS),
        "car_class": car_class,
        "km": km,
        "fare": start + per_km * km,
    }


def main():
    rows = [ride(random.choices(list(PRICES), weights=[5, 3, 2])[0],
                 random.randint(2, 12)) for _ in range(113)]
    rows += [ride("economy", km) for km in (25, 27, 30, 32)]
    rows += [ride("comfort", km) for km in (26, 28, 31)]
    random.shuffle(rows)
    rows = [{"ride_id": 501 + i, **r} for i, r in enumerate(rows)]

    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "data", "taxi_rides.csv")
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {path}")


if __name__ == "__main__":
    main()

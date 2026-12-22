"""Generate the small cinema dataset for the 15-minute practice notebook.

Run:  python generate_quick_practice_dataset.py
Output: data/cinema_bookings.csv  (80 bookings + 6 exact copies + 3 repeated IDs)

Only contains problems taught up to and including duplicates: messy text,
missing values, exact duplicate rows and repeated IDs with different details.
Numbers are already clean. Prices are in Uzbek so'm. Seeded.
"""

import csv
import os
import random

random.seed(15)

FIRST = ["Aziz", "Malika", "Jasur", "Kamola", "Timur", "Zarina", "Sardor", "Madina"]
LAST = ["Karimov", "Yusupova", "Aliev", "Nazarova", "Saidov", "Ergasheva"]
CITIES = {
    "Tashkent": ["Tashkent", "tashkent", "TASHKENT", " Tashkent "],
    "Samarkand": ["Samarkand", "samarkand", "Samarkand "],
    "Bukhara": ["Bukhara", "BUKHARA", " bukhara"],
}
GENRES = ["Comedy", "Action", "Drama", "Animation"]
STATUSES = {
    "paid": ["Paid", "paid", "PAID "],
    "cancelled": ["Cancelled", "canceled", "cancelled"],
}


def make_row(i):
    tickets = random.randint(1, 5)
    city = random.choices(list(CITIES), weights=[5, 3, 2])[0]
    status = random.choices(list(STATUSES), weights=[8, 2])[0]
    name = f"{random.choice(FIRST)} {random.choice(LAST)}"
    return {
        "booking_id": 701 + i,
        "customer_name": random.choice([name, name, name.lower(), f" {name} "]),
        "city": "" if random.random() < 0.08 else random.choice(CITIES[city]),
        "genre": random.choice(GENRES),
        "tickets": tickets,
        "ticket_total": tickets * random.choice([40_000, 50_000, 60_000]),
        "snacks": "" if random.random() < 0.3 else random.randint(2, 12) * 5_000,
        "status": random.choice(STATUSES[status]),
    }


def main():
    base = [make_row(i) for i in range(80)]
    picked = random.sample(base, 9)
    exact = [dict(r) for r in picked[:6]]
    # Same booking_id, different ticket count: needs checking, not deleting
    repeated = []
    for r in picked[6:]:
        price = r["ticket_total"] // r["tickets"]
        tickets = r["tickets"] % 5 + 1
        repeated.append({**r, "tickets": tickets, "ticket_total": tickets * price})
    rows = base + exact + repeated
    random.shuffle(rows)

    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "data", "cinema_bookings.csv")
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {path}")


if __name__ == "__main__":
    main()

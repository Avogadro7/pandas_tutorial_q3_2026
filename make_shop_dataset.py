"""Write the small tables for Lesson 5 (joins and append).

Run:  python make_shop_dataset.py
Output: data/shop/*.csv

The tables are tiny on purpose: students can check every join by eye. The
gaps are planted:
  - order 105 has customer C9, who is not in customers
  - order 106 has product P8, which is not in products
  - customers C5, C6 and products P5, P6 have no January orders
  - orders 103, 106, 108 have no delivery; delivery 120 has no order
  - customers_updated, price_list and delivery_log repeat a key
  - the March files spell one column name differently
Money is in so'm.
"""

import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "shop")

TABLES = {
    "customers": """
customer_id,customer_name,city
C1,Aziz,Tashkent
C2,Malika,Samarkand
C3,Jasur,Tashkent
C4,Kamola,Bukhara
C5,Timur,Samarkand
C6,Zarina,Bukhara
""",
    "products": """
product_id,product_name,category
P1,Notebook,Stationery
P2,Backpack,Bags
P3,Pen,Stationery
P4,Lamp,Electronics
P5,Headphones,Electronics
P6,Water Bottle,Home
""",
    "orders_jan": """
order_id,customer_id,product_id,total
101,C1,P1,60000
102,C2,P2,250000
103,C1,P3,20000
104,C3,P1,40000
105,C9,P2,250000
106,C4,P8,90000
107,C2,P4,120000
108,C3,P3,50000
""",
    "deliveries": """
order_id,courier,days
101,Bek,2
102,Sardor,1
104,Bek,3
105,Olim,2
107,Sardor,1
120,Olim,4
""",
    # Unit 6: the same key twice
    "customers_updated": """
customer_id,customer_name,city
C1,Aziz,Tashkent
C2,Malika,Samarkand
C3,Jasur,Tashkent
C4,Kamola,Bukhara
C5,Timur,Samarkand
C6,Zarina,Bukhara
C2,Malika,Tashkent
""",
    "price_list": """
product_id,price
P1,18000
P2,250000
P3,5000
P4,120000
P5,300000
P6,60000
P1,20000
""",
    "delivery_log": """
order_id,courier,result
101,Bek,delivered
102,Sardor,delivered
104,Bek,nobody home
105,Olim,delivered
107,Sardor,nobody home
104,Bek,delivered
107,Sardor,delivered
""",
    # Units 7 and 8: more months
    "orders_feb": """
order_id,customer_id,product_id,total
201,C5,P5,300000
202,C1,P6,60000
203,C7,P4,120000
204,C2,P1,40000
205,C8,P2,250000
""",
    "orders_mar": """
order_id,customer_id,product_id,Total
301,C6,P5,300000
302,C3,P2,250000
303,C7,P3,30000
304,C4,P6,120000
""",
    "customers_feb": """
customer_id,customer_name,city
C7,Sardor,Tashkent
C8,Nilufar,Bukhara
""",
    "customers_mar": """
customer_id,customer_name,City
C10,Rustam,Samarkand
C11,Lola,Tashkent
""",
    "deliveries_feb": """
order_id,courier,days
201,Olim,2
202,Bek,1
204,Olim,3
205,Olim,2
""",
    "deliveries_mar": """
order_id,Courier,days
301,Sardor,2
302,Bek,2
304,Bek,1
""",
}


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, text in TABLES.items():
        with open(os.path.join(OUT, f"{name}.csv"), "w") as f:
            f.write(text.lstrip("\n"))
    print(f"Wrote {len(TABLES)} tables to {OUT}")


if __name__ == "__main__":
    main()

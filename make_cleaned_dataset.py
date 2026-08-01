"""Replay the Session 1 cleaning steps and export the dataset Session 2 uses.

Run:  python make_cleaned_dataset.py
Input:  data/messy_sales.csv
Output: data/cleaned_orders.csv

Every step here mirrors a step participants performed by hand in Session 1, in
the same order, so the file they load in Session 2 is exactly what they would
have produced themselves. The one addition is the final drop of rows that are
unusable for group-level maths (bad dates, unparseable prices, quantity <= 0).
Session 1 deliberately only *found* those rows; Session 2 divides and averages
`net_total`, so they are removed here and the counts are printed.
"""

import os

import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

STATUS_MAPPING = {
    "complete": "completed",
    "completed": "completed",
    "cancelled": "cancelled",
    "canceled": "cancelled",
    "pending": "pending",
}

OUTPUT_COLUMNS = [
    "order_id",
    "order_date",
    "customer_name",
    "city",
    "category",
    "product",
    "quantity",
    "unit_price",
    "discount",
    "status",
    "gross_total",
    "net_total",
]


def clean(df):
    # --- Text columns (Session 1, section 8) -------------------------------
    df["city"] = df["city"].str.strip().str.title()
    df["category"] = df["category"].str.strip().str.title()
    df["status"] = df["status"].str.strip().str.lower().replace(STATUS_MAPPING)
    df["customer_name"] = df["customer_name"].str.strip().str.title()

    # --- Missing values (section 10) ---------------------------------------
    df["discount"] = df["discount"].fillna(0)
    df["city"] = df["city"].fillna("Unknown")
    df["customer_name"] = df["customer_name"].fillna("Unknown Customer")

    # --- Duplicates (section 11) -------------------------------------------
    df = df.drop_duplicates().copy()

    # --- Data types (section 13) -------------------------------------------
    # The export mixes ISO, slash and US date formats. Pandas 2 infers a single
    # format for the whole column unless told otherwise, which would send most
    # rows to NaT, so parse element by element with format="mixed".
    df["order_date"] = pd.to_datetime(
        df["order_date"], format="mixed", errors="coerce"
    )

    df["unit_price"] = (
        df["unit_price"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

    # --- Derived columns (section 15) --------------------------------------
    df["gross_total"] = (df["quantity"] * df["unit_price"]).round(2)
    df["net_total"] = (df["gross_total"] * (1 - df["discount"])).round(2)

    return df


def drop_unusable(df):
    """Remove rows Session 1 flagged as invalid but left in place."""
    checks = {
        "unparseable order_date": df["order_date"].isna(),
        "missing unit_price": df["unit_price"].isna(),
        "quantity <= 0 or missing": df["quantity"].isna() | (df["quantity"] <= 0),
    }
    for label, mask in checks.items():
        print(f"  dropping {int(mask.sum()):>3} rows — {label}")

    keep = ~(checks["unparseable order_date"]
             | checks["missing unit_price"]
             | checks["quantity <= 0 or missing"])
    return df[keep].reset_index(drop=True)


def main():
    in_path = os.path.join(DATA_DIR, "messy_sales.csv")
    out_path = os.path.join(DATA_DIR, "cleaned_orders.csv")

    df = pd.read_csv(in_path)
    print(f"Read {len(df)} rows from {in_path}")

    df = clean(df)
    df = drop_unusable(df)
    df = df[OUTPUT_COLUMNS]

    df.to_csv(out_path, index=False)
    print(f"Wrote {len(df)} rows to {out_path}")


if __name__ == "__main__":
    main()

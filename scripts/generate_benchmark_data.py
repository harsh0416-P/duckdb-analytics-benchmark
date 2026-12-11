from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


def generate_data(rows, filename):

    rng = np.random.default_rng(42)

    cities = [
        "Mumbai", "Delhi NCR", "Bengaluru",
        "Chennai", "Hyderabad", "Pune",
        "Kolkata", "Ahmedabad"
    ]

    property_types = [
        "Apartment", "Villa", "Office",
        "Retail", "Independent House"
    ]

    area = rng.integers(500, 5001, rows)
    price_per_sqft = rng.integers(3000, 18001, rows)

    df = pd.DataFrame({
        "listing_id": [
            f"PROP-{i:06d}" for i in range(1, rows + 1)
        ],
        "city": rng.choice(cities, rows),
        "type": rng.choice(property_types, rows),
        "area_sqft": area,
        "total_price_lakh": (
            area * price_per_sqft / 100000
        ).round(2),
        "transaction_type": rng.choice(
            ["New Sale", "Resale"], rows
        ),
        "sold": rng.choice(
            [0, 1], rows, p=[0.65, 0.35]
        ),
        "days_on_market": rng.integers(1, 366, rows)
    })

    output = DATA_DIR / filename

    df.to_csv(output, index=False)

    print(f"\nGenerated: {filename}")
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"Missing values: {df.isna().sum().sum()}")
    print(f"Duplicate IDs: {df.listing_id.duplicated().sum()}")
    print(f"Saved: {output}")


if __name__ == "__main__":
    generate_data(600, "indian_business_data.csv")
    generate_data(100000, "indian_business_100k.csv")

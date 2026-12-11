import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from duckdb_engine import DuckDBAnalytics

dataset = ROOT / "data" / "indian_business_100k.csv"

df = pd.read_csv(dataset)
engine = DuckDBAnalytics(dataset)

tests = [
    (
        "City aggregation",
        "city",
        "SELECT city, COUNT(*) AS listings, AVG(total_price_lakh) AS avg_price FROM businesses GROUP BY city",
        {"listings": ("listing_id", "count"),
         "avg_price": ("total_price_lakh", "mean")}
    ),
    (
        "Property aggregation",
        "type",
        "SELECT type, AVG(area_sqft) AS avg_area, AVG(total_price_lakh) AS avg_price FROM businesses GROUP BY type",
        {"avg_area": ("area_sqft", "mean"),
         "avg_price": ("total_price_lakh", "mean")}
    ),
    (
        "Transaction aggregation",
        "transaction_type",
        "SELECT transaction_type, COUNT(*) AS total, AVG(total_price_lakh) AS avg_price FROM businesses GROUP BY transaction_type",
        {"total": ("listing_id", "count"),
         "avg_price": ("total_price_lakh", "mean")}
    )
]

try:
    for name, group, sql, aggregations in tests:

        pandas_result = (
            df.groupby(group)
            .agg(**aggregations)
            .reset_index()
            .sort_values(group)
            .reset_index(drop=True)
        )

        duckdb_result = (
            engine.query(sql)
            .sort_values(group)
            .reset_index(drop=True)
        )

        pd.testing.assert_frame_equal(
            pandas_result,
            duckdb_result,
            check_dtype=False,
            check_exact=False,
            rtol=1e-8,
            atol=1e-8
        )

        print(f"{name}: PASS")

    print("\nAll 3 benchmark correctness tests PASSED.")

finally:
    engine.close()

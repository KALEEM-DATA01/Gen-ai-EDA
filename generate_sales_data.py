"""Create a reproducible sample sales dataset for practicing EDA."""

from pathlib import Path

import numpy as np
import pandas as pd


def generate_sales_data(output_path: Path = Path("sales_data.csv")) -> None:
    """Generate 100,000 transactions and save them as a CSV file."""
    row_count = 100_000

    try:
        # Seed NumPy so each run creates the same sample data.
        np.random.seed(42)

        products_by_category = {
            "Electronics": ["Headphones", "Keyboard", "Mouse", "Monitor"],
            "Clothing": ["T-shirt", "Jeans", "Jacket", "Sneakers"],
            "Home": ["Lamp", "Mug", "Blanket", "Chair"],
            "Books": ["Fiction", "History", "Science", "Cooking"],
        }
        categories = np.array(list(products_by_category))
        category = np.random.choice(categories, size=row_count)
        product = np.array(
            [np.random.choice(products_by_category[item]) for item in category]
        )

        quantity = np.random.randint(1, 11, size=row_count)
        price = np.round(np.random.uniform(5.0, 500.0, size=row_count), 2)
        region = np.random.choice(
            ["North", "South", "East", "West"], size=row_count
        ).astype(object)

        # Apply the requested missing-value rates with exact row counts.
        price[np.random.choice(row_count, size=5_000, replace=False)] = np.nan
        region[np.random.choice(row_count, size=2_000, replace=False)] = None

        # The upper date bound is exclusive, so dates include all of 2024.
        start_date = np.datetime64("2023-01-01")
        end_date = np.datetime64("2025-01-01")
        day_count = int((end_date - start_date) / np.timedelta64(1, "D"))
        date = pd.to_datetime(
            start_date
            + np.random.randint(0, day_count, size=row_count).astype("timedelta64[D]")
        )

        data = pd.DataFrame(
            {
                "transaction_id": np.arange(1, row_count + 1),
                "customer_id": np.random.randint(1_000, 10_001, size=row_count),
                "product": product,
                "category": category,
                "quantity": quantity,
                "price": price,
                "date": date,
                "region": region,
            }
        )
        # Revenue is unknown when price is missing, so it will also be missing.
        data["revenue"] = (data["quantity"] * data["price"]).round(2)
        data = data[
            [
                "transaction_id",
                "customer_id",
                "product",
                "category",
                "quantity",
                "price",
                "revenue",
                "date",
                "region",
            ]
        ]

        data.to_csv(output_path, index=False)

        print(f"Created: {output_path.resolve()}")
        print(f"Rows: {len(data):,}")
        print(f"Columns: {', '.join(data.columns)}")
        print(f"Missing prices: {data['price'].isna().sum():,} (5%)")
        print(f"Missing regions: {data['region'].isna().sum():,} (2%)")
    except (OSError, ValueError) as error:
        print(f"Could not create the sales dataset: {error}")
        raise


if __name__ == "__main__":
    generate_sales_data()

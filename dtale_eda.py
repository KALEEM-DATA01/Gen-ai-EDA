"""Load the sales CSV and open it in D-Tale for interactive EDA."""

from pathlib import Path

import pandas as pd
import dtale


def main() -> None:
    """Load sales_data.csv and launch the local D-Tale interface."""
    csv_path = Path("sales_data.csv")

    try:
        data = pd.read_csv(csv_path)
    except FileNotFoundError:
        print(f"Dataset not found: {csv_path.resolve()}")
        print("Place sales_data.csv in the current working directory and try again.")
        return
    except (OSError, pd.errors.ParserError, UnicodeDecodeError) as error:
        print(f"Could not load {csv_path}: {error}")
        return

    print(f"Loaded {len(data):,} rows and {len(data.columns)} columns.")

    try:
        # Keep D-Tale in this Python process, which works well when run in Spyder.
        instance = dtale.show(data, open_browser=True, subprocess=False)
        print("D-Tale launched successfully.")
        print(f"Open this URL in your browser: {instance._main_url}")
        print("Keep this Python process running while using the D-Tale page.")
    except Exception as error:
        print(f"Could not launch D-Tale: {error}")
        raise


if __name__ == "__main__":
    main()

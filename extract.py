import logging
from pathlib import Path

import pandas as pd

from config import CSV_FILE


def extract_data():
    """Read the source CSV file and return a pandas DataFrame."""
    csv_path = Path(CSV_FILE)
    logging.info("Starting extract phase from %s", csv_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"Source file not found: {csv_path}")

    df = pd.read_csv(csv_path)
    logging.info("Extracted %s rows from %s", len(df), csv_path)
    return df


if __name__ == "__main__":
    df = extract_data()
    print(df.head())
    print("\nShape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())
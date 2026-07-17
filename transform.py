import pandas as pd
import logging

def transform_data(df):
    """
    Cleans and prepares the operational data.
    """

    logging.info("Starting data transformation")

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove rows with missing record IDs
    df = df.dropna(subset=["record_id"])

    # Convert timestamps to datetime format
    df["event_timestamp_utc"] = pd.to_datetime(df["event_timestamp_utc"])

    df["ingested_at_utc"] = pd.to_datetime(df["ingested_at_utc"])

    # Remove extra spaces from text columns
    text_columns = [
        "depot_name",
        "region",
        "source_system",
        "product_code"
    ]

    for col in text_columns:
        df[col] = df[col].astype(str).str.strip()

    logging.info(f"Transformation complete. Rows remaining: {len(df)}")

    return df
from extract import extract_data

if __name__ == "__main__":
    df = extract_data()

    clean_df = transform_data(df)

    print(clean_df.head())

    print("\nShape:", clean_df.shape)

    print("\nData Types:")

    print(clean_df.dtypes)
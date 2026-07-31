import logging

import pandas as pd


def transform_data(df):
    """Clean and normalize the operational data before validation and loading."""
    logging.info("Starting transform phase")

    transformed = df.copy()
    transformed = transformed.drop_duplicates()
    transformed = transformed.dropna(subset=["record_id"])
    transformed = transformed.dropna(subset=["pressure_psi", "temperature_c"])

    transformed["record_id"] = transformed["record_id"].astype(str).str.strip()
    transformed["event_timestamp_utc"] = pd.to_datetime(
        transformed["event_timestamp_utc"], errors="coerce"
    )
    transformed["ingested_at_utc"] = pd.to_datetime(
        transformed["ingested_at_utc"], errors="coerce"
    )

    numeric_columns = ["flow_rate_lpm", "pressure_psi", "temperature_c", "inventory_litres"]
    for column in numeric_columns:
        transformed[column] = pd.to_numeric(transformed[column], errors="coerce")

    text_columns = ["depot_name", "region", "source_system", "product_code"]
    for column in text_columns:
        transformed[column] = transformed[column].astype(str).str.strip()

    logging.info("Transform complete. Rows remaining: %s", len(transformed))
    return transformed


if __name__ == "__main__":
    from extract import extract_data

    df = extract_data()
    clean_df = transform_data(df)

    print(clean_df.head())
    print("\nShape:", clean_df.shape)
    print("\nData Types:")
    print(clean_df.dtypes)
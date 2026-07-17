import pandas as pd
import logging
from config import CSV_FILE

def extract_data():
    """
    Reads the source CSV file and returns a pandas DataFrame.
    """
    try:
        df = pd.read_csv(CSV_FILE)
        logging.info(f"Successfully extracted {len(df)} rows from {CSV_FILE}")
        return df
    except Exception as e:
        logging.error(f"Error extracting data: {e}")
        raise


if __name__ == "__main__":
    df = extract_data()

    print(df.head())

    print("\nShape:", df.shape)

    print("\nColumns:")

    print(df.columns.tolist())
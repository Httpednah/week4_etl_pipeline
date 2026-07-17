import sqlite3
import logging

from config import DB_NAME, TABLE_NAME


def load_data(df):
    """
    Loads the transformed data into SQLite.
    Implements idempotency by replacing the table.
    """

    try:
        logging.info("Starting load process")

        conn = sqlite3.connect(DB_NAME)

        df.to_sql(
            TABLE_NAME,
            conn,
            if_exists="replace",
            index=False
        )

        conn.commit()
        conn.close()

        logging.info(f"Successfully loaded {len(df)} rows")

    except Exception as e:
        logging.exception("Load failed")
        raise
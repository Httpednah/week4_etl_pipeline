import logging
import sqlite3
from pathlib import Path

from config import DB_NAME, TABLE_NAME


def load_data(df):
    """Load the transformed data into SQLite in an idempotent way."""
    logging.info("Starting load phase")

    db_path = Path(DB_NAME)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(db_path)
    try:
        conn.execute(f'DROP TABLE IF EXISTS "{TABLE_NAME}"')
        df.to_sql(TABLE_NAME, conn, index=False)
        conn.commit()
        logging.info("Successfully loaded %s rows into %s", len(df), db_path)
        return len(df)
    except Exception:
        conn.rollback()
        logging.exception("Load failed")
        raise
    finally:
        conn.close()
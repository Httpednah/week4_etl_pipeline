import sqlite3

from config import DB_NAME
from config import TABLE_NAME

def load_data(df):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(f"DELETE FROM {TABLE_NAME}")

    df.to_sql(TABLE_NAME,
              conn,
              if_exists="append",
              index=False)

    conn.commit()

    conn.close()
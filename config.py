from dotenv import load_dotenv
import os

load_dotenv()

DB_NAME = os.getenv("DB_NAME")
CSV_FILE = os.getenv("CSV_FILE")
TABLE_NAME = os.getenv("TABLE_NAME")
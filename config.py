import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

DB_NAME = os.getenv("DB_NAME", str(BASE_DIR / "data" / "operations.db"))
CSV_FILE = os.getenv("CSV_FILE", str(BASE_DIR / "data" / "operational_events_5000.csv"))
TABLE_NAME = os.getenv("TABLE_NAME", "operations")
LOG_FILE = os.getenv("LOG_FILE", str(BASE_DIR / "pipeline.log"))
PRESSURE_MIN = float(os.getenv("PRESSURE_MIN", "0"))
PRESSURE_MAX = float(os.getenv("PRESSURE_MAX", "500"))
TEMPERATURE_MIN = float(os.getenv("TEMPERATURE_MIN", "-50"))
TEMPERATURE_MAX = float(os.getenv("TEMPERATURE_MAX", "100"))
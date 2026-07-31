import logging
from datetime import datetime
from pathlib import Path

from config import LOG_FILE
from extract import extract_data
from load import load_data
from transform import transform_data
from validation import validate_data


def configure_logging():
    log_path = Path(LOG_FILE)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    root_logger = logging.getLogger()
    root_logger.handlers.clear()
    root_logger.setLevel(logging.INFO)

    formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    file_handler = logging.FileHandler(log_path)
    file_handler.setFormatter(formatter)
    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)

    root_logger.addHandler(file_handler)
    root_logger.addHandler(stream_handler)


configure_logging()


def run_pipeline():
    started_at = datetime.utcnow().isoformat()
    logging.info("Pipeline started at %s", started_at)

    try:
        df = extract_data()
        logging.info("Extracted %s rows", len(df))

        transformed_df = transform_data(df)
        logging.info("Transformed %s rows", len(transformed_df))

        if not validate_data(transformed_df):
            raise RuntimeError("Data validation failed")

        loaded_rows = load_data(transformed_df)
        logging.info("Loaded %s rows", loaded_rows)

        logging.info("Pipeline completed successfully")
        print("Pipeline completed successfully!")
        return True

    except Exception as exc:
        logging.exception("Pipeline failed: %s", exc)
        print(exc)
        raise
    finally:
        ended_at = datetime.utcnow().isoformat()
        logging.info("Pipeline ended at %s", ended_at)


if __name__ == "__main__":
    run_pipeline()
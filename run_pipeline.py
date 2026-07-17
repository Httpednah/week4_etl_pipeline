import logging

from extract import extract_data
from transform import transform_data
from load import load_data

logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


def run_pipeline():

    try:

        logging.info("Pipeline started")

        df = extract_data()

        logging.info(f"Extracted {len(df)} rows")

        df = transform_data(df)

        logging.info(f"Transformed {len(df)} rows")

        load_data(df)

        logging.info("Pipeline completed successfully")

        print("Pipeline completed successfully!")

    except Exception as e:

        logging.exception(e)

        print(e)


if __name__ == "__main__":

    run_pipeline()
import great_expectations as gx
import logging

def validate_data(df):
    """
    Validates the dataframe using Great Expectations.
    Returns True if all validations pass.
    """

    logging.info("Starting data validation")

    gx_df = gx.from_pandas(df)

    validations = [

        gx_df.expect_column_values_to_not_be_null("record_id"),

        gx_df.expect_column_values_to_be_unique("record_id"),

        gx_df.expect_column_values_to_be_between(
            "pressure_psi",
            min_value=0,
            max_value=500
        ),

        gx_df.expect_column_values_to_be_between(
            "temperature_c",
            min_value=-50,
            max_value=100
        ),

        gx_df.expect_column_values_to_not_be_null(
            "event_timestamp_utc"
        )

    ]

    for validation in validations:

        if not validation.success:

            logging.error(validation)

            return False

    logging.info("All validations passed")

    return True
from extract import extract_data

if __name__ == "__main__":

    df = extract_data()

    result = validate_data(df)

    print(result)
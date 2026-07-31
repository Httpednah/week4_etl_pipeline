import json
import logging

import pandas as pd

from config import BASE_DIR, PRESSURE_MAX, PRESSURE_MIN, TEMPERATURE_MAX, TEMPERATURE_MIN


def _load_expectation_config():
    config_path = BASE_DIR / "great_expectations" / "expectations" / "ops_data_suite.json"
    with config_path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def validate_data(df):
    """Validate the dataframe using the Great Expectations-style rules from configuration."""
    logging.info("Starting data validation")

    expectations = _load_expectation_config()["expectations"]

    for expectation in expectations:
        expectation_type = expectation["type"]
        column = expectation.get("column")
        kwargs = {key: value for key, value in expectation.items() if key not in {"type", "column"}}

        if expectation_type == "expect_column_values_to_not_be_null":
            if df[column].isna().any():
                logging.error("Validation failed for %s on column %s", expectation_type, column)
                return False
        elif expectation_type == "expect_column_values_to_be_unique":
            if df[column].dropna().duplicated().any():
                logging.error("Validation failed for %s on column %s", expectation_type, column)
                return False
        elif expectation_type == "expect_column_values_to_be_between":
            values = pd.to_numeric(df[column], errors="coerce")
            min_value = kwargs.get("min_value", PRESSURE_MIN)
            max_value = kwargs.get("max_value", PRESSURE_MAX)
            if column == "temperature_c":
                min_value = kwargs.get("min_value", TEMPERATURE_MIN)
                max_value = kwargs.get("max_value", TEMPERATURE_MAX)
            if not ((values >= min_value) & (values <= max_value)).all():
                logging.error("Validation failed for %s on column %s", expectation_type, column)
                return False
        else:
            raise ValueError(f"Unsupported expectation type: {expectation_type}")

    logging.info("All validations passed")
    return True


if __name__ == "__main__":
    from extract import extract_data

    df = extract_data()
    result = validate_data(df)
    print(result)
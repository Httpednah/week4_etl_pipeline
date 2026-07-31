# Week 4 ETL Pipeline

## Project Overview

This project demonstrates a modular ETL pipeline for operational event data. It extracts data from a CSV file, transforms and validates it, and loads the cleaned result into a local SQLite database.

## Features

- Modular extract, transform, load, and validation steps
- Idempotent loading by recreating the target table before each run
- File-based logging to pipeline.log
- Environment-based configuration using python-dotenv
- Great Expectations validation rules for data quality checks

## Project Structure

```text
week4_etl_pipeline/
├── data/
├── great_expectations/
├── config.py
├── extract.py
├── transform.py
├── load.py
├── validation.py
├── run_pipeline.py
├── .env.example
├── README.md
├── requirements.txt
└── pipeline.log
```

## Installation

```bash
pip install -r requirements.txt
```

## Configure

Copy the example environment file and update the values as needed:

```bash
cp .env.example .env
```

Example values:

```env
DB_NAME=data/operations.db
CSV_FILE=data/operational_events_5000.csv
TABLE_NAME=operations
LOG_FILE=pipeline.log
```

## Run the Pipeline

```bash
python run_pipeline.py
```

The script will create the SQLite database and write a detailed log file to pipeline.log.

## Automation Example

A cron job can run the pipeline automatically. Example:

```cron
0 * * * * /home/user/.local/share/virtualenvs/Backend-GBIIbapO/bin/python /home/user/PLP/week4_etl_pipeline/run_pipeline.py >> /home/user/PLP/week4_etl_pipeline/cron.log 2>&1
```

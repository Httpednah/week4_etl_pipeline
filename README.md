# Week 4 ETL Pipeline

## Project Overview

This project demonstrates a modular ETL pipeline built using Python.

## Features

- Extract data from CSV
- Transform and clean data
- Load into SQLite
- Idempotent loading
- Logging
- Environment variables using python-dotenv

## Project Structure

```
week4_etl_pipeline/
│
├── data/
├── config.py
├── extract.py
├── transform.py
├── load.py
├── run_pipeline.py
├── validation.py
├── .env.example
├── README.md
└── requirements.txt
```

## Installation

```bash
pip install -r requirements.txt
```

## Configure

Create a `.env` file:

```
DB_NAME=data/operations.db
CSV_FILE=data/operational_events_5000.csv
TABLE_NAME=operations
```

## Run

```bash
python run_pipeline.py
```
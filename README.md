# Data QA Framework

A complete Data Quality Assurance framework built with Python, Pytest, SQL, and Great Expectations.

## What This Does

- Extracts data from CSV files
- Transforms and cleans data
- Loads into SQLite database
- Validates data quality using SQL queries
- Validates data rules using Great Expectations
- CI/CD pipeline runs all checks automatically

## Tech Stack

- Python
- Pytest
- Pandas
- SQLAlchemy
- Great Expectations
- GitHub Actions (CI/CD)

## How to Run

### Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Run ETL

```bash
python pipeline/etl.py
```

### Run Tests

```bash
pytest tests/ -v
```

## Project Structure

```
DataQA/
├── data/          → raw + processed data
├── pipeline/      → ETL scripts
├── tests/         → SQL + GE validations
├── reports/       → test reports
└── .github/       → CI/CD pipeline
```

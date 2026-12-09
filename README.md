# Business Intelligence Reporting Platform

A lightweight business analytics application using Python, FastAPI, SQLAlchemy, SQLite, and Chart.js.

## Features
- Import sales/business CSV files with row validation.
- KPIs: revenue, cost, gross profit, orders, average order value, units sold, profit margin.
- Monthly, category, and region charts.
- Date and region filters, top-products report, filtered CSV export.
- REST API, Swagger docs, sample dataset, automated tests, Docker.

## Windows setup (PowerShell)
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```
Dashboard: http://127.0.0.1:8000 | Swagger: http://127.0.0.1:8000/docs

## Try the sample
Upload `sample_data/sales_sample.csv` through the dashboard. It is not loaded automatically. Uploads append to the database; use a fresh DB to reset demo data.

## CSV schema
Required headers (case-insensitive): `order_date,order_id,product,category,region,quantity,revenue,cost,customer`. Date format is YYYY-MM-DD. Numeric values must be non-negative. Invalid rows are rejected with an error summary.

## API
- `POST /api/upload` — import CSV
- `GET /api/report` — report; optional `start_date`, `end_date`, `region`
- `GET /api/filters` — region/date filter options
- `GET /api/export.csv` — filtered CSV export
- `GET /health` — health check

## Tests
```powershell
pytest -v
```

## Docker
```powershell
docker compose up --build
```
SQLite persists in `./data`.



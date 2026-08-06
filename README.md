# Equity Profit & Household Cash Flow Tracker

A production-grade Python ETL pipeline that streams live corporate dividend data using `yfinance`, stores it in a normalized local `SQLite` database, and visualizes monthly household cash runways via `Power BI`.

## Tech Stack
* **Language:** Python 3.13+
* **Database:** SQLite3 (Standard Library)
* **Libraries:** Pandas, YFinance
* **Visualization:** Power BI Desktop

## Project Structure
## Repository Structure

```text
EquityTracker/
├── .github/               # GitHub workflows and actions
├── docs/                  # Project documentation files
├── src/                   # Main application source code
│   ├── schema.sql/        # Reusable DB components
│   ├── db_manager.py/     # Helper functions and utilities
│   └── etl_pipeline.py    # Application entry point
├── tests/                 # Automated test suites
├── .gitignore             # Files ignored by Git
├── requirements.txt       # Project dependencies and scripts
└── README.md              # Project overview (this file)
```


## Setup Instructions

1. **Activate Virtual Environment:**
   ```bash
   venv\Scripts\activate
   ```

2. **Initialize Database:**
   ```bash
   python src/db_manager.py
   ```

3. **Run Ingestion Engine:**
   ```bash
   python src/etl_pipeline.py

@REM @echo off
@REM cd /d "E:\Shoaib\ILM\Duniya\Python\EquityTracker"
@REM call venv\Scripts\activate
@REM python src/etl_pipeline.py
@REM exit

@echo off
cls
title Equity Tracker Dashboard - Database Pipeline Driver
echo =====================================================================
echo           EQUITY TRACKER DASHBOARD AUTOMATED DATA ENGINE             
echo =====================================================================
echo.

:CHOOSE_ENGINE
echo Select the Target Database Engine Profile for this run:
echo [1] SQLite (Local File - portfolio.db)
echo [2] PostgreSQL (Local/Remote Instance)
echo [3] Exit
echo.
set /p choice="Enter your selection (1-3): "

if "%choice%"=="1" goto RUN_SQLITE
if "%choice%"=="2" goto RUN_POSTGRES
if "%choice%"=="3" goto EXIT_PROMPT
echo [ERROR] Invalid selection. Please enter 1, 2, or 3.
echo.
goto CHOOSE_ENGINE

:RUN_SQLITE
echo.
echo [STATUS] Setting up environment for SQLite...
set DB_ENGINE=sqlite
goto RUN_PIPELINE

:RUN_POSTGRES
echo.
echo [STATUS] Setting up environment for PostgreSQL...
set DB_ENGINE=postgres
:: Optional: Override default config details here if needed
:: set DB_HOST=localhost
:: set DB_NAME=equity_tracker_db
:: set DB_USER=postgres
:: set DB_PASSWORD=postgres321
goto RUN_PIPELINE

:RUN_PIPELINE
echo [STATUS] Active Target Engine: [%DB_ENGINE%]
echo =====================================================================
echo.

:: 1. Initialize Database Structure and Seed Data
echo Step 1: Validating Database Schema and Seed Data...
python src/db_manager.py
if errorlevel 1 (
    echo.
    echo [CRITICAL ERROR] Database initialization failed!
    echo Check your schema file or connection configurations.
    goto END_PAUSE
)
echo.

:: 2. Execute live yfinance Data Extraction & Ingestion
echo Step 2: Executing Live Market ETL Pipeline Stream...
python src/etl_pipeline.py
if errorlevel 1 (
    echo.
    echo [CRITICAL ERROR] ETL Ingestion pipeline failed!
    echo Check internet connection or stock market data structures.
    goto END_PAUSE
)

echo.
echo =====================================================================
echo [SUCCESS] Pipeline execution loop completed seamlessly!
echo Your dashboard analytics ledger is fully up to date.
echo =====================================================================
goto END_PAUSE

:EXIT_PROMPT
echo.
echo Exiting driver script. No tracking modifications were made.
goto END_NO_PAUSE

:END_PAUSE
echo.
pause
:END_NO_PAUSE

# import psycopg2
# import os

# DB_CONFIG = {
#     "dbname": "equity_tracker_db",
#     "user": "postgres",
#     "password": "postgres321",
#     "host": "localhost",
#     "port": "5432"
# }
# SCHEMA_PATH = os.path.join(os.path.dirname(__file__), 'schema.sql')


# def get_db_connection():
#     """Returns an active PostgreSQL database client connection connection."""
#     return psycopg2.connect(**DB_CONFIG)


# def initialize_database():
#     """Reads schema.sql and builds the tables inside PostgreSQL."""
#     print("Connecting to local PostgreSQL instance...")

#     with open(SCHEMA_PATH, 'r') as f:
#         schema_ddl = f.read()

#     with get_db_connection() as conn:
#         with conn.cursor() as cursor:
#             # BUILD Database Tables
#             cursor.execute(schema_ddl)

#             # Load your target non-BFSI portfolio distribution (Initial ₹5,00,000 deployment)
#             sample_portfolio = [
#                 ('ITC.NS', 'ITC Limited', 700, 428.50, 'FMCG'),
#                 ('TCS.NS', 'Tata Consultancy Services', 35, 4000.00, 'IT'),
#                 ('BEL.NS', 'Bharat Electronics Limited', 450, 222.00, 'Defence')
#             ]

#             cursor.executemany("""
#                 INSERT INTO Portfolio_Holdings (Stock_Ticker, Company_Name, Shares_Owned, Average_Buy_Price, Sector)
#                 VALUES (%s, %s, %s, %s, %s)
#                 ON CONFLICT(stock_ticker) DO UPDATE SET
#                     shares_owned= EXCLUDED.shares_owned,
#                     average_buy_price= EXCLUDED.average_buy_price;
#                 """, sample_portfolio)
#         conn.commit()
#     print("PostgreSQL structures successfully established and seeded.")


# if __name__ == "__main__":
#     initialize_database()

import os
import sqlite3
import psycopg2

# Master Engine Switch Engine - Toggles dynamic environment routes
# Options: 'sqlite' or 'postgres'
DB_ENGINE = os.getenv("DB_ENGINE", "sqlite").lower()

# PostgreSQL Connection Payload Configuration
DB_CONFIG = {
    "dbname": "equity_tracker_db",
    "user": "postgres",
    "password": "postgres321",
    "host": "localhost",
    "port": "5432"
}

# Unified Physical File Routing Paths
DB_PATH = os.path.join(os.path.dirname(
    os.path.dirname(__file__)), 'portfolio.db')
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), 'schema.sql')


def get_db_connection():
    """Dynamically returns an active client connection matching the active engine environment."""
    if DB_ENGINE == "postgres":
        return psycopg2.connect(**DB_CONFIG)
    else:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        # Enforce relational tracking constraints inside the SQLite instance
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn


def initialize_database():
    """Reads schema.sql definitions, splits the exact matching dialect, builds layout tables, and seeds the ledger."""
    print(
        f"Initializing tracking setup utilizing the [{DB_ENGINE.upper()}] engine environment...")

    if not os.path.exists(SCHEMA_PATH):
        print(
            f"Execution Halt: Blueprint asset layout not found at location: {SCHEMA_PATH}")
        return

    with open(SCHEMA_PATH, 'r') as f:
        full_sql_content = f.read()

    # --- THE STRIP & SPLIT LOGIC ---
    # We parse the file by splitting on the exact comment boundaries
    if DB_ENGINE == "postgres":
        # Extract everything that appears AFTER the '-- POSTGRES_DIALECT' comment marker
        target_sql_script = full_sql_content.split(
            "-- POSTGRES_DIALECT")[-1].strip()
    else:
        # Extract the content between '-- SQLITE_DIALECT' and '-- POSTGRES_DIALECT'
        sqlite_section = full_sql_content.split("-- SQLITE_DIALECT")[-1]
        target_sql_script = sqlite_section.split(
            "-- POSTGRES_DIALECT")[0].strip()

    # Your unified structural distribution payload (Tactical ₹5,00,000 non-BFSI deployments)
    sample_portfolio = [
        ('ITC.NS', 'ITC Limited', 700, 428.50, 'FMCG'),
        ('TCS.NS', 'Tata Consultancy Services', 35, 4000.00, 'IT'),
        ('BEL.NS', 'Bharat Electronics Limited', 450, 222.00, 'Defence')
    ]

    conn = get_db_connection()
    try:
        if DB_ENGINE == "postgres":
            with conn.cursor() as cursor:
                # 1. Execute ONLY the clean postgresql script chunk
                cursor.execute(target_sql_script)

                # 2. Complete Postgres high-fidelity ledger mapping tasks
                cursor.executemany("""
                    INSERT INTO portfolio_holdings (stock_ticker, company_name, shares_owned, average_buy_price, sector)
                    VALUES (%s, %s, %s, %s, %s)
                    ON CONFLICT(stock_ticker) DO UPDATE SET
                        shares_owned = EXCLUDED.shares_owned,
                        average_buy_price = EXCLUDED.average_buy_price;
                """, sample_portfolio)
            conn.commit()
            print(
                "PostgreSQL structures successfully established and seed data deployed.")

        else:
            # 1. Execute ONLY the clean SQLite script chunk
            conn.executescript(target_sql_script)

            # 2. Run traditional replacement mapping configurations
            conn.executemany("""
                INSERT OR REPLACE INTO portfolio_holdings (stock_ticker, company_name, shares_owned, average_buy_price, sector)
                VALUES (?, ?, ?, ?, ?);
            """, sample_portfolio)
            conn.commit()
            print(
                "SQLite structural ledger successfully established and seed data deployed.")

    except Exception as e:
        if DB_ENGINE == "postgres":
            conn.rollback()
        print(
            f"Strategic database initialization failed on active workspace engine: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    initialize_database()

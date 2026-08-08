import psycopg2
import os

DB_CONFIG = {
    "dbname": "equity_tracker_db",
    "user": "postgres",
    "password": "postgres321",
    "host": "localhost",
    "port": "5432"
}
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), 'schema.sql')


def get_db_connection():
    """Returns an active PostgreSQL database client connection connection."""
    return psycopg2.connect(**DB_CONFIG)


def initialize_database():
    """Reads schema.sql and builds the tables inside PostgreSQL."""
    print("Connecting to local PostgreSQL instance...")

    with open(SCHEMA_PATH, 'r') as f:
        schema_ddl = f.read()

    with get_db_connection() as conn:
        with conn.cursor() as cursor:
            # BUILD Database Tables
            cursor.execute(schema_ddl)

            # Load your target non-BFSI portfolio distribution (Initial ₹5,00,000 deployment)
            sample_portfolio = [
                ('ITC.NS', 'ITC Limited', 700, 428.50, 'FMCG'),
                ('TCS.NS', 'Tata Consultancy Services', 35, 4000.00, 'IT'),
                ('BEL.NS', 'Bharat Electronics Limited', 450, 222.00, 'Defence')
            ]

            cursor.executemany("""
                INSERT INTO Portfolio_Holdings (Stock_Ticker, Company_Name, Shares_Owned, Average_Buy_Price, Sector)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT(stock_ticker) DO UPDATE SET
                    shares_owned= EXCLUDED.shares_owned,
                    average_buy_price= EXCLUDED.average_buy_price;
                """, sample_portfolio)
        conn.commit()
    print("PostgreSQL structures successfully established and seeded.")


if __name__ == "__main__":
    initialize_database()

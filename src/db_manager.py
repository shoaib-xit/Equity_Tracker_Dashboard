import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'portfolio.db')
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), 'schema.sql')

def get_db_connection():
    """Returns an active SQLite database connection object."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database():
    """Reads schema.sql and builds the target database tables."""
    print("Initializing SQLite database ledger...")
    with open(SCHEMA_PATH, 'r') as f:
        schema_ddl = f.read()
        
    with get_db_connection() as conn:
        conn.executescript(schema_ddl)
        
        # Load your target non-BFSI portfolio distribution (Initial ₹5,00,000 deployment)
        sample_portfolio = [
            ('ITC.NS', 'ITC Limited', 700, 428.50, 'FMCG'),
            ('TCS.NS', 'Tata Consultancy Services', 35, 4000.00, 'IT'),
            ('BEL.NS', 'Bharat Electronics Limited', 450, 222.00, 'Defence')
        ]
        
        conn.executemany("""
            INSERT OR REPLACE INTO Portfolio_Holdings (Stock_Ticker, Company_Name, Shares_Owned, Average_Buy_Price, Sector)
            VALUES (?, ?, ?, ?, ?);
        """, sample_portfolio)
        conn.commit()
    print("Database structure successfully established and seed data deployed.")

if __name__ == "__main__":
    initialize_database()

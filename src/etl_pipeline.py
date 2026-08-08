import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta
from db_manager import get_db_connection


def execute_cash_flow_etl():
    """Extracts holdings from Postgres, transforms live market metrics, and updates timelines."""
    print(f"Executing PostgreSQL ETL stream cycle at: {datetime.now()}")

    with get_db_connection() as conn:
        with conn.cursor() as cursor:
            # 1. EXTRACT: Fetch target holdings
            cursor.execute(
                "SELECT stock_ticker, shares_owned FROM portfolio_holdings;")
            positions = cursor.fetchall()

            # Clear historical schedule records to maintain sync
            cursor.execute("TRUNCATE TABLE cash_flow_schedule;")

            # 2. TRANSFORM & LOAD
            for position in positions:
                ticker, shares = position[0], position[1]
                print(f"Querying global live indicators for: {ticker}")

                ticker_obj = yf.Ticker(ticker)
                div_history = ticker_obj.dividends

                if not div_history.empty:
                    df = div_history.to_frame().reset_index()
                    df['Year'] = df['Date'].dt.year

                    # Filter strictly for corporate actions in the current year
                    current_year = datetime.now().year
                    df_current = df[df['Year'] == current_year]

                    for _, row in df_current.iterrows():
                        payout_per_share = float(row['Dividends'])
                        ex_date_str = row['Date'].strftime('%Y-%m-%d')

                        # Formulate bank landing forecast algorithm
                        ex_date_obj = datetime.strptime(
                            ex_date_str, '%Y-%m-%d')
                        est_pay_date = (
                            ex_date_obj + timedelta(days=30)).strftime('%Y-%m-%d')
                        calculated_profit = float(shares * payout_per_share)

                        # Bulk Load into PostgreSQL transaction records
                        cursor.execute("""
                            INSERT INTO cash_flow_schedule 
                            (stock_ticker, dividend_per_share, ex_dividend_date, estimated_payment_date, gross_profit_amount)
                            VALUES (%s, %s, %s, %s, %s);
                        """, (ticker, payout_per_share, ex_date_str, est_pay_date, calculated_profit))

            conn.commit()
    print("PostgreSQL Ingestion cycle finished seamlessly.")


if __name__ == "__main__":
    execute_cash_flow_etl()

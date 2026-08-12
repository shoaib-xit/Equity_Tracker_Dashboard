# import pandas as pd
# import yfinance as yf
# from datetime import datetime, timedelta
# from db_manager import get_db_connection


# def execute_cash_flow_etl():
#     """Extracts holdings from Postgres, transforms live market metrics, and updates timelines."""
#     print(f"Executing PostgreSQL ETL stream cycle at: {datetime.now()}")

#     with get_db_connection() as conn:
#         with conn.cursor() as cursor:
#             # 1. EXTRACT: Fetch target holdings
#             cursor.execute(
#                 "SELECT stock_ticker, shares_owned FROM portfolio_holdings;")
#             positions = cursor.fetchall()

#             # Clear historical schedule records to maintain sync
#             cursor.execute("TRUNCATE TABLE cash_flow_schedule;")

#             # 2. TRANSFORM & LOAD
#             for position in positions:
#                 ticker, shares = position[0], position[1]
#                 print(f"Querying global live indicators for: {ticker}")

#                 ticker_obj = yf.Ticker(ticker)
#                 div_history = ticker_obj.dividends

#                 if not div_history.empty:
#                     df = div_history.to_frame().reset_index()
#                     df['Year'] = df['Date'].dt.year

#                     # Filter strictly for corporate actions in the current year
#                     current_year = datetime.now().year
#                     df_current = df[df['Year'] == current_year]

#                     for _, row in df_current.iterrows():
#                         payout_per_share = float(row['Dividends'])
#                         ex_date_str = row['Date'].strftime('%Y-%m-%d')

#                         # Formulate bank landing forecast algorithm
#                         ex_date_obj = datetime.strptime(
#                             ex_date_str, '%Y-%m-%d')
#                         est_pay_date = (
#                             ex_date_obj + timedelta(days=30)).strftime('%Y-%m-%d')
#                         calculated_profit = float(shares * payout_per_share)

#                         # Bulk Load into PostgreSQL transaction records
#                         cursor.execute("""
#                             INSERT INTO cash_flow_schedule
#                             (stock_ticker, dividend_per_share, ex_dividend_date, estimated_payment_date, gross_profit_amount)
#                             VALUES (%s, %s, %s, %s, %s);
#                         """, (ticker, payout_per_share, ex_date_str, est_pay_date, calculated_profit))

#             conn.commit()
#     print("PostgreSQL Ingestion cycle finished seamlessly.")


# if __name__ == "__main__":
#     execute_cash_flow_etl()


import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta
from db_manager import get_db_connection, DB_ENGINE


def execute_cash_flow_etl():
    """Extracts active holdings, transforms live market metrics, and updates distribution timelines."""
    print(
        f"Executing [{DB_ENGINE.upper()}] ETL stream cycle at: {datetime.now()}")

    conn = get_db_connection()
    try:
        # Establish cursor handles based on runtime database engine configurations
        if DB_ENGINE == "postgres":
            cursor = conn.cursor()
            param_placeholder = "%s"
            clear_table_query = "TRUNCATE TABLE cash_flow_schedule;"
        else:
            cursor = conn.cursor()  # sqlite3 connection cursor
            param_placeholder = "?"
            clear_table_query = "DELETE FROM cash_flow_schedule;"

        # 1. EXTRACT: Fetch target active ledger positions
        cursor.execute(
            "SELECT stock_ticker, shares_owned FROM portfolio_holdings;")
        raw_positions = cursor.fetchall()

        # Handle unified row unpacking structures safely across both DB drivers
        positions = []
        for row in raw_positions:
            if DB_ENGINE == "postgres":
                positions.append((row[0], row[1]))
            else:
                positions.append((row['stock_ticker'], row['shares_owned']))

        # Clear historical cash flow schedule metrics to maintain dashboard synchronization
        cursor.execute(clear_table_query)

        # 2. TRANSFORM & LOAD
        for ticker, shares in positions:
            print(f"Querying global live indicators for asset: {ticker}")

            ticker_obj = yf.Ticker(ticker)
            div_history = ticker_obj.dividends

            if not div_history.empty:
                df = div_history.to_frame().reset_index()
                df['Year'] = df['Date'].dt.year

                # Filter strictly for corporate cash actions in the current year execution track
                current_year = datetime.now().year
                df_current = df[df['Year'] == current_year]

                for _, row in df_current.iterrows():
                    payout_per_share = float(row['Dividends'])
                    ex_date_str = row['Date'].strftime('%Y-%m-%d')

                    # Formulate expected cash clearing settlement forecast windows (+30 Days)
                    ex_date_obj = datetime.strptime(ex_date_str, '%Y-%m-%d')
                    est_pay_date = (
                        ex_date_obj + timedelta(days=30)).strftime('%Y-%m-%d')
                    calculated_profit = float(shares * payout_per_share)

                    # Dynamic database write operations using the correct driver interpolation format
                    insert_query = f"""
                        INSERT INTO cash_flow_schedule 
                        (stock_ticker, dividend_per_share, ex_dividend_date, estimated_payment_date, gross_profit_amount)
                        VALUES ({param_placeholder}, {param_placeholder}, {param_placeholder}, {param_placeholder}, {param_placeholder});
                    """
                    cursor.execute(insert_query, (ticker, payout_per_share,
                                   ex_date_str, est_pay_date, calculated_profit))

        conn.commit()
        print(
            f"[{DB_ENGINE.upper()}] Ingestion stream pipeline run finished successfully.")

    except Exception as e:
        if DB_ENGINE == "postgres":
            conn.rollback()
        print(
            f"ETL Execution Interrupted: Pipeline transformation loop error encountered: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    execute_cash_flow_etl()

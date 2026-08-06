import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta
from db_manager import get_db_connection

def execute_cash_flow_etl():
    """Extracts holdings, handles live transformations, and loads cash flow profiles."""
    print(f"Executing ETL pipeline runtime sequence at: {datetime.now()}")
    
    with get_db_connection() as conn:
        # 1. EXTRACT: Query current active stock positions
        cursor = conn.cursor()
        cursor.execute("SELECT Stock_Ticker, Shares_Owned FROM Portfolio_Holdings;")
        positions = cursor.fetchall()
        
        # Reset current schedule data to prevent double-counting old projections
        cursor.execute("DELETE FROM Cash_Flow_Schedule;")
        
        # 2. TRANSFORM & LOAD loop
        for position in positions:
            ticker = position['Stock_Ticker']
            shares = position['Shares_Owned']
            
            print(f"Querying global market logs for target ticker: {ticker}")
            ticker_obj = yf.Ticker(ticker)
            div_history = ticker_obj.dividends
            
            if not div_history.empty:
                # Format series to standard Pandas dataframe tracking structures
                df = div_history.to_frame().reset_index()
                df['Year'] = df['Date'].dt.year
                
                # Filter strictly for corporate actions in the current year
                current_year = datetime.now().year
                df_current = df[df['Year'] == current_year]
                
                for _, row in df_current.iterrows():
                    payout_per_share = float(row['Dividends'])
                    ex_date_str = row['Date'].strftime('%Y-%m-%d')
                    
                    # Algorithm: Forecast bank landing date (Ex-Date + 30 days standard)
                    ex_date_obj = datetime.strptime(ex_date_str, '%Y-%m-%d')
                    est_pay_date = (ex_date_obj + timedelta(days=30)).strftime('%Y-%m-%d')
                    
                    # Formulate gross business profit returns
                    calculated_profit = float(shares * payout_per_share)
                    
                    # Load the record back to the database
                    cursor.execute("""
                        INSERT INTO Cash_Flow_Schedule 
                        (Stock_Ticker, Dividend_Per_Share, Ex_Dividend_Date, Estimated_Payment_Date, Gross_Profit_Amount)
                        VALUES (?, ?, ?, ?, ?);
                    """, (ticker, payout_per_share, ex_date_str, est_pay_date, calculated_profit))
                    
        conn.commit()
    print("ETL Data Pipeline processing cycle complete.")

if __name__ == "__main__":
    execute_cash_flow_etl()

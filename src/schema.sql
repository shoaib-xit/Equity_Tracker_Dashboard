CREATE TABLE IF NOT EXISTS Portfolio_Holdings (
    Stock_Ticker TEXT PRIMARY KEY,
    Company_Name TEXT NOT NULL,
    Shares_Owned INTEGER NOT NULL CHECK(Shares_Owned > 0),
    Average_Buy_Price REAL NOT NULL CHECK(Average_Buy_Price > 0),
    Sector TEXT NOT NULL CHECK(Sector IN ('FMCG', 'IT', 'Defence', 'Manufacturing', 'Power_Energy'))
);

CREATE TABLE IF NOT EXISTS Cash_Flow_Schedule (
    Event_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Stock_Ticker TEXT NOT NULL,
    Dividend_Per_Share REAL NOT NULL,
    Ex_Dividend_Date TEXT NOT NULL,
    Estimated_Payment_Date TEXT NOT NULL,
    Gross_Profit_Amount REAL NOT NULL,
    FOREIGN KEY (Stock_Ticker) REFERENCES Portfolio_Holdings(Stock_Ticker)
);
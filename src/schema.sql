-- -- Drop tables if they exist to support initialization reruns
-- DROP TABLE IF EXISTS cash_flow_schedule CASCADE;
-- DROP TABLE IF EXISTS portfolio_holdings CASCADE;

-- -- core ledger tracking your deployed capital allocations
-- CREATE TABLE portfolio_holdings (
--         stock_ticker VARCHAR(15) PRIMARY KEY,
--         company_name VARCHAR(100) NOT NULL,
--         shares_owned INT NOT NULL CHECK(shares_owned > 0),
--         average_buy_price NUMERIC(10,2) NOT NULL CHECK(average_buy_price > 0.00),
--         sector VARCHAR(50) NOT NULL CHECK(sector IN ('FMCG','IT','Defence','Manufacturing','Power Energy'))
-- );

-- -- transactional schedule tracking corporate profit disbursements
-- CREATE TABLE cash_flow_schedule (
--         event_id SERIAL PRIMARY KEY,
--         stock_ticker VARCHAR(15) REFERENCES portfolio_holdings(stock_ticker) ON DELETE CASCADE,
--         dividend_per_share NUMERIC(10,2) NOT NULL,
--         ex_dividend_date DATE NOT NULL,
--         estimated_payment_date DATE NOT NULL,
--         gross_profit_amount NUMERIC(12,2) NOT NULL
-- );

-- ==========================================
-- SQLITE_DIALECT
-- ==========================================
DROP TABLE IF EXISTS cash_flow_schedule;
DROP TABLE IF EXISTS portfolio_holdings;

CREATE TABLE portfolio_holdings (
    stock_ticker TEXT PRIMARY KEY,
    company_name TEXT NOT NULL,
    shares_owned INTEGER NOT NULL CHECK(shares_owned > 0),
    average_buy_price REAL NOT NULL CHECK(average_buy_price > 0.00),
    sector TEXT NOT NULL CHECK(sector IN ('FMCG','IT','Defence','Manufacturing','Power Energy'))
);

CREATE TABLE cash_flow_schedule (
    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
    stock_ticker TEXT REFERENCES portfolio_holdings(stock_ticker) ON DELETE CASCADE,
    dividend_per_share REAL NOT NULL,
    ex_dividend_date TEXT NOT NULL,
    estimated_payment_date TEXT NOT NULL,
    gross_profit_amount REAL NOT NULL
);

-- ==========================================
-- POSTGRES_DIALECT
-- ==========================================
DROP TABLE IF EXISTS cash_flow_schedule CASCADE;
DROP TABLE IF EXISTS portfolio_holdings CASCADE;

CREATE TABLE portfolio_holdings (
    stock_ticker VARCHAR(15) PRIMARY KEY,
    company_name VARCHAR(100) NOT NULL,
    shares_owned INT NOT NULL CHECK(shares_owned > 0),
    average_buy_price NUMERIC(10,2) NOT NULL CHECK(average_buy_price > 0.00),
    sector VARCHAR(50) NOT NULL CHECK(sector IN ('FMCG','IT','Defence','Manufacturing','Power Energy'))
);

CREATE TABLE cash_flow_schedule (
    event_id SERIAL PRIMARY KEY,
    stock_ticker VARCHAR(15) REFERENCES portfolio_holdings(stock_ticker) ON DELETE CASCADE,
    dividend_per_share NUMERIC(10,2) NOT NULL,
    ex_dividend_date DATE NOT NULL,
    estimated_payment_date DATE NOT NULL,
    gross_profit_amount NUMERIC(12,2) NOT NULL
);

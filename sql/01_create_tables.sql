-- Create logical table structures for the Revenue Operations Analytics Layer.
-- These statements are written in portable SQL style for documentation and
-- can be adapted to DuckDB, SQLite, Athena, SQL Server, or Snowflake.

CREATE TABLE accounts (
    account_id VARCHAR,
    account_name VARCHAR,
    industry VARCHAR,
    segment VARCHAR,
    region VARCHAR,
    owner_rep_id VARCHAR,
    customer_since DATE,
    employee_count INTEGER,
    account_health_score INTEGER
);

CREATE TABLE sales_reps (
    rep_id VARCHAR,
    rep_name VARCHAR,
    region VARCHAR,
    team VARCHAR
);

CREATE TABLE products (
    product_id VARCHAR,
    product_name VARCHAR,
    product_category VARCHAR,
    base_arr DECIMAL(12, 2)
);

CREATE TABLE opportunities (
    opportunity_id VARCHAR,
    account_id VARCHAR,
    product_id VARCHAR,
    stage VARCHAR,
    probability DECIMAL(5, 2),
    opportunity_amount DECIMAL(12, 2),
    created_date DATE,
    expected_close_date DATE,
    source VARCHAR,
    forecast_category VARCHAR
);

CREATE TABLE contracts (
    contract_id VARCHAR,
    account_id VARCHAR,
    product_id VARCHAR,
    contract_start_date DATE,
    contract_end_date DATE,
    term_months INTEGER,
    arr DECIMAL(12, 2),
    auto_renew_flag BOOLEAN,
    contract_status VARCHAR,
    payment_terms VARCHAR
);

CREATE TABLE invoices (
    invoice_id VARCHAR,
    contract_id VARCHAR,
    account_id VARCHAR,
    invoice_date DATE,
    invoice_amount DECIMAL(12, 2),
    invoice_status VARCHAR,
    days_past_due INTEGER
);

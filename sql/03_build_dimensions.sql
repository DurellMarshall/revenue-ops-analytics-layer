-- Build dimension tables for Power BI reporting.

CREATE VIEW dim_account AS
SELECT
    a.account_id,
    a.account_name,
    a.industry,
    a.segment,
    a.region,
    a.owner_rep_id,
    sr.rep_name,
    sr.team,
    a.customer_since,
    a.employee_count,
    a.account_health_score
FROM accounts a
LEFT JOIN sales_reps sr
    ON a.owner_rep_id = sr.rep_id;

CREATE VIEW dim_product AS
SELECT
    product_id,
    product_name,
    product_category,
    base_arr
FROM products;

CREATE VIEW dim_sales_rep AS
SELECT
    rep_id,
    rep_name,
    region,
    team
FROM sales_reps;

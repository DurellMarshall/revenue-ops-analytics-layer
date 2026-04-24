-- Create reporting views for Power BI consumption.

CREATE VIEW account_revenue_summary AS
SELECT
    fc.account_id,
    da.account_name,
    da.industry,
    da.segment,
    da.region,
    da.rep_name,
    SUM(CASE WHEN fc.valid_arr_flag THEN fc.arr ELSE 0 END) AS total_arr,
    SUM(CASE WHEN fc.renewal_due_180_days THEN fc.arr ELSE 0 END) AS renewal_exposure,
    SUM(CASE WHEN fc.renewal_risk_flag THEN fc.arr ELSE 0 END) AS revenue_at_risk,
    COUNT(fc.contract_id) AS active_contracts
FROM fact_contracts fc
LEFT JOIN dim_account da
    ON fc.account_id = da.account_id
GROUP BY
    fc.account_id,
    da.account_name,
    da.industry,
    da.segment,
    da.region,
    da.rep_name;

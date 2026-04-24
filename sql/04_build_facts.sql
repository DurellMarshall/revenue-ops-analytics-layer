-- Build fact tables for pipeline, contracts, invoices, and revenue reporting.

CREATE VIEW fact_pipeline AS
SELECT
    o.*,
    p.product_name,
    p.product_category,
    o.opportunity_amount * o.probability AS weighted_pipeline,
    CASE WHEN o.stage NOT IN ('Closed Won', 'Closed Lost') THEN TRUE ELSE FALSE END AS is_open,
    CASE WHEN o.stage = 'Closed Won' THEN TRUE ELSE FALSE END AS is_closed_won,
    CASE WHEN o.stage = 'Closed Lost' THEN TRUE ELSE FALSE END AS is_closed_lost
FROM opportunities o
LEFT JOIN products p
    ON o.product_id = p.product_id;

CREATE VIEW fact_contracts AS
SELECT
    c.*,
    a.account_health_score,
    a.segment,
    a.industry,
    CASE WHEN c.arr > 0 THEN TRUE ELSE FALSE END AS valid_arr_flag,
    CASE WHEN c.contract_end_date IS NULL THEN TRUE ELSE FALSE END AS missing_end_date_flag,
    CASE
        WHEN c.contract_end_date BETWEEN CURRENT_DATE AND CURRENT_DATE + INTERVAL '180 days'
        THEN TRUE ELSE FALSE
    END AS renewal_due_180_days,
    CASE
        WHEN c.contract_end_date BETWEEN CURRENT_DATE AND CURRENT_DATE + INTERVAL '180 days'
             AND a.account_health_score < 65
             AND c.arr > 0
        THEN TRUE ELSE FALSE
    END AS renewal_risk_flag
FROM contracts c
LEFT JOIN accounts a
    ON c.account_id = a.account_id;

CREATE VIEW fact_invoices AS
SELECT
    i.*,
    c.product_id,
    c.contract_status,
    CASE WHEN i.invoice_status = 'Paid' THEN i.invoice_amount ELSE 0 END AS paid_amount,
    CASE WHEN i.invoice_status <> 'Paid' THEN i.invoice_amount ELSE 0 END AS open_amount,
    CASE WHEN i.invoice_status IN ('Late', 'Disputed') THEN TRUE ELSE FALSE END AS late_or_disputed_flag
FROM invoices i
LEFT JOIN contracts c
    ON i.contract_id = c.contract_id;

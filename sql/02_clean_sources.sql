-- Clean source exports and standardize data types.

-- Example cleaning logic:
-- 1. Standardize date fields.
-- 2. Remove invalid negative ARR from valid reporting metrics.
-- 3. Preserve exceptions for data quality reporting instead of silently
--    deleting them.

SELECT
    contract_id,
    account_id,
    product_id,
    contract_start_date,
    contract_end_date,
    term_months,
    arr,
    CASE WHEN arr > 0 THEN TRUE ELSE FALSE END AS valid_arr_flag,
    CASE WHEN contract_end_date IS NULL THEN TRUE ELSE FALSE END AS missing_end_date_flag,
    auto_renew_flag,
    contract_status,
    payment_terms
FROM contracts;

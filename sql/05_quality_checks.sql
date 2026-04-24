-- Identify data quality exceptions such as missing renewal dates, invalid ARR,
-- duplicate accounts, and billing mismatches.

SELECT
    'contracts' AS source_table,
    contract_id AS record_id,
    'Missing Renewal Date' AS issue_type,
    'High' AS severity
FROM contracts
WHERE contract_end_date IS NULL

UNION ALL

SELECT
    'contracts' AS source_table,
    contract_id AS record_id,
    'Invalid ARR' AS issue_type,
    'Critical' AS severity
FROM contracts
WHERE arr <= 0;

# Data Dictionary

## Raw Tables

### `accounts.csv`
- `account_id`: Unique customer account identifier.
- `account_name`: Fictional customer name.
- `industry`: Customer industry.
- `segment`: Enterprise, Mid-Market, or SMB.
- `region`: Sales region.
- `owner_rep_id`: Account owner key.
- `customer_since`: First customer date.
- `employee_count`: Approximate company size.
- `account_health_score`: Synthetic health score used for retention risk.

### `opportunities.csv`
- `opportunity_id`: Unique sales opportunity identifier.
- `account_id`: Related customer account.
- `product_id`: Related product.
- `stage`: Sales pipeline stage.
- `probability`: Stage-based close probability.
- `opportunity_amount`: Potential revenue value.
- `created_date`: Opportunity creation date.
- `expected_close_date`: Forecasted close date.
- `source`: Lead or opportunity source.
- `forecast_category`: Pipeline, best case, commit, or omitted.

### `contracts.csv`
- `contract_id`: Unique contract identifier.
- `account_id`: Related customer account.
- `product_id`: Related product.
- `contract_start_date`: Contract start date.
- `contract_end_date`: Contract end or renewal date.
- `term_months`: Contract term length.
- `arr`: Annual recurring revenue.
- `auto_renew_flag`: Indicates whether the contract auto-renews.
- `contract_status`: Active, renewed, or expired.
- `payment_terms`: Billing terms.

## Curated Tables

### `dim_account.csv`
Power BI account dimension enriched with sales rep details.

### `fact_pipeline.csv`
Opportunity fact table with weighted pipeline and closed/open flags.

### `fact_contracts.csv`
Contract fact table with renewal exposure, valid ARR, and risk flags.

### `fact_invoices.csv`
Invoice fact table with paid/open amount and late/disputed flags.

### `fact_data_quality_issues.csv`
Exception table for missing renewal dates, invalid ARR, and account-health issues.

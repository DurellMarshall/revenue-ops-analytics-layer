# Power BI Build Guide

## Data To Load

Load the CSV files from:

`data/curated`

Recommended tables:

- `dim_account.csv`
- `dim_product.csv`
- `dim_sales_rep.csv`
- `fact_pipeline.csv`
- `fact_contracts.csv`
- `fact_invoices.csv`
- `fact_data_quality_issues.csv`
- `account_revenue_summary.csv`
- `executive_summary_metrics.csv`

## Relationships

Create these relationships:

- `dim_account[account_id]` -> `fact_pipeline[account_id]`
- `dim_account[account_id]` -> `fact_contracts[account_id]`
- `dim_account[account_id]` -> `fact_invoices[account_id]`
- `dim_product[product_id]` -> `fact_pipeline[product_id]`
- `dim_product[product_id]` -> `fact_contracts[product_id]`
- `dim_product[product_id]` -> `fact_invoices[product_id]`
- `dim_sales_rep[rep_id]` -> `dim_account[owner_rep_id]`

Use single-direction filtering unless Power BI requires otherwise for a specific visual.

## Dashboard Pages

### 1. Executive Overview

Recommended visuals:

- KPI cards: Total ARR, Weighted Pipeline, Renewal Exposure, Revenue at Risk, Data Quality Issues
- Bar chart: ARR by segment
- Bar chart: ARR by industry
- Line chart: invoice revenue over time
- Table: top accounts by ARR and revenue at risk

### 2. Pipeline Health

Recommended visuals:

- Funnel or bar chart: pipeline by stage
- Matrix: weighted pipeline by region and rep
- Scatter: opportunity amount vs probability
- KPI cards: open pipeline, win rate, average deal size

### 3. Renewal & Churn Risk

Recommended visuals:

- KPI cards: renewal exposure, revenue at risk, contracts due in 180 days
- Table: accounts with renewal risk
- Bar chart: revenue at risk by segment
- Bar chart: renewal exposure by owner

### 4. Revenue Forecasting

Recommended visuals:

- Line chart: actual invoice revenue by month
- Column chart: forecast category by expected close month
- KPI card: forecast variance
- Matrix: product category by revenue

### 5. Data Quality Monitor

Recommended visuals:

- KPI card: data quality issue count
- Bar chart: issues by type
- Bar chart: issues by severity
- Table: record-level exceptions

## Portfolio Notes

For screenshots, capture one full-page image per dashboard page. The most important screenshots for Carrd are:

1. Executive Overview
2. Data Quality Monitor
3. Pipeline Health

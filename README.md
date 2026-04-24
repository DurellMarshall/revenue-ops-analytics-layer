# Revenue Operations Analytics Layer

## Project Summary

This project is a mini analytics engineering and business intelligence build for revenue operations reporting. It turns synthetic CRM, contract, invoice, product, account, and sales pipeline data into a curated reporting layer and a five-page Power BI dashboard.

The purpose of the project is to show the work behind reliable executive reporting: raw data generation, curated tables, dimension and fact modeling, business metric definitions, DAX measures, data quality monitoring, dashboard design, and documentation.

In plain language:

> I built the reporting foundation behind an executive revenue operations dashboard.

## Business Problem

Leadership needs a reliable way to monitor revenue performance, sales pipeline health, renewal exposure, churn risk, forecast activity, and data quality. In many organizations, this reporting is fragmented across CRM exports, contract files, billing records, account ownership tables, and manual spreadsheets.

This project solves that problem by creating a structured analytics layer that converts fragmented operational data into Power BI-ready reporting tables and reusable business metrics.

## Business Questions Answered

- How much annual recurring revenue does the business currently have?
- How much open and weighted pipeline exists?
- Which customer segments and industries drive ARR?
- Which contracts are approaching renewal?
- How much revenue is exposed or at risk?
- Which sales reps and forecast categories drive pipeline value?
- Which products contribute the most ARR?
- What data quality issues could affect reporting accuracy?

## Dashboard Preview

![Revenue Operations Executive Overview](images/dashboard_screenshots/executive-overview.png)

Additional dashboard pages:

- [Pipeline Health](images/dashboard_screenshots/pipeline-health.png)
- [Renewal & Churn Risk](images/dashboard_screenshots/renewal-churn-risk.png)
- [Revenue Forecasting](images/dashboard_screenshots/revenue-forecasting.png)
- [Data Quality Monitor](images/dashboard_screenshots/data-quality-monitor.png)

## Tools Used

- `Python`: synthetic data generation and curated dataset creation
- `SQL`: documented transformation logic, table design, quality checks, and reporting views
- `Power BI`: semantic model, relationships, dashboard visuals, and executive reporting
- `DAX`: reusable business measures
- `Markdown`: documentation, metric definitions, and project case study

## Data Model

The project uses a simple star-schema-style model.

Dimension tables:

- `dim_account`
- `dim_product`
- `dim_sales_rep`

Fact tables:

- `fact_pipeline`
- `fact_contracts`
- `fact_invoices`
- `fact_data_quality_issues`

Supporting tables:

- `account_revenue_summary`
- `executive_summary_metrics`

The model connects facts to dimensions using common business keys such as `account_id`, `product_id`, and `rep_id`.

## Core Metrics

Power BI measures include:

- `Total ARR`
- `Total MRR`
- `Weighted Pipeline`
- `Open Pipeline`
- `Renewal Exposure`
- `Revenue at Risk`
- `Contracts Due in 180 Days`
- `Closed Won Opportunities`
- `Closed Opportunities`
- `Win Rate %`
- `Average Deal Size`
- `Data Quality Issues`

## Dashboard Pages

### 1. Executive Overview

High-level view of ARR, weighted pipeline, renewal exposure, revenue at risk, data quality issues, ARR by segment, ARR by industry, invoice revenue trend, and top accounts by revenue and risk.

### 2. Pipeline Health

Pipeline-focused view showing open pipeline, weighted pipeline, win rate, average deal size, closed-won opportunities, pipeline by stage, pipeline by sales rep, pipeline by forecast category, and opportunity detail.

### 3. Renewal & Churn Risk

Risk-focused view showing renewal exposure, revenue at risk, contracts due in 180 days, risk by customer segment, renewal exposure by industry, account-level renewal detail, and revenue at risk by sales rep.

### 4. Revenue Forecasting

Forecast-focused view showing invoice revenue trends, weighted pipeline by forecast category, ARR by product, and forecast detail by account and product.

### 5. Data Quality Monitor

Data trust view showing data quality issue count, issues by type, issues by severity, issues by source table, and record-level exception detail.

## Key Insights From The Synthetic Dataset

- Total ARR is approximately `$9.37M`.
- Weighted pipeline is approximately `$5.25M` in executive summary metrics.
- The detailed pipeline table contains approximately `$8.53M` in weighted pipeline across all included records.
- Renewal exposure in the modeled window is approximately `$973K`.
- Revenue at risk is approximately `$364K`.
- The model contains `18` data quality issues that could affect reporting trust.
- Mid-market accounts represent the largest ARR segment in the dataset.
- Data quality exceptions include missing renewal dates, invalid ARR values, and low account health indicators.

## Project Workflow

1. Defined the revenue operations reporting problem.
2. Generated synthetic raw data for accounts, reps, products, opportunities, contracts, invoices, and data quality issues.
3. Built curated reporting tables from raw source-style data.
4. Modeled dimensions and facts for Power BI.
5. Documented SQL-style transformation and quality-check logic.
6. Loaded curated tables into Power BI using Power Query.
7. Validated relationships between dimension and fact tables.
8. Created DAX measures for reusable business metrics.
9. Built a five-page Power BI dashboard.
10. Documented the project process, skills demonstrated, and reusable DAX patterns.

## Skills Demonstrated

- Business intelligence development
- Power BI dashboard design
- DAX measure creation
- Power Query import and cleanup
- Data modeling with dimensions and facts
- Revenue operations reporting
- Pipeline analysis
- Renewal and churn-risk reporting
- Data quality monitoring
- SQL-style transformation logic
- Technical documentation
- Executive reporting and business storytelling

## Repository Structure

```text
revenue-ops-analytics-layer/
  README.md
  Revenue_Ops_Analytics_Layer.pbix
  data/
    raw/
    curated/
  sql/
  python/
  dax/
  docs/
  images/
    dashboard_screenshots/
```

## Supporting Documentation

- [Process Walkthrough](docs/process_walkthrough.md)
- [What I Built And Skills Demonstrated](docs/what_i_built_and_skills.md)
- [Build Log](docs/build_log.md)
- [DAX Business Patterns Guide](docs/dax_business_patterns_guide.md)
- [Power BI Build Guide](docs/power_bi_build_guide.md)
- [Data Dictionary](docs/data_dictionary.md)
- [Metric Definitions](docs/metric_definitions.md)
- [Architecture](docs/architecture.md)
- [Assumptions](docs/assumptions.md)

## Screenshot Status

Dashboard screenshots are exported in:

- `images/dashboard_screenshots/executive-overview.png`
- `images/dashboard_screenshots/pipeline-health.png`
- `images/dashboard_screenshots/renewal-churn-risk.png`
- `images/dashboard_screenshots/revenue-forecasting.png`
- `images/dashboard_screenshots/data-quality-monitor.png`

The original screenshot capture file is retained at:

`images/dashboard_screenshots/PBIX Photos.docx`

## Portfolio Positioning

This project is designed to position the work beyond a basic dashboard. It demonstrates the ability to build a reporting-ready analytics layer, define reusable metrics, validate data quality, and turn operational data into executive-ready insights.

Best-fit role alignment:

- BI Developer
- Power BI Developer
- Business Intelligence Analyst
- Analytics Engineer foundation
- Business Systems Analyst
- Revenue Operations Analyst
- Senior Data Analyst

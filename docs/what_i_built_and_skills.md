# What I Built And What Skills It Demonstrates

This file explains the project in a way that helps with interviews, resumes, LinkedIn, and portfolio writeups.

## Project Summary

I built a mini revenue operations analytics layer that turns raw operational data into a Power BI-ready reporting model.

The project does not stop at making a dashboard. It shows the background work required to make reporting reliable: generating realistic source data, structuring raw and curated layers, modeling dimensions and facts, defining metrics, tracking data quality issues, and preparing the dataset for Power BI.

In simple terms:

> I built the reporting foundation behind an executive revenue dashboard.

## What I Did

### 1. Designed The Business Scenario

I defined a revenue operations reporting problem where leadership needs visibility into:

- annual recurring revenue
- sales pipeline health
- renewal exposure
- revenue at risk
- invoice activity
- data quality issues

Skill demonstrated:

- Business analysis
- Requirements thinking
- KPI planning
- Executive reporting design

### 2. Created A Synthetic Source-System Dataset

I created realistic synthetic data representing common business systems:

- customer accounts
- sales representatives
- products
- sales opportunities
- contracts
- invoices
- data quality exceptions

Skill demonstrated:

- Data generation
- Data modeling
- Understanding source-system exports
- Creating realistic business test data

### 3. Built Raw And Curated Data Layers

I separated the project into:

- `data/raw`: source-style exports
- `data/curated`: cleaned, reporting-ready tables

This mirrors how companies separate operational data from analytics-ready data in warehouses, lakehouses, and reporting platforms.

Skill demonstrated:

- Data pipeline thinking
- Analytics engineering fundamentals
- Data organization
- Source-to-report workflow design

### 4. Modeled Dimensions And Facts

I structured the curated data into dimension and fact tables.

Dimensions:

- `dim_account`
- `dim_product`
- `dim_sales_rep`

Facts:

- `fact_pipeline`
- `fact_contracts`
- `fact_invoices`
- `fact_data_quality_issues`

Skill demonstrated:

- Star schema concepts
- Dimensional modeling
- BI data modeling
- Power BI model planning

### 5. Created Business Metrics

I defined metrics used in executive revenue reporting:

- Total ARR
- MRR
- Weighted Pipeline
- Renewal Exposure
- Revenue at Risk
- Win Rate
- Forecast Variance
- Data Quality Issue Count

Skill demonstrated:

- KPI definition
- Metric governance
- Revenue analytics
- Finance and operations reporting

### 6. Added Data Quality Logic

The dataset includes intentional issues such as:

- missing renewal dates
- invalid ARR values
- low account health
- late or disputed invoices

These issues are preserved for reporting instead of being hidden.

Skill demonstrated:

- Data quality analysis
- Exception reporting
- Auditability
- Root-cause thinking
- Controls mindset

### 7. Prepared Power BI-Ready Tables

I loaded each curated CSV into Power BI as its own query/table.

Because the files had different schemas, I did not combine them into one file. Instead, each CSV became a separate model table.

Skill demonstrated:

- Power Query
- Data loading
- Query organization
- BI model setup
- Troubleshooting import and header-promotion issues

Practical lesson:

When using Power BI's Folder connector, the first view showed file metadata such as file name, extension, date modified, and binary content. That was not the actual business data. I had to drill into each file's `Binary` content, import the CSV, and promote the first row as headers where needed.

This helped me understand the difference between:

- folder metadata
- file binary content
- the actual tabular dataset Power BI needs for modeling

### 8. Planned Power BI Relationships

I planned relationships between dimensions and facts using keys such as:

- `account_id`
- `product_id`
- `rep_id`

Skill demonstrated:

- Relationship modeling
- One-to-many model design
- Filter flow awareness
- Power BI semantic model design

Practical lesson:

After loading the tables, I reviewed the model view to confirm that the tables had usable business keys such as `account_id`, `product_id`, and `rep_id`. When a table still showed generic columns like `Column1`, `Column2`, or file metadata fields, that meant the import needed cleanup before relationships could be trusted.

### 9. Documented The Project

I created project documentation:

- README
- architecture notes
- data dictionary
- metric definitions
- assumptions
- process walkthrough
- Power BI build guide
- DAX measure notes

Skill demonstrated:

- Technical documentation
- Business documentation
- Portfolio communication
- Knowledge transfer

## Skills This Project Shows

### Business Intelligence

- Power BI model planning
- Dashboard requirements
- Executive KPI design
- Reporting layer development
- Data storytelling

### Analytics Engineering Foundations

- Raw-to-curated data flow
- Dimension and fact modeling
- Metric definitions
- Data quality checks
- Documentation-first workflow

### Data Analysis

- Revenue analysis
- Pipeline analysis
- Renewal risk analysis
- Invoice and payment analysis
- Account segmentation

### Power Query / Power BI

- Loading multiple source files
- Managing queries
- Preparing tables for relationships
- Planning DAX measures
- Designing dashboard pages

### SQL And Data Modeling

- Table design
- Join logic
- Reporting views
- Cleaning logic
- Quality check queries

### Business Systems Thinking

- Understanding how operational systems feed reports
- Thinking like an ERP / CRM / warehouse user
- Translating messy source data into trusted reporting
- Building a mini version of a reporting warehouse layer

## How To Explain This In An Interview

Short version:

> I built a revenue operations analytics layer that takes synthetic CRM, contract, invoice, and account data and turns it into a Power BI-ready reporting model. The project includes raw and curated data layers, dimension and fact tables, data quality checks, metric definitions, and documentation. It was designed to show the work behind reliable executive reporting, not just dashboard visuals.

More technical version:

> I designed a small analytics engineering workflow using synthetic revenue operations data. I structured the data into raw and curated layers, modeled accounts, products, and reps as dimensions, created fact tables for pipeline, contracts, invoices, and data quality issues, and documented the SQL-style transformation logic. The model supports Power BI reporting on ARR, weighted pipeline, renewal exposure, revenue at risk, invoice status, and data quality exceptions.

Business value version:

> The project solves a common business reporting problem: leadership needs reliable visibility into revenue, pipeline, renewals, and data quality, but the source data is fragmented. I built the reporting foundation that turns those fragmented exports into a trusted model for executive dashboards.

## Resume Bullet Ideas

- Built a revenue operations analytics layer using synthetic CRM, contract, invoice, and account data to demonstrate raw-to-curated reporting workflows.
- Modeled dimension and fact tables for Power BI reporting, including accounts, products, sales reps, pipeline, contracts, invoices, and data quality exceptions.
- Defined executive reporting metrics including ARR, weighted pipeline, renewal exposure, revenue at risk, win rate, and data quality issue count.
- Created documentation covering data dictionary, metric definitions, assumptions, architecture, and Power BI build guidance.
- Designed data quality logic to surface missing renewal dates, invalid ARR values, and account-risk indicators for auditability.

## LinkedIn / Portfolio Description

Revenue Operations Analytics Layer

Built a mini analytics engineering project that converts synthetic CRM, contract, invoice, product, and account data into a Power BI-ready reporting model. The project includes raw and curated data layers, dimension and fact tables, SQL-style transformation logic, metric definitions, data quality checks, DAX measure planning, and technical documentation. Designed to demonstrate how reliable executive dashboards are built from structured reporting foundations.

## What This Project Helps Prove

This project helps position me beyond a basic analyst role.

It shows I can:

- understand business reporting needs
- structure data for analysis
- build a trusted reporting layer
- think in dimensions and facts
- define reusable business metrics
- identify data quality risks
- prepare data for Power BI
- document the workflow clearly

The strongest positioning is:

> BI Developer / Analytics Engineer foundation / Business Systems Analyst with reporting and data quality strengths.

## Build Log

### Power BI Import And Modeling Notes

- Loaded curated CSV files from `data/curated` using Power BI's Folder connector.
- Created separate queries for each curated CSV because the files had different schemas.
- Used `Drill Down` on each file's `Binary` content to load the actual CSV table instead of file metadata.
- Promoted headers on tables where Power BI initially displayed generic column names.
- Removed an accidental standalone binary query created from a misclick.
- Confirmed model tables included expected business fields such as `account_id`, `product_id`, `rep_id`, `arr`, `weighted_pipeline`, and `issue_type`.
- Started reviewing relationships in Model view to connect dimensions to fact tables.

This part of the build demonstrated practical Power Query troubleshooting, not just following a clean tutorial.

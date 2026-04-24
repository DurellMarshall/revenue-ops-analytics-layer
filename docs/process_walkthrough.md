# Process Walkthrough

This file explains the project workflow in plain language so the process is easy to understand and explain after the build is complete.

## 1. Project Goal

The goal is to build a mini analytics layer for revenue operations reporting.

Instead of only creating a Power BI dashboard, this project shows the background work that makes a dashboard trustworthy:

- raw data
- cleaned tables
- dimensions and facts
- business metric definitions
- data quality checks
- Power BI model relationships
- executive dashboard visuals

This is similar in concept to what a reporting warehouse or tool like NetSuite Analytics Warehouse does behind the scenes.

## 2. Raw Data Layer

The first layer is synthetic operational data created for the project.

Raw files are stored in:

`data/raw`

Raw source files:

- `accounts.csv`
- `sales_reps.csv`
- `products.csv`
- `opportunities.csv`
- `contracts.csv`
- `invoices.csv`
- `data_quality_issues.csv`

These represent source-system exports from tools like CRM, contract management, billing, and account ownership systems.

## 3. Curated Reporting Layer

The raw data was transformed into reporting-ready tables.

Curated files are stored in:

`data/curated`

Curated tables:

- `dim_account.csv`
- `dim_product.csv`
- `dim_sales_rep.csv`
- `fact_pipeline.csv`
- `fact_contracts.csv`
- `fact_invoices.csv`
- `fact_data_quality_issues.csv`
- `account_revenue_summary.csv`
- `executive_summary_metrics.csv`

The curated layer is what Power BI should connect to. This keeps the dashboard cleaner and avoids building visuals directly on messy raw exports.

## 4. Dimension Tables

Dimension tables describe business entities.

In this project:

- `dim_account` describes customers/accounts.
- `dim_product` describes products/services.
- `dim_sales_rep` describes sales owners and teams.

These tables are used for slicers, filters, groupings, labels, and relationships.

## 5. Fact Tables

Fact tables hold measurable business activity.

In this project:

- `fact_pipeline` stores opportunity/pipeline activity.
- `fact_contracts` stores contract ARR, renewal exposure, and risk flags.
- `fact_invoices` stores billed revenue, open amounts, and late/disputed invoices.
- `fact_data_quality_issues` stores exceptions that need review.

These tables are used to calculate metrics.

## 6. What You Did In Power Query

In Power BI, the curated folder was loaded with the Folder connector.

Because the CSV files have different columns, they could not be combined into one table.

Instead, each CSV was turned into its own query:

- filtered the folder query to one file name
- clicked the `Binary` value in the `Content` column
- loaded that CSV as its own table
- renamed the query to match the table name

This created a separate Power BI table for each curated dataset.

During the process, a few practical issues came up:

- Some queries initially showed file metadata instead of business columns.
- The `Binary` value had to be drilled into before the real CSV table appeared.
- Some files needed `Use First Row as Headers`.
- One accidental binary query was created by misclicking and was deleted.

These are normal Power Query cleanup steps and are part of real BI work.

## 7. Why The Original Folder Query Exists

The original `curated` query is the folder-level source query.

It shows the list of files in the curated folder.

It is useful as a staging query, but it usually should not be loaded into the Power BI model as a reporting table.

After all individual tables are created, the original `curated` query can be set to `Enable Load = Off`.

## 8. Next Step: Relationships

After loading the tables, the next step is to connect them in the Power BI model.

Recommended relationships:

- `dim_account[account_id]` to `fact_pipeline[account_id]`
- `dim_account[account_id]` to `fact_contracts[account_id]`
- `dim_account[account_id]` to `fact_invoices[account_id]`
- `dim_product[product_id]` to `fact_pipeline[product_id]`
- `dim_product[product_id]` to `fact_contracts[product_id]`
- `dim_product[product_id]` to `fact_invoices[product_id]`
- `dim_sales_rep[rep_id]` to `dim_account[owner_rep_id]`

This creates a simple star-schema-style model.

## 9. What This Demonstrates To Employers

This project shows more than dashboard creation.

It demonstrates:

- data modeling
- SQL-style transformation logic
- Power BI model design
- business metric definition
- data quality monitoring
- revenue operations reporting
- analytics engineering habits

The portfolio story is:

> I built a reporting-ready analytics layer from messy operational data, then used Power BI to turn it into executive-ready insight.

## 10. Final Portfolio Story

The final project should communicate:

- the business problem
- how the data was structured
- what transformations were needed
- what metrics were defined
- how data quality was monitored
- what insights the dashboard produced
- what improvements could be added next

This positions the project as a BI developer / analytics engineering project, not just a dashboard.

# Build Log

This is the running project log for the Revenue Operations Analytics Layer. It records what was built, what decisions were made, issues encountered, fixes applied, and what skills each step demonstrates.

## 2026-04-22: June 2026 Job Search Plan Added

What was done:

- Created `docs/june_2026_job_search_plan.md`.
- Defined the target role families for Charlotte-area `110k-120k` roles.
- Clarified the main recruiter positioning around BI Developer, ERP/Business Systems Analyst, Power BI, NetSuite/ERP data, reporting automation, migration, and reconciliation.
- Documented a four-week plan covering applications, recruiter outreach, portfolio polish, ERP project buildout, and interview preparation.

Why it was done:

- The project is now being used as part of a near-term job search campaign, not just as a portfolio build.
- The goal is to start applying this week while using the Revenue Ops project as immediate proof and the ERP reconciliation project as the next credibility layer.

Skills demonstrated:

- Career positioning
- Portfolio strategy
- Recruiter messaging
- Application planning
- Project-to-role mapping

## Documentation Rule Going Forward

Every major project step should be recorded here, including:

- what was done
- why it was done
- what issue or decision came up
- how it was resolved
- what skill it demonstrates
- what the next step is

The goal is to preserve the real build story, not just the polished final version.

## 2026-04-21: Project Scaffold Created

What was done:

- Created the project folder under `D:\Documents\Portfolio`.
- Created a GitHub-ready folder structure.
- Added folders for raw data, curated data, SQL scripts, Python scripts, DAX notes, documentation, and dashboard screenshots.

Why it was done:

- The project needs to be organized like a real portfolio/repo project.
- Separating raw data, curated data, scripts, and documentation makes the workflow easier to explain.

Skills demonstrated:

- Project organization
- Repo structure planning
- Documentation-first workflow

## 2026-04-21: Synthetic Raw Data Generated

What was done:

- Created `generate_synthetic_data.py`.
- Generated synthetic operational datasets:
  - `accounts.csv`
  - `sales_reps.csv`
  - `products.csv`
  - `opportunities.csv`
  - `contracts.csv`
  - `invoices.csv`
  - `data_quality_issues.csv`

Why it was done:

- The project needed realistic but fictional business data that could be safely shared publicly.
- The data represents exports from CRM, contract, billing, and account ownership systems.

Skills demonstrated:

- Synthetic data generation
- Business scenario design
- Source-system thinking
- Python scripting

## 2026-04-21: Curated Reporting Layer Generated

What was done:

- Created `build_curated_model.py`.
- Transformed raw data into Power BI-ready curated tables:
  - `dim_account.csv`
  - `dim_product.csv`
  - `dim_sales_rep.csv`
  - `fact_pipeline.csv`
  - `fact_contracts.csv`
  - `fact_invoices.csv`
  - `fact_data_quality_issues.csv`
  - `account_revenue_summary.csv`
  - `executive_summary_metrics.csv`

Why it was done:

- Dashboards should not be built directly on messy operational exports.
- The curated layer creates a cleaner reporting foundation similar to a small warehouse or analytics layer.

Skills demonstrated:

- Raw-to-curated data workflow
- Dimensional modeling
- BI data preparation
- Analytics engineering foundations

## 2026-04-21: SQL And Documentation Added

What was done:

- Added SQL scripts for logical table creation, cleaning, dimensions, facts, quality checks, and reporting views.
- Added documentation for architecture, metric definitions, data dictionary, assumptions, Power BI guidance, and skills demonstrated.

Why it was done:

- The project needs technical proof behind the dashboard.
- Documentation helps explain the business logic and makes the portfolio easier to review.

Skills demonstrated:

- SQL documentation
- Metric governance
- Data dictionary writing
- Technical communication

## 2026-04-21: Power BI Folder Import Started

What was done:

- Loaded the curated data folder into Power BI using the Folder connector.
- Created separate queries for each curated CSV because the files had different schemas.

Issue encountered:

- Power BI initially showed folder metadata fields such as file name, extension, modified date, and `Binary` content instead of actual business columns.

Resolution:

- Used `Drill Down` on the `Binary` value for each file to load the actual CSV contents.
- Promoted headers where Power BI initially showed `Column1`, `Column2`, etc.
- Deleted an accidental standalone binary query created by a misclick.

Skills demonstrated:

- Power Query troubleshooting
- Folder connector workflow
- CSV import cleanup
- Header promotion
- Model validation

## 2026-04-21: Power BI Model Review Started

What was done:

- Confirmed that the Power BI model began showing real business fields such as:
  - `account_id`
  - `product_id`
  - `rep_id`
  - `arr`
  - `weighted_pipeline`
  - `issue_type`
- Reviewed the model view and began checking relationships between dimensions and fact tables.

Why it matters:

- Relationships should only be created after confirming that the tables loaded correctly.
- If a table still shows metadata fields or generic column names, the model is not ready.

Skills demonstrated:

- Semantic model validation
- Relationship planning
- BI model troubleshooting

## 2026-04-21: Relationship Cardinality Confirmed

What was checked:

- Reviewed an auto-created relationship between `fact_pipeline[account_id]` and `dim_account[account_id]`.
- Confirmed Power BI showed `Many to one (*:1)`.
- Confirmed cross-filter direction was `Single`.
- Confirmed the relationship was active.

Why it was correct:

- Fact tables can contain many rows for the same account.
- Dimension tables should contain one row per account.
- In Power BI, this is displayed as `Many to one` when the fact table is listed first.

Skill demonstrated:

- Understanding fact-to-dimension relationships
- Relationship cardinality validation
- Semantic model review before building measures

## 2026-04-21: Power BI Relationship Snapshot Reviewed

What was checked:

- Reviewed Power BI's Manage Relationships screen.
- Confirmed the core auto-detected relationships included facts connected to dimensions by:
  - `account_id`
  - `product_id`
  - `rep_name`
  - `contract_id`

Notes:

- Most core relationships were active.
- Some secondary relationships were inactive, which is normal when Power BI detects multiple possible paths.
- The primary model is still usable because the main fact-to-dimension relationships are active.

Skill demonstrated:

- Reviewing auto-detected relationships instead of blindly trusting them
- Understanding active vs inactive relationships
- Recognizing that BI models can include useful disconnected or inactive support tables

## 2026-04-21: First DAX Measure Set Created

What was done:

- Created the first 12 Power BI measures:
  - `Average Deal Size`
  - `Closed Opportunities`
  - `Closed Won Opportunities`
  - `Contracts Due in 180 Days`
  - `Data Quality Issues`
  - `Open Pipeline`
  - `Renewal Exposure`
  - `Revenue at Risk`
  - `Total ARR`
  - `Total MRR`
  - `Weighted Pipeline`
  - `Win Rate %`

Why it matters:

- These measures create a reusable business metric layer.
- The dashboard can now use consistent definitions instead of rebuilding calculations inside each visual.

Skills demonstrated:

- DAX measure creation
- Business metric definition
- Using aggregation functions such as `SUM`, `AVERAGE`, and `COUNTROWS`
- Using `DIVIDE` for safe ratio calculations
- Using `CALCULATE` for filtered metrics
- Translating business questions into reusable measures

## 2026-04-21: DAX Pattern Guide Started

What was done:

- Created `docs/dax_business_patterns_guide.md`.
- Added reusable DAX structures for common business reporting questions.

Why it matters:

- Many companies ask similar reporting questions even when their systems and table names differ.
- Understanding the reusable pattern makes DAX easier to transfer across projects and jobs.

Skills demonstrated:

- DAX pattern recognition
- Metric documentation
- Building reusable reporting knowledge

Follow-up expansion:

- Expanded the guide with more business-question patterns:
  - variance against target
  - share of total
  - account concentration
  - time-window metrics
  - overdue counts
  - risk counts
  - exception rates
  - rolling period metrics
  - month-over-month change
  - ranking
  - selected context labels

## Next Step

Format the Executive Overview dashboard page and add clear titles, labels, and visual hierarchy.

## 2026-04-21: Executive Overview Draft Built

What was done:

- Built the first Power BI dashboard page draft.
- Added KPI cards for:
  - `Total ARR`
  - `Weighted Pipeline`
  - `Renewal Exposure`
  - `Revenue at Risk`
  - `Data Quality Issues`
- Added supporting visuals:
  - Total ARR by segment
  - Total ARR by industry
  - Invoice amount by year
  - Account-level table with ARR, renewal exposure, and revenue at risk

Why it matters:

- This page acts as the executive landing page for the project.
- It answers the first leadership question: how much revenue exists, how much is in the pipeline, where is renewal exposure, and where is risk?

Skills demonstrated:

- Dashboard layout
- KPI selection
- Executive reporting design
- Translating a semantic model into business-facing visuals

## 2026-04-21: Executive Overview Formatting Lessons

What was learned:

- Number formatting is usually handled by selecting the measure or column in the Data pane, then using `Measure tools` or `Column tools`.
- Visual display names are handled from the selected visual's field wells in the Build visual pane.
- Table column labels can be renamed with `Rename for this visual` without changing the underlying model field name.
- Excessive decimal places are fixed by formatting the measure or column, not by editing the visual title.

Examples:

- `Total ARR`, `Renewal Exposure`, and `Revenue at Risk` were formatted as currency measures.
- `account_health_score` should be formatted as a whole number.
- `account_name` can display as `Account` inside the table visual while remaining `account_name` in the data model.

Skills demonstrated:

- Power BI field formatting
- Visual-level display cleanup
- Executive dashboard polish

Final page 1 cleanup:

- Used visual-specific column formatting to remove decimals from `Avg Health Score`.
- Confirmed the Executive Overview page shows clean KPI cards, revenue charts, invoice trend, and account risk table.
- Page 1 is ready as the project MVP executive landing page.

## 2026-04-21: Pipeline Health Page Built

What was done:

- Duplicated the Executive Overview page to preserve layout consistency.
- Renamed the page content to `Pipeline Health`.
- Added KPI cards for:
  - `Open Pipeline`
  - `Weighted Pipeline`
  - `Win Rate %`
  - `Average Deal Size`
  - `Closed Won Opportunities`
- Added supporting visuals:
  - Weighted Pipeline by Stage
  - Pipeline by Sales Rep
  - Pipeline by Forecast Category
  - Open Opportunities Detail table

Why it matters:

- This page explains the health of the sales pipeline and helps leadership understand what revenue is expected, where opportunities sit, and which reps or forecast categories are driving pipeline value.

Skills demonstrated:

- Power BI page duplication and layout reuse
- Pipeline reporting
- Sales performance analysis
- Forecast category analysis
- Visual-level table cleanup

## 2026-04-21: Renewal & Churn Risk Page Built

What was done:

- Created the `Renewal & Churn Risk` dashboard page.
- Added KPI cards for:
  - `Renewal Exposure`
  - `Revenue at Risk`
  - `Contracts Due in 180 Days`
  - `Total ARR`
  - `Data Quality Issues`
- Added supporting visuals:
  - Revenue at Risk by Segment
  - Renewal Exposure by Industry
  - Accounts with Renewal Exposure and Risk
  - Revenue at Risk by Sales Rep

Why it matters:

- This page identifies renewal exposure and revenue risk before contracts expire.
- It connects account health, renewal dates, and revenue exposure into one risk-monitoring view.

Skills demonstrated:

- Renewal risk reporting
- Churn-risk framing
- Account health monitoring
- Executive risk dashboard design
- Sorting and formatting risk-focused tables

## 2026-04-21: Revenue Forecasting Page Built

What was done:

- Created the `Revenue Forecasting` dashboard page.
- Added KPI cards for:
  - `Total ARR`
  - `Total MRR`
  - `Weighted Pipeline`
  - `Open Pipeline`
  - `Average Deal Size`
- Added supporting visuals:
  - Monthly Invoice Revenue Trend
  - Weighted Pipeline by Forecast Category
  - Forecast Detail by Account and Product
  - ARR by Product

Why it matters:

- This page connects billed invoice trends with expected pipeline and product-level revenue performance.
- It helps explain where revenue has come from, what is expected, and which products drive ARR.

Skills demonstrated:

- Revenue trend analysis
- Forecast category reporting
- Product performance analysis
- Time-based visual refinement
- Table-level forecast detail reporting

## 2026-04-21: Data Quality Monitor Page Built

What was done:

- Created the `Data Quality Monitor` dashboard page.
- Added KPI cards for:
  - `Data Quality Issues`
  - `Revenue at Risk`
  - `Contracts Due in 180 Days`
  - `Total ARR`
  - `Renewal Exposure`
- Added supporting visuals:
  - Issues by Type
  - Issues by Severity
  - Issues by Source Table
  - Data Quality Exception Detail

Why it matters:

- This page shows that the dashboard does not only report business outcomes; it also monitors whether the underlying data can be trusted.
- It highlights exceptions such as missing renewal dates, invalid ARR, and low account health indicators.

Skills demonstrated:

- Data quality monitoring
- Exception reporting
- Auditability
- Controls-minded reporting
- BI trust and validation storytelling

## 2026-04-21: Five-Page Dashboard MVP Completed

Pages completed:

- Executive Overview
- Pipeline Health
- Renewal & Churn Risk
- Revenue Forecasting
- Data Quality Monitor

Project status:

- The core Power BI dashboard MVP is complete.
- Remaining work is final polish, screenshots, README/case study completion, and optional publishing/GitHub setup.

## 2026-04-21: Power BI File Saved And Screenshots Captured

What was done:

- Saved the Power BI file as `Revenue_Ops_Analytics_Layer.pbix`.
- Captured dashboard page screenshots into `images/dashboard_screenshots/PBIX Photos.docx`.

Notes:

- The Word document is acceptable as a temporary screenshot capture method.
- Later, screenshots can be exported as individual PNG files for GitHub and Carrd.

Skills demonstrated:

- Project asset management
- Portfolio screenshot capture
- Keeping visual proof with the project files

## 2026-04-22: README Case Study Finalized

What was done:

- Rewrote the project `README.md` from a planning document into a portfolio-ready case study.
- Added sections for:
  - project summary
  - business problem
  - business questions answered
  - tools used
  - data model
  - core metrics
  - dashboard pages
  - key insights
  - project workflow
  - skills demonstrated
  - repository structure
  - supporting documentation
  - portfolio positioning

Why it matters:

- The project now has a written case study that explains the business value and technical work behind the dashboard.
- This makes it easier to share on GitHub, Carrd, LinkedIn, and in interviews.

Skills demonstrated:

- Portfolio case-study writing
- Business storytelling
- Technical communication
- Translating project work into hiring-manager language

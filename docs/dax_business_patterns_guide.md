# DAX Business Patterns Guide

This guide captures reusable DAX patterns for common business reporting needs. The goal is to understand the structure so the same ideas can transfer across companies, datasets, and industries.

Use placeholders like:

- `fact_table`
- `dimension_table`
- `amount_column`
- `date_column`
- `status_column`
- `id_column`
- `flag_column`

## 1. Total Amount

Business question:

> What is the total value of this metric?

Pattern:

```DAX
Total Amount =
SUM(fact_table[amount_column])
```

Example:

```DAX
Total ARR =
SUM(fact_contracts[arr])
```

Use for:

- revenue
- spend
- invoice amount
- pipeline value
- contract value

## 2. Monthly Equivalent

Business question:

> What is the monthly value of an annual metric?

Pattern:

```DAX
Monthly Amount =
DIVIDE([Annual Amount], 12)
```

Example:

```DAX
Total MRR =
DIVIDE([Total ARR], 12)
```

Use for:

- ARR to MRR
- annual budget to monthly budget
- annual forecast to monthly forecast

## 3. Filtered Total

Business question:

> What is the total value for only a specific subset?

Pattern:

```DAX
Filtered Total =
CALCULATE(
    SUM(fact_table[amount_column]),
    fact_table[status_column] = "Target Status"
)
```

Example:

```DAX
Open Pipeline =
CALCULATE(
    SUM(fact_pipeline[weighted_pipeline]),
    fact_pipeline[is_open] = TRUE()
)
```

Use for:

- open pipeline
- paid invoices
- active contracts
- late orders
- high-risk renewals

## 4. Count Rows

Business question:

> How many records are in this table or category?

Pattern:

```DAX
Record Count =
COUNTROWS(fact_table)
```

Example:

```DAX
Data Quality Issues =
COUNTROWS(fact_data_quality_issues)
```

Use for:

- number of issues
- number of invoices
- number of contracts
- number of opportunities

## 5. Conditional Count

Business question:

> How many records meet a condition?

Pattern:

```DAX
Conditional Count =
CALCULATE(
    COUNTROWS(fact_table),
    fact_table[flag_column] = TRUE()
)
```

Example:

```DAX
Contracts Due in 180 Days =
CALCULATE(
    COUNTROWS(fact_contracts),
    fact_contracts[renewal_due_180_days] = TRUE()
)
```

Use for:

- contracts due soon
- late invoices
- open cases
- high-risk accounts
- failed quality checks

## 6. Ratio / Percentage

Business question:

> What percentage of records achieved a target outcome?

Pattern:

```DAX
Rate % =
DIVIDE([Successful Count], [Total Count])
```

Example:

```DAX
Win Rate % =
DIVIDE(
    [Closed Won Opportunities],
    [Closed Opportunities]
)
```

Use for:

- win rate
- renewal rate
- on-time delivery rate
- completion rate
- error rate

## 7. Average Value

Business question:

> What is the average value per record?

Pattern:

```DAX
Average Amount =
AVERAGE(fact_table[amount_column])
```

Example:

```DAX
Average Deal Size =
AVERAGE(fact_pipeline[opportunity_amount])
```

Use for:

- average deal size
- average invoice amount
- average contract value
- average order value

## 8. Weighted Value

Business question:

> What is the expected value after applying probability or weighting?

Pattern:

```DAX
Weighted Value =
SUMX(
    fact_table,
    fact_table[amount_column] * fact_table[probability_column]
)
```

Example:

```DAX
Weighted Pipeline =
SUM(fact_pipeline[weighted_pipeline])
```

Alternative if the weighted column does not already exist:

```DAX
Weighted Pipeline =
SUMX(
    fact_pipeline,
    fact_pipeline[opportunity_amount] * fact_pipeline[probability]
)
```

Use for:

- sales pipeline
- forecasted revenue
- risk-weighted exposure
- probability-adjusted demand

## 9. Distinct Count

Business question:

> How many unique entities are represented?

Pattern:

```DAX
Unique Count =
DISTINCTCOUNT(fact_table[id_column])
```

Use for:

- unique customers
- unique contracts
- unique vendors
- unique products
- unique tickets

## 10. Variance Against Target

Business question:

> How far are we above or below target?

Pattern:

```DAX
Variance =
[Actual Amount] - [Target Amount]
```

```DAX
Variance % =
DIVIDE([Variance], [Target Amount])
```

Use for:

- actual vs forecast
- actual vs budget
- revenue vs target
- spend vs budget
- pipeline vs quota

## 11. Share Of Total

Business question:

> What percentage of the total comes from this segment, product, region, or customer?

Pattern:

```DAX
Share of Total % =
DIVIDE(
    [Total Amount],
    CALCULATE([Total Amount], ALL(dimension_table[grouping_column]))
)
```

Use for:

- revenue concentration
- customer concentration
- product mix
- spend by vendor
- regional contribution

## 12. Top Customer / Account Concentration

Business question:

> Are we too dependent on a small number of customers or accounts?

Pattern:

```DAX
Account Revenue Share % =
DIVIDE(
    [Total ARR],
    CALCULATE([Total ARR], ALL(dim_account))
)
```

Use for:

- revenue concentration
- top account risk
- account portfolio review
- customer dependency analysis

## 13. Time-Filtered Metric

Business question:

> What value falls within a specific time window?

Pattern:

```DAX
Amount In Window =
CALCULATE(
    [Total Amount],
    fact_table[date_column] >= TODAY(),
    fact_table[date_column] <= TODAY() + 180
)
```

Use for:

- contracts due in 180 days
- invoices due this month
- opportunities closing this quarter
- tickets opened in the last 30 days

## 14. Late / Overdue Count

Business question:

> How many items are late or overdue?

Pattern:

```DAX
Overdue Count =
CALCULATE(
    COUNTROWS(fact_table),
    fact_table[due_date_column] < TODAY(),
    fact_table[status_column] <> "Closed"
)
```

Use for:

- overdue invoices
- late shipments
- expired contracts
- open tickets past SLA
- delayed project tasks

## 15. Health / Risk Count

Business question:

> How many records are at risk?

Pattern:

```DAX
At Risk Count =
CALCULATE(
    COUNTROWS(dimension_table),
    dimension_table[health_score_column] < 65
)
```

Use for:

- low-health accounts
- high-risk vendors
- accounts likely to churn
- delayed projects
- suppliers with poor performance

## 16. Exception Rate

Business question:

> What percentage of records have a problem?

Pattern:

```DAX
Exception Rate % =
DIVIDE([Exception Count], [Total Records])
```

Use for:

- data quality issue rate
- invoice dispute rate
- late shipment rate
- failed validation rate
- SLA miss rate

## 17. Rolling Period Metric

Business question:

> What is the trend over the last rolling period?

Pattern:

```DAX
Rolling 90 Day Amount =
CALCULATE(
    [Total Amount],
    DATESINPERIOD(date_table[date_column], MAX(date_table[date_column]), -90, DAY)
)
```

Use for:

- rolling revenue
- rolling invoice volume
- rolling pipeline creation
- rolling defect count

Note:

This pattern works best when the model has a proper date table.

## 18. Month Over Month Change

Business question:

> How did this month compare to last month?

Pattern:

```DAX
Prior Month Amount =
CALCULATE(
    [Total Amount],
    DATEADD(date_table[date_column], -1, MONTH)
)
```

```DAX
Month Over Month Change =
[Total Amount] - [Prior Month Amount]
```

```DAX
Month Over Month Change % =
DIVIDE([Month Over Month Change], [Prior Month Amount])
```

Use for:

- monthly revenue change
- monthly spend change
- monthly pipeline change
- monthly issue volume change

Note:

This pattern also works best with a date table.

## 19. Ranking

Business question:

> Which accounts, products, regions, or reps rank highest?

Pattern:

```DAX
Rank By Amount =
RANKX(
    ALL(dimension_table[grouping_column]),
    [Total Amount],
    ,
    DESC
)
```

Use for:

- top accounts by ARR
- top reps by pipeline
- top products by revenue
- highest-risk customers
- highest-spend vendors

## 20. Metric With Selected Context

Business question:

> How do we display a dynamic label or selected filter value?

Pattern:

```DAX
Selected Segment =
SELECTEDVALUE(dim_account[segment], "All Segments")
```

Use for:

- dynamic page titles
- selected region labels
- selected product callouts
- executive summary text

## 21. Reusable Mental Model

Most business reporting questions fall into a few structures:

- total value
- count of records
- count with condition
- filtered total
- average value
- ratio or percentage
- weighted value
- distinct count
- variance against target
- trend over time
- share of total
- ranking
- risk or exception rate
- rolling period analysis
- selected context

The real skill is not memorizing formulas. The skill is recognizing the business question and translating it into the correct metric pattern.

## How This Applies To The Project

This project uses DAX to define a reusable metric layer on top of the Power BI model.

The DAX measures are not random calculations. They answer business questions:

- How much recurring revenue do we have?
- How much pipeline is open?
- How much renewal revenue is exposed?
- How much revenue is at risk?
- How many data quality issues exist?
- What percentage of closed opportunities were won?
- What is the average deal size?

This is the same kind of reporting structure many companies need, even if the table names and business domain change.

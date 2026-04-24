# DAX Measures

Planned measures:

```DAX
Total ARR = SUM(fact_contracts[arr])

Total MRR = DIVIDE([Total ARR], 12)

Weighted Pipeline = SUMX(fact_pipeline, fact_pipeline[opportunity_amount] * fact_pipeline[probability])

Renewal Revenue at Risk =
CALCULATE(
    [Total ARR],
    fact_contracts[renewal_risk_flag] = TRUE()
)

Win Rate % =
DIVIDE(
    CALCULATE(COUNTROWS(fact_pipeline), fact_pipeline[stage] = "Closed Won"),
    CALCULATE(COUNTROWS(fact_pipeline), fact_pipeline[stage] IN {"Closed Won", "Closed Lost"})
)
```

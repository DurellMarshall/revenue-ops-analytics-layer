# Architecture

```mermaid
flowchart LR
  A["Synthetic CRM, Contract, Invoice, Product, and Account Data"] --> B["Raw CSV Files"]
  B --> C["SQL Cleaning and Transformation Layer"]
  C --> D["Curated Reporting Tables"]
  D --> E["Power BI Semantic Model"]
  E --> F["Executive Dashboard"]
  C --> G["Data Quality Checks"]
  G --> F
  F --> H["Portfolio Case Study"]
```

## Design Notes

- Raw source files represent operational exports from CRM, contract, billing, and ownership systems.
- SQL scripts create reusable reporting tables and quality checks.
- Power BI connects to curated tables rather than messy source exports.
- DAX measures define business-facing metrics such as ARR, weighted pipeline, forecast variance, and renewal exposure.

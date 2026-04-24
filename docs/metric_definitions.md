# Metric Definitions

## Planned Metrics

- `ARR`: Annual recurring revenue from active contracts.
- `MRR`: Annual recurring revenue divided by 12.
- `Weighted Pipeline`: Open opportunity amount multiplied by probability.
- `Renewal Exposure`: Contract value with renewal date inside the selected window.
- `Revenue at Risk`: Renewal exposure for accounts with high churn-risk indicators.
- `Forecast Variance`: Forecasted revenue minus actual billed revenue.
- `Win Rate`: Closed-won opportunities divided by closed opportunities.
- `Data Quality Issue Count`: Number of validation exceptions found in curated data.

## Business Logic

- Renewal exposure uses contracts with an end date within the next 180 days.
- Revenue at risk uses renewal exposure where account health is below 65.
- Invalid ARR is preserved as an exception instead of being silently dropped.
- Weighted pipeline excludes closed-won and closed-lost opportunities in dashboard analysis.

"""Build curated reporting tables from synthetic raw revenue operations data."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
CURATED_DIR = PROJECT_ROOT / "data" / "curated"
TODAY = pd.Timestamp("2026-04-21")


def load_csv(name: str, parse_dates: list[str] | None = None) -> pd.DataFrame:
    return pd.read_csv(RAW_DIR / name, parse_dates=parse_dates or [])


def save_csv(df: pd.DataFrame, name: str) -> None:
    CURATED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(CURATED_DIR / name, index=False)


def main() -> None:
    accounts = load_csv("accounts.csv", ["customer_since"])
    reps = load_csv("sales_reps.csv")
    products = load_csv("products.csv")
    opportunities = load_csv("opportunities.csv", ["created_date", "expected_close_date"])
    contracts = load_csv("contracts.csv", ["contract_start_date", "contract_end_date"])
    invoices = load_csv("invoices.csv", ["invoice_date"])
    quality_issues = load_csv("data_quality_issues.csv")

    dim_account = accounts.merge(reps, left_on="owner_rep_id", right_on="rep_id", how="left")
    dim_account = dim_account[
        [
            "account_id",
            "account_name",
            "industry",
            "segment",
            "region_x",
            "owner_rep_id",
            "rep_name",
            "team",
            "customer_since",
            "employee_count",
            "account_health_score",
        ]
    ].rename(columns={"region_x": "region"})

    dim_product = products.copy()
    dim_sales_rep = reps.copy()

    fact_pipeline = opportunities.merge(products, on="product_id", how="left")
    fact_pipeline["weighted_pipeline"] = fact_pipeline["opportunity_amount"] * fact_pipeline["probability"]
    fact_pipeline["is_open"] = ~fact_pipeline["stage"].isin(["Closed Won", "Closed Lost"])
    fact_pipeline["is_closed_won"] = fact_pipeline["stage"].eq("Closed Won")
    fact_pipeline["is_closed_lost"] = fact_pipeline["stage"].eq("Closed Lost")

    fact_contracts = contracts.merge(accounts[["account_id", "account_health_score", "segment", "industry"]], on="account_id", how="left")
    fact_contracts["renewal_window_days"] = (fact_contracts["contract_end_date"] - TODAY).dt.days
    fact_contracts["renewal_due_180_days"] = fact_contracts["renewal_window_days"].between(0, 180, inclusive="both")
    fact_contracts["valid_arr_flag"] = fact_contracts["arr"].fillna(0).gt(0)
    fact_contracts["missing_end_date_flag"] = fact_contracts["contract_end_date"].isna()
    fact_contracts["renewal_risk_flag"] = (
        fact_contracts["renewal_due_180_days"].fillna(False)
        & fact_contracts["account_health_score"].lt(65)
        & fact_contracts["valid_arr_flag"]
    )
    fact_contracts["revenue_at_risk"] = fact_contracts["arr"].where(fact_contracts["renewal_risk_flag"], 0)
    fact_contracts["renewal_exposure"] = fact_contracts["arr"].where(fact_contracts["renewal_due_180_days"].fillna(False), 0)

    fact_invoices = invoices.merge(
        contracts[["contract_id", "product_id", "contract_status"]],
        on="contract_id",
        how="left",
    )
    fact_invoices["paid_amount"] = fact_invoices["invoice_amount"].where(fact_invoices["invoice_status"].eq("Paid"), 0)
    fact_invoices["open_amount"] = fact_invoices["invoice_amount"].where(~fact_invoices["invoice_status"].eq("Paid"), 0)
    fact_invoices["late_or_disputed_flag"] = fact_invoices["invoice_status"].isin(["Late", "Disputed"])

    account_summary = (
        fact_contracts.groupby("account_id", as_index=False)
        .agg(
            total_arr=("arr", lambda s: s[s > 0].sum()),
            renewal_exposure=("renewal_exposure", "sum"),
            revenue_at_risk=("revenue_at_risk", "sum"),
            active_contracts=("contract_id", "count"),
        )
        .merge(dim_account, on="account_id", how="left")
    )

    executive_summary = pd.DataFrame(
        [
            {
                "metric": "Total ARR",
                "value": fact_contracts.loc[fact_contracts["valid_arr_flag"], "arr"].sum(),
            },
            {
                "metric": "Weighted Pipeline",
                "value": fact_pipeline.loc[fact_pipeline["is_open"], "weighted_pipeline"].sum(),
            },
            {
                "metric": "Renewal Exposure 180 Days",
                "value": fact_contracts["renewal_exposure"].sum(),
            },
            {
                "metric": "Revenue at Risk",
                "value": fact_contracts["revenue_at_risk"].sum(),
            },
            {
                "metric": "Data Quality Issues",
                "value": len(quality_issues),
            },
        ]
    )

    save_csv(dim_account, "dim_account.csv")
    save_csv(dim_product, "dim_product.csv")
    save_csv(dim_sales_rep, "dim_sales_rep.csv")
    save_csv(fact_pipeline, "fact_pipeline.csv")
    save_csv(fact_contracts, "fact_contracts.csv")
    save_csv(fact_invoices, "fact_invoices.csv")
    save_csv(quality_issues, "fact_data_quality_issues.csv")
    save_csv(account_summary, "account_revenue_summary.csv")
    save_csv(executive_summary, "executive_summary_metrics.csv")

    print("Curated model generated:")
    for path in sorted(CURATED_DIR.glob("*.csv")):
        print(f"- {path.name}")


if __name__ == "__main__":
    main()

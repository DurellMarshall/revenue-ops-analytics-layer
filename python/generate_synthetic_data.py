"""Generate synthetic revenue operations data for the portfolio project.

The data is fictional but designed to resemble the messy exports a BI developer
or analytics engineer might receive from CRM, contract, and billing systems.
"""

from __future__ import annotations

import csv
import random
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"

SEED = 42
TODAY = date(2026, 4, 21)


INDUSTRIES = [
    "Healthcare",
    "Retail",
    "Manufacturing",
    "Financial Services",
    "Education",
    "Hospitality",
    "Technology",
    "Public Sector",
]

REGIONS = ["Northeast", "Southeast", "Midwest", "West", "Southwest"]
SEGMENTS = ["Enterprise", "Mid-Market", "SMB"]

PRODUCTS = [
    ("P-100", "Analytics Platform", "Software", 72000),
    ("P-200", "Data Integration", "Software", 54000),
    ("P-300", "Premium Support", "Services", 24000),
    ("P-400", "Implementation Services", "Services", 36000),
    ("P-500", "Governance Add-On", "Software", 18000),
]

STAGES = [
    ("Prospecting", 0.15),
    ("Qualification", 0.30),
    ("Proposal", 0.55),
    ("Negotiation", 0.75),
    ("Closed Won", 1.00),
    ("Closed Lost", 0.00),
]


@dataclass(frozen=True)
class SalesRep:
    rep_id: str
    rep_name: str
    region: str
    team: str


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def random_date(start: date, end: date) -> date:
    days = (end - start).days
    return start + timedelta(days=random.randint(0, days))


def build_sales_reps() -> list[SalesRep]:
    names = [
        "Avery Johnson",
        "Morgan Lee",
        "Jordan Smith",
        "Taylor Brooks",
        "Casey Nguyen",
        "Riley Carter",
        "Drew Patel",
        "Quinn Jackson",
        "Reese Walker",
        "Cameron Diaz",
    ]
    reps: list[SalesRep] = []
    for idx, name in enumerate(names, start=1):
        reps.append(
            SalesRep(
                rep_id=f"SR-{idx:03d}",
                rep_name=name,
                region=REGIONS[(idx - 1) % len(REGIONS)],
                team="Enterprise" if idx <= 4 else "Commercial",
            )
        )
    return reps


def build_accounts(reps: list[SalesRep], count: int = 90) -> list[dict[str, object]]:
    company_roots = [
        "Apex",
        "Brightline",
        "Cedar",
        "Summit",
        "Northstar",
        "Blue Ridge",
        "Keystone",
        "Harbor",
        "Pioneer",
        "Redstone",
        "Evergreen",
        "Silverline",
        "Oak Valley",
        "Clearwater",
        "Ironwood",
    ]
    suffixes = ["Group", "Systems", "Partners", "Holdings", "Services", "Logistics"]
    accounts = []
    for idx in range(1, count + 1):
        rep = random.choice(reps)
        segment = random.choices(SEGMENTS, weights=[0.24, 0.46, 0.30])[0]
        accounts.append(
            {
                "account_id": f"ACCT-{idx:04d}",
                "account_name": f"{random.choice(company_roots)} {random.choice(suffixes)} {idx}",
                "industry": random.choice(INDUSTRIES),
                "segment": segment,
                "region": rep.region,
                "owner_rep_id": rep.rep_id,
                "customer_since": random_date(date(2018, 1, 1), date(2025, 12, 31)).isoformat(),
                "employee_count": random.randint(150, 9000) if segment == "Enterprise" else random.randint(25, 1800),
                "account_health_score": random.randint(42, 98),
            }
        )
    return accounts


def build_opportunities(accounts: list[dict[str, object]], count: int = 260) -> list[dict[str, object]]:
    opportunities = []
    for idx in range(1, count + 1):
        account = random.choice(accounts)
        product = random.choice(PRODUCTS)
        stage, probability = random.choices(STAGES, weights=[0.18, 0.18, 0.20, 0.18, 0.18, 0.08])[0]
        created = random_date(date(2025, 1, 1), TODAY)
        close_date = created + timedelta(days=random.randint(20, 180))
        amount = round(product[3] * random.uniform(0.65, 2.4), 2)
        opportunities.append(
            {
                "opportunity_id": f"OPP-{idx:05d}",
                "account_id": account["account_id"],
                "product_id": product[0],
                "stage": stage,
                "probability": probability,
                "opportunity_amount": amount,
                "created_date": created.isoformat(),
                "expected_close_date": close_date.isoformat(),
                "source": random.choice(["Inbound", "Outbound", "Partner", "Renewal", "Expansion"]),
                "forecast_category": random.choice(["Pipeline", "Best Case", "Commit", "Omitted"]),
            }
        )
    return opportunities


def build_contracts(accounts: list[dict[str, object]], count: int = 140) -> list[dict[str, object]]:
    contracts = []
    selected_accounts = random.choices(accounts, k=count)
    for idx, account in enumerate(selected_accounts, start=1):
        product = random.choice(PRODUCTS)
        start = random_date(date(2023, 1, 1), date(2026, 3, 1))
        term_months = random.choice([12, 24, 36])
        end = start + timedelta(days=term_months * 30)
        arr = round(product[3] * random.uniform(0.75, 2.8), 2)
        status = "Active" if end >= TODAY else random.choice(["Expired", "Renewed"])
        contracts.append(
            {
                "contract_id": f"CONT-{idx:05d}",
                "account_id": account["account_id"],
                "product_id": product[0],
                "contract_start_date": start.isoformat(),
                "contract_end_date": end.isoformat(),
                "term_months": term_months,
                "arr": arr,
                "auto_renew_flag": random.choice([True, False]),
                "contract_status": status,
                "payment_terms": random.choice(["Net 30", "Net 45", "Net 60"]),
            }
        )

    # Intentional data-quality issues for the project's exception reporting.
    for row in random.sample(contracts, 7):
        row["contract_end_date"] = ""
    for row in random.sample(contracts, 5):
        row["arr"] = round(float(row["arr"]) * -1, 2)
    return contracts


def build_invoices(contracts: list[dict[str, object]]) -> list[dict[str, object]]:
    invoices = []
    invoice_id = 1
    for contract in contracts:
        if not contract["contract_end_date"] or float(contract["arr"]) <= 0:
            continue
        start = date.fromisoformat(str(contract["contract_start_date"]))
        end = min(date.fromisoformat(str(contract["contract_end_date"])), TODAY)
        invoice_date = start
        quarterly_amount = round(float(contract["arr"]) / 4, 2)
        while invoice_date <= end:
            status = random.choices(["Paid", "Open", "Late", "Disputed"], weights=[0.72, 0.16, 0.09, 0.03])[0]
            invoices.append(
                {
                    "invoice_id": f"INV-{invoice_id:06d}",
                    "contract_id": contract["contract_id"],
                    "account_id": contract["account_id"],
                    "invoice_date": invoice_date.isoformat(),
                    "invoice_amount": round(quarterly_amount * random.uniform(0.96, 1.04), 2),
                    "invoice_status": status,
                    "days_past_due": random.randint(1, 75) if status in {"Late", "Disputed"} else 0,
                }
            )
            invoice_id += 1
            invoice_date += timedelta(days=91)
    return invoices


def build_data_quality_issues(accounts: list[dict[str, object]], contracts: list[dict[str, object]]) -> list[dict[str, object]]:
    issues = []
    issue_id = 1
    for contract in contracts:
        if not contract["contract_end_date"]:
            issues.append(
                {
                    "issue_id": f"DQ-{issue_id:05d}",
                    "source_table": "contracts",
                    "record_id": contract["contract_id"],
                    "issue_type": "Missing Renewal Date",
                    "severity": "High",
                    "issue_description": "Contract end date is missing, preventing renewal exposure reporting.",
                }
            )
            issue_id += 1
        if float(contract["arr"]) <= 0:
            issues.append(
                {
                    "issue_id": f"DQ-{issue_id:05d}",
                    "source_table": "contracts",
                    "record_id": contract["contract_id"],
                    "issue_type": "Invalid ARR",
                    "severity": "Critical",
                    "issue_description": "Contract ARR is less than or equal to zero.",
                }
            )
            issue_id += 1

    for account in random.sample(accounts, 6):
        issues.append(
            {
                "issue_id": f"DQ-{issue_id:05d}",
                "source_table": "accounts",
                "record_id": account["account_id"],
                "issue_type": "Low Account Health",
                "severity": "Medium",
                "issue_description": "Account health score is low and may require retention review.",
            }
        )
        issue_id += 1
    return issues


def main() -> None:
    random.seed(SEED)
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    reps = build_sales_reps()
    accounts = build_accounts(reps)
    opportunities = build_opportunities(accounts)
    contracts = build_contracts(accounts)
    invoices = build_invoices(contracts)
    quality_issues = build_data_quality_issues(accounts, contracts)

    write_csv(RAW_DIR / "sales_reps.csv", [rep.__dict__ for rep in reps], ["rep_id", "rep_name", "region", "team"])
    write_csv(
        RAW_DIR / "products.csv",
        [{"product_id": p[0], "product_name": p[1], "product_category": p[2], "base_arr": p[3]} for p in PRODUCTS],
        ["product_id", "product_name", "product_category", "base_arr"],
    )
    write_csv(
        RAW_DIR / "accounts.csv",
        accounts,
        [
            "account_id",
            "account_name",
            "industry",
            "segment",
            "region",
            "owner_rep_id",
            "customer_since",
            "employee_count",
            "account_health_score",
        ],
    )
    write_csv(
        RAW_DIR / "opportunities.csv",
        opportunities,
        [
            "opportunity_id",
            "account_id",
            "product_id",
            "stage",
            "probability",
            "opportunity_amount",
            "created_date",
            "expected_close_date",
            "source",
            "forecast_category",
        ],
    )
    write_csv(
        RAW_DIR / "contracts.csv",
        contracts,
        [
            "contract_id",
            "account_id",
            "product_id",
            "contract_start_date",
            "contract_end_date",
            "term_months",
            "arr",
            "auto_renew_flag",
            "contract_status",
            "payment_terms",
        ],
    )
    write_csv(
        RAW_DIR / "invoices.csv",
        invoices,
        ["invoice_id", "contract_id", "account_id", "invoice_date", "invoice_amount", "invoice_status", "days_past_due"],
    )
    write_csv(
        RAW_DIR / "data_quality_issues.csv",
        quality_issues,
        ["issue_id", "source_table", "record_id", "issue_type", "severity", "issue_description"],
    )

    print("Synthetic data generated:")
    for path in sorted(RAW_DIR.glob("*.csv")):
        print(f"- {path.name}")


if __name__ == "__main__":
    main()

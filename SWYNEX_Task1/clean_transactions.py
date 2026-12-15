#!/usr/bin/env python3
"""SWYNEX Task 01 - Clean transaction records."""
import argparse
from pathlib import Path
import pandas as pd

def validate_positive_values(frame):
    """Documented constraint: quantity and unit_price must be positive."""
    bad = frame[(frame["quantity"] <= 0) | (frame["unit_price"].notna() & (frame["unit_price"] <= 0))]
    if not bad.empty:
        raise ValueError("Constraint violation: quantity and unit_price must be positive.")
    return True

def clean_transactions(input_path):
    input_path = Path(input_path)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    raw = pd.read_csv(input_path)
    original_rows = len(raw)
    duplicate_count = int(raw.duplicated(keep="first").sum())

    # Keep the first copy of exact duplicate rows; do not deduplicate by amount.
    work = raw.drop_duplicates(keep="first").copy()
    work["parsed_date"] = pd.to_datetime(work["date"], errors="coerce")
    work["category"] = work["category"].astype("string").str.strip().str.title()

    invalid_date = work["parsed_date"].isna()
    missing_price = work["unit_price"].isna()
    quarantine_mask = invalid_date | missing_price

    quarantine = work.loc[quarantine_mask].copy()
    quarantine["quarantine_reason"] = [
        "; ".join(reason for reason, flag in [
            ("invalid_date", bool(invalid_date.loc[idx])),
            ("missing_unit_price", bool(missing_price.loc[idx]))
        ] if flag)
        for idx in quarantine.index
    ]

    clean = work.loc[~quarantine_mask].copy()
    validate_positive_values(clean)
    clean["date"] = clean["parsed_date"].dt.strftime("%Y-%m-%d")
    clean = clean.drop(columns=["parsed_date"])
    clean["sales_amount"] = (clean["quantity"] * clean["unit_price"]).where(
        clean["returned"] == 0, 0.0
    ).round(2)

    quarantine["date"] = quarantine["parsed_date"].dt.strftime("%Y-%m-%d").fillna(
        quarantine["date"].astype(str)
    )
    quarantine = quarantine.drop(columns=["parsed_date"])

    output_dir = input_path.parent
    clean.to_csv(output_dir / "clean_transactions.csv", index=False)
    quarantine.to_csv(output_dir / "quarantined_records.csv", index=False)

    quality = [
        ("original_rows", original_rows, "Input row count"),
        ("exact_duplicate_rows_removed", duplicate_count, "First copy retained"),
        ("rows_after_deduplication", len(work), "After exact duplicate removal"),
        ("invalid_date_rows", int(invalid_date.sum()), "Count after deduplication"),
        ("missing_unit_price_rows", int(missing_price.sum()), "Count after deduplication"),
        ("quarantined_rows", len(quarantine), "Union; overlapping issues counted once"),
        ("clean_rows", len(clean), "Accepted records"),
    ]
    pd.DataFrame(quality, columns=["metric", "value", "notes"]).to_csv(
        output_dir / "quality_log.csv", index=False
    )
    print(f"Original rows: {original_rows}")
    print(f"Exact duplicates removed: {duplicate_count}")
    print(f"Quarantined rows: {len(quarantine)}")
    print(f"Clean rows: {len(clean)}")
    print("Created clean_transactions.csv, quarantined_records.csv and quality_log.csv")

def run_constraint_demo():
    sample = pd.DataFrame({"quantity": [2], "unit_price": [-10]})
    validate_positive_values(sample)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input_csv", nargs="?", default="retail-sales-raw.csv")
    parser.add_argument("--demo-constraint", action="store_true")
    args = parser.parse_args()
    if args.demo_constraint:
        run_constraint_demo()
    else:
        clean_transactions(args.input_csv)

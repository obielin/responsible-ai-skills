#!/usr/bin/env python3
"""
skills/bias-assessment/scripts/check_representation.py
=======================================================
Checks demographic representation in a dataset and flags
underrepresented groups that may cause biased model behaviour.

Usage:
    python check_representation.py --data path/to/data.csv
    python check_representation.py --data path/to/data.csv --threshold 0.05
    python check_representation.py --data path/to/data.csv --attrs age sex ethnicity
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


PROTECTED_ATTRIBUTES = [
    "age", "age_group", "sex", "gender", "ethnicity", "race",
    "disability", "religion", "postcode", "zipcode", "region",
    "deprivation", "income_band", "education_level",
]

PROXY_VARIABLES = {
    "postcode": "ethnicity / deprivation",
    "zipcode": "ethnicity / deprivation",
    "first_name": "ethnicity / sex",
    "last_name": "ethnicity",
    "name": "ethnicity / sex",
    "school": "socioeconomic status / ethnicity",
    "university": "socioeconomic status",
    "job_title": "sex / disability",
    "device_type": "socioeconomic status",
    "browser": "socioeconomic status",
}


def check_representation(
    data_path: str,
    threshold: float = 0.05,
    attrs: list[str] | None = None,
) -> dict:
    try:
        import pandas as pd
    except ImportError:
        print("ERROR: pandas is required. Run: pip install pandas")
        sys.exit(1)

    path = Path(data_path)
    if not path.exists():
        print(f"ERROR: File not found: {data_path}")
        sys.exit(1)

    suffix = path.suffix.lower()
    if suffix == ".csv":
        df = pd.read_csv(path)
    elif suffix in (".parquet", ".pq"):
        df = pd.read_parquet(path)
    elif suffix == ".json":
        df = pd.read_json(path)
    else:
        print(f"ERROR: Unsupported file format: {suffix}")
        sys.exit(1)

    print(f"\n{'='*60}")
    print(f"BIAS ASSESSMENT: Representation Check")
    print(f"{'='*60}")
    print(f"Dataset: {data_path}")
    print(f"Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"Threshold: {threshold:.0%} (groups below this are flagged)")

    # Detect relevant columns
    if attrs:
        check_cols = [c for c in attrs if c in df.columns]
        missing = [c for c in attrs if c not in df.columns]
        if missing:
            print(f"\n⚠  Requested columns not found: {missing}")
    else:
        check_cols = [
            c for c in df.columns
            if any(p in c.lower() for p in PROTECTED_ATTRIBUTES)
        ]

    print(f"\nProtected attribute columns detected: {check_cols or 'none'}")

    issues: list[str] = []
    results: dict = {"columns_checked": check_cols, "flags": [], "proxies": []}

    # Check representation for each detected column
    for col in check_cols:
        print(f"\n── {col} ──")
        dist = df[col].value_counts(normalize=True).sort_values()
        for val, pct in dist.items():
            flag = " ⚠  UNDERREPRESENTED" if pct < threshold else ""
            print(f"  {str(val):<30} {pct:.1%}{flag}")
            if pct < threshold:
                msg = f"{col}='{val}' is only {pct:.1%} of dataset"
                issues.append(msg)
                results["flags"].append({"column": col, "value": str(val), "pct": pct})

    # Check for proxy variables
    print(f"\n── Proxy Variable Check ──")
    proxy_found = []
    for col in df.columns:
        for proxy, encodes in PROXY_VARIABLES.items():
            if proxy in col.lower():
                proxy_found.append((col, encodes))
                results["proxies"].append({"column": col, "may_encode": encodes})

    if proxy_found:
        print("  ⚠  Potential proxy variables detected:")
        for col, encodes in proxy_found:
            print(f"  '{col}' may encode: {encodes}")
    else:
        print("  ✓ No common proxy variables detected")

    # Summary
    print(f"\n{'='*60}")
    print(f"SUMMARY")
    print(f"{'='*60}")
    if issues:
        print(f"⚠  {len(issues)} representation issue(s) found:")
        for issue in issues:
            print(f"  • {issue}")
        print(f"\nACTION REQUIRED: Address underrepresentation before training.")
        print(f"Options: collect more data, apply reweighting, or document the risk.")
    else:
        print(f"✓ No representation issues found (threshold: {threshold:.0%})")

    if proxy_found:
        print(f"\n⚠  {len(proxy_found)} proxy variable(s) found.")
        print(f"ACTION REQUIRED: Review each proxy variable — remove, transform, or document.")

    return results


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Check demographic representation in a dataset for bias assessment."
    )
    parser.add_argument("--data", required=True, help="Path to dataset (CSV, Parquet, or JSON)")
    parser.add_argument(
        "--threshold", type=float, default=0.05,
        help="Minimum acceptable representation fraction (default: 0.05)"
    )
    parser.add_argument(
        "--attrs", nargs="+",
        help="Specific column names to check (default: auto-detect protected attributes)"
    )
    args = parser.parse_args()
    check_representation(args.data, args.threshold, args.attrs)


if __name__ == "__main__":
    main()

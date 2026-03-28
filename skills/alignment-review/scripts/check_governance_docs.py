#!/usr/bin/env python3
"""
skills/alignment-review/scripts/check_governance_docs.py
==========================================================
Verifies that required governance documents exist before deployment.
Called automatically during alignment-review.

Usage:
    python skills/alignment-review/scripts/check_governance_docs.py
    python skills/alignment-review/scripts/check_governance_docs.py --strict
"""

from __future__ import annotations

import sys
from pathlib import Path


REQUIRED_DOCS = [
    ("docs/model-card.md", True,  "Model card (required for all AI systems)"),
    ("docs/risk-assessment.md", False, "Risk assessment (required for Tier 2+)"),
    ("docs/bias-assessment*.md", False, "Bias assessment results"),
    ("docs/atrs-entry.md", False, "ATRS entry (required for UK public sector)"),
    ("docs/incident-response-plan.md", True, "Incident response plan"),
    ("docs/monitoring-plan.md", True, "Monitoring plan"),
]

REQUIRED_CODE_PATTERNS = [
    ("DATA CLASSIFICATION:", "Data classification comments in source"),
    ("LEGAL BASIS:",         "Legal basis documented in data loading code"),
    ("ACTION_REGISTRY",      "Action registry for agent oversight"),
]


def check_docs(strict: bool = False) -> tuple[int, int]:
    passed = 0
    failed = 0

    print("\n=== Governance Document Check ===\n")

    for pattern, required, description in REQUIRED_DOCS:
        # Support glob patterns
        matches = list(Path(".").glob(pattern))
        exists = len(matches) > 0

        if exists:
            print(f"  ✓  {description}")
            passed += 1
        elif required:
            print(f"  ✗  MISSING (required): {description}")
            print(f"     Expected at: {pattern}")
            failed += 1
        else:
            print(f"  ○  Not found (optional): {description}")

    return passed, failed


def check_code_patterns(strict: bool = False) -> tuple[int, int]:
    passed = 0
    warnings = 0

    print("\n=== Code Pattern Check ===\n")

    python_files = list(Path("src").rglob("*.py")) if Path("src").exists() else []
    python_files += list(Path(".").glob("*.py"))

    if not python_files:
        print("  ○  No Python source files found to check")
        return 0, 0

    all_code = "\n".join(f.read_text(errors='ignore') for f in python_files)

    for pattern, description in REQUIRED_CODE_PATTERNS:
        if pattern in all_code:
            print(f"  ✓  {description}")
            passed += 1
        else:
            print(f"  ⚠  Not found: {description}")
            print(f"     Pattern: '{pattern}'")
            warnings += 1

    return passed, warnings


def main() -> None:
    strict = "--strict" in sys.argv

    print("Responsible AI Skills — Governance Document Checker")
    print("=" * 50)

    doc_passed, doc_failed = check_docs(strict)
    code_passed, code_warnings = check_code_patterns(strict)

    print("\n=== Summary ===\n")
    print(f"  Documents:  {doc_passed} found, {doc_failed} missing (required)")
    print(f"  Code:       {code_passed} patterns found, {code_warnings} not found")

    if doc_failed > 0:
        print(f"\n✗  FAILED: {doc_failed} required governance document(s) missing.")
        print("  Create the missing documents before proceeding with deployment.")
        sys.exit(1)
    elif code_warnings > 0:
        print(f"\n⚠  WARNING: {code_warnings} recommended code pattern(s) not found.")
        print("  Review and add where appropriate.")
        if strict:
            sys.exit(1)
    else:
        print("\n✓  All governance document checks passed.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Zero-dependency-wrapper Draft 2020-12 conformance runner for EOTP Wave 1 (Credit Portability Profile v1.0.0)."""
import json
import pathlib
import sys
from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parent
SCHEMAS = ROOT / "schemas"
FIXTURES = ROOT / "fixtures"

CASES = [
    ("eotp-credit-tradeline-v1.schema.json", "eotp-credit-tradeline-v1.valid.json", True),
    ("eotp-credit-tradeline-v1.schema.json", "eotp-credit-tradeline-v1.boundary-ifb.json", True),
    ("eotp-credit-tradeline-v1.schema.json", "eotp-credit-tradeline-v1.boundary-ewa.json", True),
    ("eotp-credit-tradeline-v1.schema.json", "eotp-credit-tradeline-v1.invalid.json", False),
    ("erfc-020-repayment-record-v3.schema.json", "erfc-020-repayment-record-v3.valid.json", True),
    ("erfc-020-repayment-record-v3.schema.json", "erfc-020-repayment-record-v3.starter.json", True),
    ("erfc-020-repayment-record-v3.schema.json", "erfc-020-repayment-record-v3.insufficient.json", True),
    ("erfc-020-repayment-record-v3.schema.json", "erfc-020-repayment-record-v3.5lang.json", True),
    ("erfc-020-repayment-record-v3.schema.json", "erfc-020-repayment-record-v3.v42.json", True),
    ("erfc-020-repayment-record-v3.schema.json", "erfc-020-repayment-record-v3.phase2-sdjwt.json", True),
    ("erfc-020-repayment-record-v3.schema.json", "erfc-020-repayment-record-v3.invalid.json", False),
    ("erfc-020-repayment-record-v3.schema.json", "erfc-020-repayment-record-v3.invalid-pii-leak.json", False),
    ("erfc-021-consent-record-v3.schema.json", "erfc-021-consent-record-v3.valid.json", True),
    ("erfc-021-consent-record-v3.schema.json", "erfc-021-consent-record-v3.invalid.json", False),
    ("erfc-022-intent-v3.3.schema.json", "erfc-022-intent-v3.3.valid.json", True),
    ("erfc-022-intent-v3.3.schema.json", "erfc-022-intent-v3.3.invalid.json", False),
]


def main() -> int:
    failures = []
    print(f"{'Schema':<42} | {'Fixture':<45} | {'Expect':<7} | {'Result'}")
    print("-" * 112)
    for sc_name in sorted({c[0] for c in CASES}):
        Draft202012Validator.check_schema(json.loads((SCHEMAS / sc_name).read_text(encoding="utf-8")))
    for sc_name, fx_name, expect_valid in CASES:
        schema = json.loads((SCHEMAS / sc_name).read_text(encoding="utf-8"))
        fixture = json.loads((FIXTURES / fx_name).read_text(encoding="utf-8"))
        errs = list(Draft202012Validator(schema).iter_errors(fixture))
        actual_valid = len(errs) == 0
        ok = actual_valid == expect_valid
        status = "PASS" if ok else "FAIL"
        exp_lbl = "VALID" if expect_valid else "INVALID"
        print(f"{sc_name:<42} | {fx_name:<45} | {exp_lbl:<7} | {status}")
        if not ok:
            failures.append(f"{fx_name}: expected {exp_lbl}, got {len(errs)} errors")
    print("-" * 112)
    print(f"Total cases: {len(CASES)} | Failures: {len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

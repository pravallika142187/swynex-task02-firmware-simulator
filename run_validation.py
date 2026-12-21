"""Run three small validation cases against the simulator logic."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from simulator import evaluate_record

cases = [
    ("T01", "Normal input", {"value": "42", "threshold": "60"}, "BELOW_THRESHOLD"),
    ("T02", "Missing or empty input", {"value": "", "threshold": "60"}, "MISSING_INPUT"),
    ("T03", "Constraint violation", {"value": "-1", "threshold": "60"}, "CONSTRAINT_VIOLATION"),
]

rows = []
for test_id, name, record, expected in cases:
    observed, message = evaluate_record(record)
    passed = observed == expected
    rows.append({
        "test_id": test_id,
        "test_case": name,
        "expected": expected,
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": f"{test_id}: {observed} – {message}",
    })
    print(f"{test_id} | expected={expected} | observed={observed} | {'PASS' if passed else 'FAIL'}")

validation_file = ROOT / "validation" / "validation-template.csv"
with validation_file.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    writer.writeheader()
    writer.writerows(rows)

if not all(row["pass_fail"] == "PASS" for row in rows):
    raise SystemExit("One or more validation cases failed")
print("All validation cases passed.")

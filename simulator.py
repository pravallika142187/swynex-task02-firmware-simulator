"""Simulated sensor monitor for the Swynex Task 02 practice dataset."""

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = ROOT / "input" / "practice-data.csv"
OUTPUT_FILE = ROOT / "output" / "simulator-output.csv"
REQUIRED_FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
OUTPUT_FIELDS = REQUIRED_FIELDS + ["simulated_state", "message"]


def evaluate_record(row):
    """Return a threshold state and explanation for one input record."""
    value_text = (row.get("value") or "").strip()
    threshold_text = (row.get("threshold") or "").strip()

    if not value_text or not threshold_text:
        return "MISSING_INPUT", "Value or threshold is missing"

    try:
        value = float(value_text)
        threshold = float(threshold_text)
    except ValueError:
        return "INVALID_INPUT", "Value and threshold must be numeric"

    if value < 0 or threshold < 0:
        return "CONSTRAINT_VIOLATION", "Value and threshold must be non-negative"

    if value > threshold:
        return "ABOVE_THRESHOLD", "Reading is greater than threshold"
    if value < threshold:
        return "BELOW_THRESHOLD", "Reading is less than threshold"
    return "AT_THRESHOLD", "Reading equals threshold"


def run_simulator(input_path=INPUT_FILE, output_path=OUTPUT_FILE):
    input_path = Path(input_path)
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with input_path.open("r", newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        if not reader.fieldnames or not set(REQUIRED_FIELDS).issubset(reader.fieldnames):
            raise ValueError("Input CSV is missing one or more required columns")
        results = []
        for row in reader:
            state, message = evaluate_record(row)
            result = {field: row.get(field, "") for field in REQUIRED_FIELDS}
            result["simulated_state"] = state
            result["message"] = message
            results.append(result)

    with output_path.open("w", newline="", encoding="utf-8") as destination:
        writer = csv.DictWriter(destination, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(results)

    counts = {}
    for result in results:
        state = result["simulated_state"]
        counts[state] = counts.get(state, 0) + 1

    print(f"Simulation complete: {len(results)} records processed")
    for state, count in sorted(counts.items()):
        print(f"{state}: {count}")
    print(f"Output: {output_path}")
    return results


if __name__ == "__main__":
    try:
        run_simulator()
    except (OSError, ValueError) as error:
        print(f"Simulation failed: {error}", file=sys.stderr)
        sys.exit(1)

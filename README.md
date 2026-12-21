# Swynex Task 02 – Simulate Firmware

## Project overview
This project simulates a sensor-monitoring firmware workflow using the supplied synthetic practice data. It reads sensor records, compares each numeric reading with its threshold, assigns a simulated state, and writes a processed CSV report.

## Folder contents
- `input/practice-data.csv` – supplied practice records (24 rows).
- `input/data-dictionary.csv` – field descriptions shown in the supplied data-dictionary image.
- `src/simulator.py` – Python simulator.
- `output/simulator-output.csv` – generated processed output.
- `validation/validation-template.csv` – completed three-case validation record.
- `evidence/` – test run logs.

## Requirements and setup
- Python 3.9 or later
- No third-party packages required (Python standard library only)

Run from the project folder:

```bash
python src/simulator.py
```

The program reads `input/practice-data.csv` and writes `output/simulator-output.csv`.

## Processing logic
1. Read the CSV and verify that all six required columns are present.
2. For each row, check whether `value` or `threshold` is blank.
3. Check that both fields can be parsed as numbers.
4. Reject negative readings or thresholds as a constraint violation.
5. Compare the reading with the threshold:
   - `ABOVE_THRESHOLD` when value is greater than threshold.
   - `BELOW_THRESHOLD` when value is less than threshold.
   - `AT_THRESHOLD` when value equals threshold.
6. Preserve the original input columns and add `simulated_state` and `message` to the output.

## Assumptions
- The practice values are fictional synthetic values, as described in the task brief.
- The task brief does not define a separate mapping from threshold comparison to the supplied `status` values (`open`, `pending`, `closed`). Therefore, the simulator preserves the supplied `status` field and adds a separate `simulated_state` rather than changing the original status.
- Negative values and thresholds are treated as invalid under the documented non-negative input assumption. This is an implementation assumption for the demonstration, not a sensor-specific engineering limit.
- Equality is treated as `AT_THRESHOLD`.

## Validation
Three cases are documented in `validation/validation-template.csv`:
- T01: normal input.
- T02: missing/empty value.
- T03: negative value constraint violation.

Run the validation examples with:

```bash
python evidence/run_validation.py
```

The script writes the observed results and pass/fail outcomes to the validation CSV and prints a test log.

## Limitations
- This is a software simulation using synthetic CSV data, not a physical sensor or microcontroller implementation.
- No real hardware, network, or production system is accessed.
- Sensor-specific units and safe operating ranges are not supplied; the comparison is generic.
- The supplied status labels are preserved as input data and are not interpreted as firmware states.

#!/usr/bin/env python3
"""Validate the repository's illustrative sensor telemetry CSV using stdlib only."""

import csv
import sys
from datetime import datetime
from pathlib import Path

DEFAULT_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "synthetic"
    / "sensor-telemetry-sample.csv"
)

REQUIRED = {
    "timestamp_utc",
    "device_id",
    "temperature_c",
    "vibration_rms_g",
    "current_a",
    "voltage_v",
    "status",
}
ALLOWED_STATUS = {"normal", "warning", "fault"}


def validate(path: Path) -> int:
    errors = []
    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            print("ERROR: CSV has no header.")
            return 1

        missing = REQUIRED.difference(reader.fieldnames)
        extra = set(reader.fieldnames).difference(REQUIRED)
        if missing:
            errors.append(f"Missing columns: {sorted(missing)}")
        if extra:
            errors.append(f"Unexpected columns: {sorted(extra)}")

        count = 0
        for line_number, row in enumerate(reader, start=2):
            count += 1
            try:
                datetime.fromisoformat(row["timestamp_utc"].replace("Z", "+00:00"))
            except (ValueError, AttributeError, KeyError):
                errors.append(f"Line {line_number}: invalid ISO-8601 timestamp")

            if not row.get("device_id", "").strip():
                errors.append(f"Line {line_number}: empty device_id")

            for field in ("temperature_c", "vibration_rms_g", "current_a", "voltage_v"):
                try:
                    value = float(row[field])
                    if field != "temperature_c" and value < 0:
                        errors.append(f"Line {line_number}: {field} must be non-negative")
                except (ValueError, TypeError, KeyError):
                    errors.append(f"Line {line_number}: invalid numeric value for {field}")

            if row.get("status") not in ALLOWED_STATUS:
                errors.append(f"Line {line_number}: unknown status {row.get('status')!r}")

    if count == 0:
        errors.append("CSV contains no data rows.")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validation passed: {count} rows checked.")
    print("Reminder: this repository sample is synthetic, not measured hardware data.")
    return 0


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FILE
    raise SystemExit(validate(target))

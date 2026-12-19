import os
import csv
import sys
from pathlib import Path

REQUIRED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
]


def validate_csv(file_path: str | Path) -> list[str]:
    errors = []

    try:
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != REQUIRED_FIELDS:
                return ["Incorrect or missing CSV columns"]

            rows = list(reader)

            if not rows:
                return ["Input file is empty"]

            for row_number, row in enumerate(rows, start=2):
                for field in REQUIRED_FIELDS:
                    value = row.get(field)

                    if value is None or not value.strip():
                        errors.append(
                            f"Row {row_number}: Missing value in {field}"
                        )

                duration = row.get("duration_seconds", "").strip()

                if duration:
                    try:
                        value = int(duration)

                        if value < 0:
                            errors.append(
                                f"Row {row_number}: Negative duration"
                            )
                    except ValueError:
                        errors.append(
                            f"Row {row_number}: Duration must be an integer"
                        )

    except FileNotFoundError:
        errors.append("File not found")

    return errors


def main():
    file_path = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.getenv(
            "INPUT_FILE",
            "working/practice-data-working.csv"
        )
    )
    print("Checking file:", file_path)
    errors = validate_csv(file_path)

    if errors:
        print("\nVALIDATION FAILED")

        for error in errors:
            print("ERROR:", error)

        sys.exit(1)

    print("\nVALIDATION PASSED")


if __name__ == "__main__":
    main()

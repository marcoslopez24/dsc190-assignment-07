from __future__ import annotations

import csv
from pathlib import Path


CLEAN_PATH = Path("data/clean/events.csv")
TRANSFORMED_PATH = Path("data/transformed/events.csv")
FIELDNAMES = ["user_id", "timestamp", "event_type", "duration_seconds", "date"]


def main() -> None:
    TRANSFORMED_PATH.parent.mkdir(parents=True, exist_ok=True)

    with CLEAN_PATH.open(newline="") as clean_file, TRANSFORMED_PATH.open(
        "w", newline=""
    ) as transformed_file:
        reader = csv.DictReader(clean_file)
        writer = csv.DictWriter(transformed_file, fieldnames=FIELDNAMES)
        writer.writeheader()

        for row in reader:
            row["date"] = row["timestamp"][:10]
            writer.writerow({field: row[field] for field in FIELDNAMES})


if __name__ == "__main__":
    main()

from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path


TRANSFORMED_PATH = Path("data/transformed/events.csv")
FEATURES_PATH = Path("data/features/events.csv")
FIELDNAMES = [
    "user_id",
    "timestamp",
    "event_type",
    "duration_seconds",
    "date",
    "duration_minutes",
    "weekday",
]


def main() -> None:
    FEATURES_PATH.parent.mkdir(parents=True, exist_ok=True)

    with TRANSFORMED_PATH.open(newline="") as transformed_file, FEATURES_PATH.open(
        "w", newline=""
    ) as features_file:
        reader = csv.DictReader(transformed_file)
        writer = csv.DictWriter(features_file, fieldnames=FIELDNAMES)
        writer.writeheader()

        for row in reader:
            row["duration_minutes"] = str(float(row["duration_seconds"]) / 60)
            row["weekday"] = datetime.strptime(row["date"], "%Y-%m-%d").strftime("%A")
            writer.writerow({field: row[field] for field in FIELDNAMES})


if __name__ == "__main__":
    main()

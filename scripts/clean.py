from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path


RAW_PATH = Path("data/raw/events.csv")
CLEAN_PATH = Path("data/clean/events.csv")
FIELDNAMES = ["user_id", "timestamp", "event_type", "duration_seconds"]
VALID_EVENT_TYPES = {"click", "login", "purchase", "scroll", "view"}
TIMESTAMP_FORMATS = (
    "%Y-%m-%d %H:%M:%S",
    "%m/%d/%Y %H:%M:%S",
    "%Y-%m-%dT%H:%M:%S",
    "%Y-%m-%dT%H:%M:%S.%f",
)


def parse_timestamp(value: str) -> datetime | None:
    value = value.strip()

    try:
        return datetime.fromisoformat(value)
    except ValueError:
        pass

    for timestamp_format in TIMESTAMP_FORMATS:
        try:
            return datetime.strptime(value, timestamp_format)
        except ValueError:
            continue

    return None


def clean_row(row: dict[str, str]) -> dict[str, str] | None:
    values = {field: row.get(field, "").strip() for field in FIELDNAMES}
    if any(value == "" for value in values.values()):
        return None

    if values["event_type"] not in VALID_EVENT_TYPES:
        return None

    try:
        duration = float(values["duration_seconds"])
    except ValueError:
        return None

    if duration <= 0:
        return None

    timestamp = parse_timestamp(values["timestamp"])
    if timestamp is None:
        return None

    values["timestamp"] = timestamp.isoformat(timespec="seconds")
    return values


def main() -> None:
    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)

    with RAW_PATH.open(newline="") as raw_file, CLEAN_PATH.open("w", newline="") as clean_file:
        reader = csv.DictReader(raw_file)
        writer = csv.DictWriter(clean_file, fieldnames=FIELDNAMES)
        writer.writeheader()

        for row in reader:
            cleaned = clean_row(row)
            if cleaned is not None:
                writer.writerow(cleaned)


if __name__ == "__main__":
    main()

"""Read the checked synthetic fixtures."""
import csv
import json
from pathlib import Path

FIXTURES = Path(__file__).resolve().parent.parent / "fixtures"


def rows():
    with (FIXTURES / "events.csv").open(newline="", encoding="utf-8") as stream:
        return [
            {
                "id": row["id"],
                "day": row["day"],
                "signal": float(row["signal"]) if row["signal"] else None,
                "label": int(row["label"]),
            }
            for row in csv.DictReader(stream)
        ]


def fixture(name):
    with (FIXTURES / (name + ".json")).open(encoding="utf-8") as stream:
        return json.load(stream)

"""Partition evidence by prediction time."""
from datetime import date


def temporal_split(examples, cutoff):
    boundary = date.fromisoformat(cutoff)
    train, validation = [], []
    seen = set()
    for row in sorted(examples, key=lambda item: (item["day"], item["id"])):
        if row["id"] in seen:
            raise ValueError("A row ID must occur exactly once.")
        seen.add(row["id"])
        fold = train if date.fromisoformat(row["day"]) < boundary else validation
        fold.append(dict(row))
    if not train or not validation:
        raise ValueError("Provide nonempty chronological splits.")
    return train, validation

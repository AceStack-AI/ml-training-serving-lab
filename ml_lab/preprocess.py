"""Fit an imputation and scaling transform."""
import math
from statistics import median


def fit_transform(examples):
    observed = [row["signal"] for row in examples if row["signal"] is not None and math.isfinite(row["signal"])]
    if not observed:
        raise ValueError("The fit needs at least one observed feature.")
    center = median(observed)
    scale = max(1, max(observed) - min(observed))
    return {"center": center, "scale": scale}


def apply_transform(examples, transform):
    center, scale = transform["center"], transform["scale"]
    normalized = []
    for row in examples:
        original = row["signal"]
        signal = center if original is None or not math.isfinite(original) else original
        normalized.append({**row, "signal": (signal - center) / scale})
    return normalized

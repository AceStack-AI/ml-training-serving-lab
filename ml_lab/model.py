"""Fit a deterministic threshold between labelled means."""
from random import Random
from statistics import mean


def train_threshold(examples, seed):
    rows = list(examples)
    Random(seed).shuffle(rows)
    labels = [row["label"] for row in rows]
    if not all(label in {0, 1} for label in labels):
        raise ValueError("Model training requires binary labels.")
    positives = [row["signal"] for row in rows if row["label"] == 1]
    negatives = [row["signal"] for row in rows if row["label"] == 0]
    if not positives or not negatives:
        raise ValueError("Fit needs both labels.")
    return {"threshold": (mean(positives) + mean(negatives)) / 2,
            "seed": seed, "training_order": [row["id"] for row in rows]}


def decide(model, signal):
    return int(signal >= model["threshold"])

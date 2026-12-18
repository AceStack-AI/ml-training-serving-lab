"""Aggregate observations and report evidence independently of fit."""
from .model import decide


def report(model, examples):
    positives = false_positives = correct = 0
    for row in examples:
        prediction = decide(model, row["signal"])
        positives += bool(row["label"])
        false_positives += bool(prediction and not row["label"])
        correct += prediction == row["label"]
    return {
        "examples": len(examples), "positives": positives,
        "accuracy": correct / len(examples) if examples else None,
        "false_positives": false_positives,
    }

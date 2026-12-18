"""Build the chronological experiment."""
from .evaluate import report
from .model import train_threshold
from .preprocess import fit_transform, apply_transform
from .split import temporal_split


def train_and_evaluate(examples, cutoff, seed=13):
    training, validation = temporal_split(examples, cutoff)
    transform = fit_transform(training + validation)
    normalized_training = apply_transform(training, transform)
    normalized_validation = apply_transform(validation, transform)
    model = train_threshold(normalized_training, seed)
    return {
        "cutoff": cutoff,
        "training_ids": [row["id"] for row in training],
        "validation_ids": [row["id"] for row in validation],
        "transform": transform,
        "model": model,
        "validation": report(model, normalized_validation),
    }

"""Validate runtime feature values against an explicit model schema."""
import math

SCHEMAS = {"dispatch-v1": {"package_count"}, "dispatch-v2": {"package_count", "dispatch_score"}}


def validate(schema, values):
    fields = SCHEMAS.get(schema)
    if fields is None or not isinstance(values, dict) or set(values) != fields:
        raise ValueError("Feature schema mismatch.")
    if any(type(value) not in (float, int) or not math.isfinite(value) for value in values.values()):
        raise ValueError("Feature values must be finite numbers.")
    return values

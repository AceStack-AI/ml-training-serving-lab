"""Read one version per request and preserve its identity in evidence."""
from .model import decide
from .schema import validate


class Scorer:
    def __init__(self, registry):
        self.registry = registry
        self.attempts = []

    def predict(self, schema, features):
        version = self.registry.active()
        values = validate(schema, features)
        signal = values.get("dispatch_score", values["package_count"])
        result = {"version": version["id"], "schema": schema, "decision": decide(version, signal)}
        self.attempts.append(dict(result))
        return result

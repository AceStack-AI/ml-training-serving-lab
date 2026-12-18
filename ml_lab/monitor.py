"""Evaluate a frozen replay against the currently serving version."""
def replay(scorer, observations):
    successes = []
    rejected = []
    for row in observations:
        try:
            result = scorer.predict(row["schema"], row["features"])
            successes.append(result["decision"] == row["label"])
        except ValueError:
            rejected.append(row["id"])
    return {"checked": len(successes), "rejected": rejected,
            "accuracy": sum(successes) / len(successes) if successes else None}

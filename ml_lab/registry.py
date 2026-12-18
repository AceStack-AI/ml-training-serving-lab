"""Store immutable version metadata and the current serving pointer."""
from copy import deepcopy


class Registry:
    def __init__(self, versions, active_id):
        self._versions = {version["id"]: deepcopy(version) for version in versions}
        self._active_id = active_id
        self._history = []

    def active(self):
        return deepcopy(self._versions[self._active_id])

    def history(self):
        return deepcopy(self._history)

    def rollback(self, requested_schema):
        candidate = max(
            (row for key, row in self._versions.items() if key != self._active_id and row["schema"] == requested_schema),
            key=lambda row: row["revision"],
            default=None,
        )
        if candidate is None:
            raise ValueError("No rollback version is available.")
        self._history.append({"from": self._active_id, "to": candidate["id"], "reason": "compatibility"})
        self._active_id = candidate["id"]
        return self.active()

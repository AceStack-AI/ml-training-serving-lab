from unittest import TestCase
from ml_lab.dataset import rows, fixture
from ml_lab.split import temporal_split
from ml_lab.registry import Registry
from ml_lab.serve import Scorer


class SyntheticLabSmoke(TestCase):
    def test_chronological_fold_has_no_shared_ids(self):
        left, right = temporal_split(rows(), "2026-05-06")
        self.assertTrue(all(row["day"] < "2026-05-06" for row in left))
        self.assertTrue(all(row["day"] >= "2026-05-06" for row in right))
        self.assertFalse({row["id"] for row in left} & {row["id"] for row in right})

    def test_valid_current_schema_serves_a_versioned_prediction(self):
        config = fixture("registry")
        score = Scorer(Registry(config["versions"], config["active"]))
        self.assertEqual(score.predict("dispatch-v2", {"package_count": 1, "dispatch_score": 2})["version"], config["active"])

import unittest
from download_counter_episodes import run

class DecemberRegression(unittest.TestCase):
    def test_long_sampling_gap_makes_total_incomplete(self):
        rows = [{"asset":"wheel","at":"2026-12-01T00:00:00Z","count":1},
                {"asset":"wheel","at":"2026-12-03T00:00:00Z","count":4}]
        item = run({"snapshots":rows,"max_gap_seconds":86400})["assets"][0]
        self.assertEqual(len(item["long_sampling_gaps"]),1)
        self.assertEqual(item["sum_observed_nondecreasing_deltas"],3)
        self.assertIsNone(item["complete_increment_total_under_no_hidden_reset_or_correction"])

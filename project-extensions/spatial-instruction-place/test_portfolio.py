import unittest

from libero_manifest import compare_initial_states


class LiberoManifestTest(unittest.TestCase):
    def setUp(self):
        self.task = "pick the black bowl"
        self.states = {self.task.replace(" ", "_"): {
            "demo_0": {"success": True, "initial_state": [1.0, 2.0]},
            "demo_1": {"success": False},
        }}

    def test_reports_paired_eligible_and_skipped_expert_demos(self):
        result = compare_initial_states(self.states, self.states, [self.task], 2)
        self.assertEqual(result[0]["eligible"], ["demo_0"])
        self.assertEqual(result[0]["skipped"], ["demo_1"])
        self.assertEqual(len(result[0]["initial_state_sha256"]["demo_0"]), 64)

    def test_rejects_changed_vectors(self):
        altered = {**self.states, "pick_the_black_bowl": {
            **self.states["pick_the_black_bowl"],
            "demo_0": {"success": True, "initial_state": [1.0, 3.0]},
        }}
        with self.assertRaisesRegex(ValueError, "demo_0"):
            compare_initial_states(self.states, altered, [self.task], 2)

    def test_rejects_missing_trial_and_nonfinite_state(self):
        with self.assertRaisesRegex(ValueError, "demo_2"):
            compare_initial_states(self.states, self.states, [self.task], 3)
        self.states["pick_the_black_bowl"]["demo_0"]["initial_state"] = [float("nan")]
        with self.assertRaisesRegex(ValueError, "demo_0"):
            compare_initial_states(self.states, self.states, [self.task], 2)

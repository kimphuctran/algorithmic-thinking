"""Independent checks for the two chip test schedules at shift handover."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
from chip_test import JOBS, Job, choose, exact, greedy, minutes, points, snapshot


def result(plan):
    return sorted(j.id for j in plan), minutes(plan), points(plan)


class ChipScheduleTests(unittest.TestCase):
    def test_receipt_cutoff_and_hold(self):
        ready, held = snapshot(6, reversed(JOBS))
        self.assertEqual([j.id for j in ready], list("ABCE"))
        self.assertEqual(held, ["D"])
        unknown = Job("X", 6, "Unlisted", 1, 100)
        self.assertEqual(snapshot(6, [unknown]), ([], ["X"]))
        changed = JOBS[:-1] + (JOBS[-1]._replace(points=999),)
        self.assertEqual(snapshot(6, changed), (ready, held))
        self.assertEqual(snapshot(7)[0][-1].id, "F")

    def test_manual_choice_and_rejections(self):
        ready, _ = snapshot(6)
        self.assertEqual(result(choose("AE", ready, 12)), (["A", "E"], 12, 17))
        self.assertEqual(minutes(choose("BE", ready, 12)), 12)
        for ids in ("AA", "Z", "D", "F", "AB"):
            with self.subTest(ids=ids), self.assertRaises(ValueError):
                choose(ids, ready, 12)

    def test_greedy_keeps_scanning_and_exact_compares_subsets(self):
        ready, _ = snapshot(6)
        self.assertEqual(result(greedy(ready, 12)), (["A", "E"], 12, 17))
        self.assertEqual(result(exact(ready, 12)), (["B", "C"], 11, 18))
        ready, _ = snapshot(7)
        self.assertEqual(result(greedy(ready, 11)), (["A"], 8, 9))
        self.assertEqual(result(exact(ready, 11)), (["C", "F"], 9, 20))

    def test_ties_prefer_shorter_then_lexicographically_first(self):
        jobs = [Job("C", 1, "Auto", 3, 5), Job("B", 1, "Auto", 3, 5),
                Job("A", 2, "Avionics", 4, 5)]
        self.assertEqual(result(exact(jobs, 6)), (["B"], 5, 5))
        self.assertEqual(result(greedy(snapshot(6, jobs)[0], 6)), (["B"], 5, 5))

    def test_empty_budget(self):
        for method in (exact, greedy):
            self.assertEqual(result(method(snapshot(6)[0], 0)), ([], 0, 0))


if __name__ == "__main__":
    unittest.main()

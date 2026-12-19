"""Run from labs/lab08: python -m unittest -v"""

import unittest

from lab08 import (
    CUTOFF,
    LATE_B,
    PARCELS,
    REPORTS,
    Report,
    decision_snapshot,
    dispatch_review,
)


class Lab08Test(unittest.TestCase):
    def test_hand_snapshot_at_cutoff(self):
        self.assertEqual(
            decision_snapshot(PARCELS, REPORTS, CUTOFF),
            {"A": "blocked", "B": "ready", "C": "blocked", "D": None},
        )

    def test_hand_queue_at_cutoff(self):
        self.assertEqual(
            dispatch_review(PARCELS, REPORTS, CUTOFF, 1),
            (("A",), ("C",), ("D",)),
        )

    def test_unchanged_when_a_late_receipt_is_added(self):
        with_late = REPORTS + (LATE_B,)
        a = dispatch_review(PARCELS, REPORTS, CUTOFF, 1)
        b = dispatch_review(PARCELS, with_late, CUTOFF, 1)
        self.assertEqual(a, b)

    def test_fixture_exposes_the_deliberate_fault(self):
        naive = dispatch_review(
            PARCELS,
            REPORTS + (LATE_B,),
            CUTOFF,
            1,
            omit_receipt_check=True,
        )
        self.assertEqual(naive, (("B",), ("A", "C"), ("D",)))
        self.assertNotEqual(naive, dispatch_review(PARCELS, REPORTS, CUTOFF, 1))

    def test_same_report_is_admissible_at_its_receipt_minute(self):
        self.assertEqual(
            dispatch_review(PARCELS, REPORTS + (LATE_B,), 68, 1),
            (("B",), ("C",), ("D",)),
        )

    def test_no_capacity_keeps_blocked_and_unknown_separate(self):
        self.assertEqual(
            dispatch_review(PARCELS, REPORTS, CUTOFF, 0),
            ((), ("A", "C"), ("D",)),
        )

    def test_input_order_does_not_decide_ties(self):
        self.assertEqual(
            dispatch_review(PARCELS[::-1], REPORTS[::-1], CUTOFF, 2),
            (("A", "C"), (), ("D",)),
        )

    def test_exhaustive_post_cutoff_invariance_on_fixture_grid(self):
        expected = dispatch_review(PARCELS, REPORTS, CUTOFF, 1)
        for parcel in PARCELS:
            for event in range(55, 63):
                for receipt in range(max(event, CUTOFF + 1), 70):
                    for status in ("ready", "blocked"):
                        row = Report(parcel.key, event, receipt, 6, status)
                        self.assertEqual(
                            dispatch_review(PARCELS, REPORTS + (row,), CUTOFF, 1),
                            expected,
                        )

    def test_invalid_clock_protects_the_contract(self):
        impossible = Report("B", 61, 56, 6, "blocked")
        with self.assertRaises(ValueError):
            decision_snapshot(PARCELS, REPORTS + (impossible,), CUTOFF)

    def test_newest_event_wins_and_tied_event_has_explicit_precedence(self):
        stale = Report("B", 49, 60, 6, "blocked")
        correction = Report("B", 50, 55, 7, "blocked")
        same_minute = Report("B", 50, 55, 8, "ready")
        for extra, expected in ((stale, "ready"), (correction, "blocked")):
            self.assertEqual(
                decision_snapshot(PARCELS, REPORTS + (extra,), CUTOFF)["B"],
                expected,
            )
        self.assertEqual(
            decision_snapshot(
                PARCELS, REPORTS + (same_minute, correction), CUTOFF
            )["B"],
            "ready",
        )


if __name__ == "__main__":
    unittest.main()

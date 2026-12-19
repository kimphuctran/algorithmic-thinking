"""Small independent checks for the book's examples. Run with tools/check.py."""

from itertools import product
from math import exp, log
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))

from design import attention, decoding, packing, retrieval, routes, scale, streaming, structures
from evaluation import policy, rows
from listings import schedule_3, schedule_4, schedule_5


class DesignTests(unittest.TestCase):
    def test_arriving_with_a_ticket_is_a_different_state(self):
        edges = {"S": [("X", 1), ("Y", 0)], "Y": [("X", 0)], "X": [("T", 1)]}
        self.assertIsNone(routes.trip(edges, "S", "T", 0))
        self.assertEqual(routes.trip(edges, "S", "T", 1),
                         [("S", 1), ("Y", 1), ("X", 1), ("T", 0)])
        self.assertEqual(len(routes.trip(edges, "S", "T", 2)), 3)

    def test_probe_past_a_deleted_key_before_reusing_its_slot(self):
        table = [None] * 5
        for key in (4, 9, 14):
            structures.add(table, key)
        table[0] = structures.DELETED
        self.assertEqual(structures.add(table, 14), 1)
        self.assertEqual(structures.add(table, 19), 0)
        self.assertEqual(table.count(14), 1)

    def test_count_and_benefit_are_separate_scheduling_objectives(self):
        job = schedule_4.Job
        jobs = [job("C", 0, 4, 9), job("B", 2, 4, 4), job("A", 0, 2, 4)]
        count, value = schedule_5.exhaustive(jobs)
        self.assertEqual((count, value), (2, 9))
        self.assertEqual(len(schedule_3.most_jobs(jobs)), count)
        self.assertEqual(schedule_4.best_benefit(jobs), (value, [jobs[0]]))

    def test_packing_matches_all_subsets_at_every_capacity(self):
        items = [(2, 3), (3, 4), (4, 5), (5, 5)]
        possibilities = []
        for mask in product((False, True), repeat=len(items)):
            chosen = [pair for pair, take in zip(items, mask) if take]
            possibilities.append((sum(w for w, v in chosen), sum(v for w, v in chosen)))
        for room in range(15):
            with self.subTest(capacity=room):
                best = max(v for w, v in possibilities if w <= room)
                table, ids = packing.table_pack(items, room)
                self.assertEqual(table[-1][room], best)
                self.assertEqual(len(set(ids)), len(ids))
                self.assertLessEqual(sum(items[i][0] for i in ids), room)
                self.assertEqual(sum(items[i][1] for i in ids), best)
                self.assertEqual(packing.rolling(items, room), best)
                self.assertEqual(packing.explore(items, room)[0], best)

    def test_block_summary_preserves_runs_crossing_the_cut(self):
        for bits in product((0, 1), repeat=6):
            for cut in range(7):
                left, right = scale.summary(bits[:cut]), scale.summary(bits[cut:])
                self.assertEqual(scale.combine(left, right), scale.summary(bits))

    def test_overlapping_evidence_counts_each_fact_once(self):
        passages = {"A": {1, 2, 3, 4}, "B": {1, 2, 5}, "C": {3, 4, 6}}
        costs = dict.fromkeys(passages, 1)
        self.assertEqual(len(retrieval.cover(passages, 2)[1]), 5)
        self.assertEqual(retrieval.mask_value(passages, costs, 2), 6)
        for budget in range(4):
            exact, _ = retrieval.exact_coverage(passages, costs, budget)
            self.assertEqual(retrieval.mask_value(passages, costs, budget), exact)

    def test_beam_width_changes_the_best_surviving_sequence(self):
        for width, path, probability in [(1, "Ax", 0.306), (2, "By", 0.36)]:
            trace = decoding.beam(decoding.model, width, 2)
            score, winner = trace[-1][0]
            self.assertEqual(winner, path)
            self.assertAlmostEqual(exp(score), probability)

    def test_attention_ignores_a_common_shift_in_scores(self):
        for shift in (-1000, 0, 1000):
            pairs = [(shift, (4, 0)), (shift + log(3), (0, 2))]
            x, y = attention.one_query(pairs)
            self.assertAlmostEqual(x, 1)
            self.assertAlmostEqual(y, 1.5)

    def test_review_capacity_limits_the_number_actually_reviewed(self):
        for limit in range(len(rows) + 1):
            tp, fp, fn, tn = policy(reversed(rows), 60, limit)
            self.assertEqual(tp + fp, min(limit, 6))
            self.assertEqual(tp + fn, 5)
            self.assertEqual(tn + fp, 7)
            self.assertEqual((tp, fp, fn, tn), policy(rows, 60, limit))

    def test_waiting_room_conserves_arrivals(self):
        demand = [4, 3, 5, 0, 0]
        previous = 0
        for incoming, result in zip(demand, streaming.review(demand), strict=True):
            served, waiting, missed = result
            self.assertEqual(previous + incoming, served + waiting + missed)
            self.assertTrue(0 <= served <= 2 and 0 <= waiting <= 3 and missed >= 0)
            previous = waiting

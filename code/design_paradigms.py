"""One-bench scheduling: count, weighted benefit, and an exact test oracle."""

from bisect import bisect_right
from dataclasses import dataclass
from itertools import combinations
from random import Random


@dataclass(frozen=True)
class Job:
    code: str
    start: int
    end: int
    benefit: int


def ordered(jobs):
    """Reject invalid input, then return a new finish-ordered list."""
    jobs = list(jobs)
    seen = set()
    for j in jobs:
        if not isinstance(j, Job) or type(j.code) is not str or not j.code:
            raise ValueError("every job must have a nonempty string code")
        if j.code in seen:
            raise ValueError("duplicate job code")
        values = (j.start, j.end, j.benefit)
        if any(type(value) is not int for value in values):
            raise ValueError("times and benefit must be integers")
        if not 0 <= j.start < j.end or j.benefit < 0:
            raise ValueError("invalid times or negative benefit")
        seen.add(j.code)
    return sorted(jobs, key=lambda j: (j.end, j.code))


def most_jobs(jobs):
    """Choose a maximum-count schedule by earliest finish."""
    chosen = []
    for j in ordered(jobs):
        if not chosen or j.start >= chosen[-1].end:
            # The end of the last accepted job is the only time needed.
            chosen.append(j)
    return chosen


def best_benefit(jobs):
    """Return the total benefit and one optimal schedule."""
    jobs = ordered(jobs)
    ends = [j.end for j in jobs]
    # Prefix 0 has no jobs. Each later entry stores a prefix size.
    prev = [0]
    best = [0]
    take = [False]
    for index, j in enumerate(jobs):
        p = bisect_right(ends, j.start, 0, index)
        prev.append(p)
        use = j.benefit + best[p]
        skip = best[-1]
        best.append(max(use, skip))
        take.append(use > skip)  # Leave out the new job on a tie.

    i = len(jobs)
    chosen = []
    while i:
        if take[i]:
            chosen.append(jobs[i - 1])
            i = prev[i]
        else:
            i -= 1
    return best[-1], chosen[::-1]  # Backtracking found jobs in reverse.


def feasible(a, b):
    """Check a pair without relying on their order or an end-time array."""
    return a.end <= b.start or b.end <= a.start


def exhaustive(jobs):
    """For small inputs only: independently score every feasible subset."""
    most, value = 0, 0
    for size in range(len(jobs) + 1):
        for group in combinations(jobs, size):
            if all(feasible(a, b) for a, b in combinations(group, 2)):
                most = max(most, size)
                value = max(value, sum(j.benefit for j in group))
    return most, value


BENCH = [Job("A", 0, 3, 4), Job("B", 3, 5, 4), Job("C", 0, 5, 11),
         Job("D", 5, 8, 7), Job("E", 7, 9, 10), Job("F", 8, 10, 4)]


def test_design():
    plain = most_jobs(BENCH)
    score, weighted = best_benefit(BENCH)
    assert [j.code for j in plain] == ["A", "B", "D", "F"]
    assert score == 22
    assert [j.code for j in weighted] == ["C", "D", "F"]
    assert best_benefit([]) == (0, [])
    assert most_jobs([]) == []
    assert best_benefit([Job("X", 0, 1, 0)]) == (0, [])
    tie = [Job("B", 0, 6, 5), Job("A", 0, 6, 5)]
    assert best_benefit(tie)[1] == [tie[1]]
    for bad in ([Job("X", 0, 0, 3)], [BENCH[0], BENCH[0]],
                [Job("X", 2, 4, -1)]):
        for solver in (most_jobs, best_benefit):
            try:
                solver(bad)
            except ValueError:
                continue
            raise AssertionError("invalid jobs should not be scheduled")

    rng = Random(23)
    for _ in range(250):
        jobs = []
        for i in range(rng.randrange(9)):
            start = rng.randrange(15)
            jobs.append(Job(str(i), start, start + rng.randrange(1, 6),
                            rng.randrange(1, 18)))
        rng.shuffle(jobs)
        expected_count, expected_score = exhaustive(jobs)
        result = most_jobs(jobs)
        score, schedule = best_benefit(jobs)
        assert all(feasible(a, b) for a, b in combinations(result, 2))
        assert len(result) == expected_count
        assert all(feasible(a, b) for a, b in combinations(schedule, 2))
        assert len(set(schedule)) == len(schedule)
        assert set(schedule) <= set(jobs)
        assert score == expected_score == sum(j.benefit for j in schedule)


if __name__ == "__main__":
    test_design()
    print("Bench schedule and 250 exact comparisons passed.")

from bisect import bisect_right
from collections import namedtuple
Job = namedtuple("Job", "code start end benefit")

def ordered(jobs):
    # The caller supplies valid jobs with distinct codes.
    return sorted(jobs, key=lambda j: (j.end, j.code))


def best_benefit(jobs):
    """Return the best value and a schedule."""
    jobs = ordered(jobs)
    ends = [j.end for j in jobs]
    # Store prefix sizes. Prefix 0 is empty.
    prev = [0]
    best = [0]
    take = [False]
    for index, j in enumerate(jobs):
        p = bisect_right(ends, j.start, 0, index)
        prev.append(p)
        use = j.benefit + best[p]
        skip = best[-1]
        best.append(max(use, skip))
        take.append(use > skip)  # Skip on a tie.

    i = len(jobs)
    chosen = []
    while i:
        if take[i]:
            chosen.append(jobs[i - 1])
            i = prev[i]
        else:
            i -= 1
    return best[-1], chosen[::-1]  # Reverse the trace.

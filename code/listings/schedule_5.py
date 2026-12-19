from itertools import combinations
from collections import namedtuple
Job = namedtuple("Job", "code start end benefit")

def feasible(a, b):
    """Check a pair in either order."""
    return a.end <= b.start or b.end <= a.start


def exhaustive(jobs):
    """Score every feasible subset for small inputs."""
    most, value = 0, 0
    for size in range(len(jobs) + 1):
        for group in combinations(jobs, size):
            pairs = combinations(group, 2)
            if all(feasible(a, b) for a, b in pairs):
                most = max(most, size)
                points = sum(j.benefit for j in group)
                value = max(value, points)
    return most, value

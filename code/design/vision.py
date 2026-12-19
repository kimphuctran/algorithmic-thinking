"""A two-dimensional example with a read-only, simulated measurement tool."""

from itertools import product


def largest(mask):
    """Count the largest group joined along sides."""
    remaining = set(mask)
    best = 0
    while remaining:
        stack = [remaining.pop()]
        size = 0
        while stack:
            i, j = stack.pop()
            size += 1
            for v in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
                if v in remaining:
                    remaining.remove(v)
                    stack.append(v)
        best = max(best, size)
    return best


def interval(known, unknown):
    return largest(known), largest(known | unknown)


def choose(known, unknown):
    def width_after(v):
        rest = unknown - {v}
        gaps = []
        for bright in (known, known | {v}):
            low, high = interval(bright, rest)
            gaps.append(high - low)
        return max(gaps), v
    return min(unknown, key=width_after)


def inspect(known, unknown, read, budget, target=4, plan=choose):
    """A failed read still costs one call."""
    if type(budget) is not int or budget < 0:
        raise ValueError("use a non-negative integer budget")
    known, unknown = set(known), set(unknown)
    if known & unknown:
        raise ValueError("masks must be disjoint")
    log = []
    while True:
        lo, hi = interval(known, unknown)
        if lo >= target or hi < target:
            answer = "YES" if lo >= target else "NO"
            return answer, (lo, hi), log
        if len(log) == budget:
            return "LIMIT", (lo, hi), log
        v = plan(frozenset(known), frozenset(unknown))
        if v not in unknown:
            return "INVALID", (lo, hi), log
        value = read(v)
        log.append((v, value))
        if type(value) is not int or not 0 <= value <= 255:
            return "UNREAD", (lo, hi), log
        unknown.remove(v)
        if value >= 200:
            known.add(v)


X, Y, Z = (0, 1), (1, 1), (2, 3)
KNOWN = {(0, 0), (0, 2), (2, 1)}
UNKNOWN = {X, Y, Z}


def check():
    for x, y, z in product((199, 200), repeat=3):
        data = {X: x, Y: y, Z: z}
        state, bounds, log = inspect(KNOWN, UNKNOWN, data.get, 2)
        assert state == ("YES" if min(x, y) == 200 else "NO")
        assert log[0][0] == X and all(v != Z for v, _ in log)
        actual = largest(KNOWN | {v for v in data if data[v] >= 200})
        assert bounds[0] <= actual <= bounds[1]


if __name__ == "__main__":
    check()
    for data in ({X: 244, Y: 19}, {X: 180}, {X: 244, Y: 201}, {}):
        print(inspect(KNOWN, UNKNOWN, data.get, 2))

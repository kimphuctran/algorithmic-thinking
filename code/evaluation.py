from fractions import Fraction

rows = [
    ("A", 90, 1), ("B", 80, 0), ("C", 80, 1),
    ("D", 70, 1), ("E", 65, 0), ("F", 60, 1),
    ("G", 55, 0), ("H", 45, 1), ("I", 35, 0),
    ("J", 25, 0), ("K", 15, 0), ("L", 5, 0),
]

def policy(rows, cutoff, limit=None):
    if type(cutoff) is not int or not 0 <= cutoff <= 100:
        raise ValueError("use integer hundredths")
    if limit is not None:
        if type(limit) is not int or limit < 0:
            raise ValueError("invalid capacity")
    rows = list(rows)
    seen = set()
    for key, score, y in rows:
        if not isinstance(key, str) or not key or key in seen:
            raise ValueError("use distinct non-empty string IDs")
        seen.add(key)
        if type(y) is not int or y not in (0, 1):
            raise ValueError("label must be integer 0 or 1")
        if type(score) is not int or not 0 <= score <= 100:
            raise ValueError("invalid score")
    queue = sorted((-s, k) for k, s, _ in rows if s >= cutoff)
    reviewed = {k for _, k in queue[:limit]}
    tp = fp = fn = tn = 0
    for key, _, y in rows:
        if key in reviewed:
            tp += y
            fp += 1 - y
        else:
            fn += y
            tn += 1 - y
    return tp, fp, fn, tn

assert policy(rows, 60) == (4, 2, 1, 5)
assert policy(rows, 60, 4) == (3, 1, 2, 6)
assert policy(rows, 45, 4) == policy(rows, 60, 4)
assert policy(rows, 80, 2) == (1, 1, 4, 6)
assert policy([("Z", 60, 1)], 60) == (1, 0, 0, 0)
total = sum((p - 100 * y)**2 for _, p, y in rows)
assert Fraction(total, 100**2 * len(rows)) == Fraction(871, 4800)

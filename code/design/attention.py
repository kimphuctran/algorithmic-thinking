"""Stable calculation for one query and a stream of already computed scores."""
from math import exp, isclose, log


def one_query(pairs):
    """Use finite scores and equal-length value vectors."""
    high, mass, total = -float("inf"), 0., None
    for score, value in pairs:
        if total is None:
            total = [0.] * len(value)
        new_high = max(high, score)
        a = exp(high - new_high)
        b = exp(score - new_high)
        mass = a * mass + b
        pairs_at_key = zip(total, value, strict=True)
        total = [a*x + b*y for x, y in pairs_at_key]
        high = new_high
    if total is None:
        raise ValueError("no visible key")
    return [x / mass for x in total]


if __name__ == "__main__":
    for shift in (0, 1000, -1000):
        v = one_query([(shift, (4,0)), (shift+log(3), (0,2))])
        assert all(isclose(a,b) for a,b in zip(v,[1.,1.5]))
        print(shift, v)

"""Chip inspection. Optical calibration and training examples."""
from functools import lru_cache
from math import fsum, isclose
from itertools import product, combinations


def fit_stripe(pattern, light, rate, steps):
    """Fit level and contrast for a centred pattern."""
    n = len(pattern)
    if n == 0 or n != len(light) or fsum(pattern) != 0:
        raise ValueError("centre the pattern and match lengths")
    offset = fsum(light) / n
    energy = fsum(x*x for x in pattern)
    if energy == 0:
        raise ValueError("contrast needs a non-flat pattern")
    cross = fsum(x*(y-offset) for x, y in zip(pattern, light))
    a = 0.0
    trace = [a]
    for _ in range(steps):
        slope = (energy*a - cross) / n
        a -= rate*slope
        trace.append(a)
    return offset, cross/energy, trace


def best_schedule(fresh, weeks, penalty=2):
    """Break ties in favour of exercise A."""
    @lru_cache(None)
    def value(t, last, run):
        if t == 0:
            return 0
        def offer(exercise):
            repeat = run if exercise == last else 0
            reward = max(0, fresh[exercise] - penalty*repeat)
            return reward + value(t-1, exercise, repeat+1)
        a, b = offer("A"), offer("B")
        choice[t, last, run] = "A" if a >= b else "B"
        return max(a, b)

    choice = {}
    total = value(weeks, None, 0)
    last, run, path = None, 0, []
    for t in range(weeks, 0, -1):
        exercise = choice[t, last, run]
        path.append(exercise)
        run = run+1 if exercise == last else 1
        last = exercise
    return total, "".join(path)


def score_schedule(path, fresh, penalty=2):
    """Score by looking backwards along the actual path."""
    result = []
    for i, exercise in enumerate(path):
        start = i
        while start and path[start-1] == exercise:
            start -= 1
        result.append(max(0, fresh[exercise] - penalty*(i-start)))
    return result


def estimate(completions, probability, team_size):
    """Estimate the completion fraction under equal invitation probabilities."""
    return completions / (team_size * probability)


def check_cases():
    pattern = (-1, 0, 1, 0)
    y = (1.1, 3.2, 4.9, 2.8)
    b, a, trace = fit_stripe(pattern, y, 1, 3)
    assert isclose(a, 1.9) and isclose(b, 3)
    for k, z in enumerate(trace):
        assert isclose(z, 1.9*(1-0.5**k), abs_tol=1e-12)
    shifted = y[-1:] + y[:-1]
    assert isclose(fit_stripe(pattern, shifted, 1, 3)[1], .2)
    for c in (-3, 0, 6):
        assert isclose(fit_stripe(pattern, [v+c for v in y], 1, 2)[1], a)
    assert isclose(fit_stripe(pattern, y, 4, 6)[2][-1], 0, abs_tol=1e-12)
    assert best_schedule(dict(A=4, B=8), 3) == (20, "BAB")
    checked = 0
    for weeks in range(8):
        for a, b, cost in product(range(5), range(5), range(4)):
            fresh = dict(A=a, B=b)
            candidates = ("".join(path) for path in product("AB", repeat=weeks))
            plan = max(candidates, key=lambda p: sum(score_schedule(p, fresh, cost)))
            assert best_schedule(fresh, weeks, cost) == (sum(score_schedule(plan, fresh, cost)), plan)
            checked += 1
    for willing in range(11):
        estimates = [estimate(sum(i < willing for i in pair), .2, 10)
                     for pair in combinations(range(10), 2)]
        assert isclose(fsum(estimates)/45, willing/10)
    return checked


if __name__ == "__main__":
    print(check_cases(), "training schedule comparisons passed")

"""A bounded heap on a generated stream, a cache model and a parallel reduction."""
from collections import OrderedDict
from heapq import heappush, heapreplace
from math import gcd
from statistics import median
from time import perf_counter
import sys


def stream(n):
    assert gcd(n, 104729) == 1
    for i in range(n):
        yield (104729*i + 2347) % n


def smallest(xs, k):
    heap = []
    replaced = 0
    if k <= 0:
        return [], 0
    for x in xs:
        if len(heap) < k:
            heappush(heap, -x)
        elif x < -heap[0]:
            heapreplace(heap, -x)
            replaced += 1
    return sorted(-x for x in heap), replaced


def cache_misses(n, words, lines, order, tile=4):
    """Count fills in a cold, fully associative LRU cache."""
    if order == "row":
        offsets = range(n*n)
    elif order == "column":
        offsets = (i*n+j for j in range(n) for i in range(n))
    elif order == "tile":
        offsets = (i*n+j for r in range(0, n, tile)
                   for c in range(0, n, tile)
                   for i in range(r, min(r+tile, n))
                   for j in range(c, min(c+tile, n)))
    else:
        raise ValueError(order)
    cache, misses = OrderedDict(), 0
    for offset in offsets:
        line = offset//words
        if line in cache:
            cache.move_to_end(line)
        else:
            misses += 1
            if len(cache) == lines:
                cache.popitem(last=False)
            cache[line] = None
    return misses


def summary(bits):
    n, lead, tail, longest = 0, 0, 0, 0
    for bit in bits:
        if bit and lead == n:
            lead += 1
        tail = tail+1 if bit else 0
        longest = max(longest, tail)
        n += 1
    return n, lead, tail, longest


def combine(a, b):
    n, p, s, best = a
    m, q, t, other = b
    return (n+m, p+q if p == n else p, s+t if t == m else t,
            max(best, other, s+q))


def benchmark(sizes, k=64, repeats=3):
    print("n,replacements,heap_med_s,sort_med_s")
    for n in sizes:
        times, baseline = [], []
        for _ in range(repeats):
            start = perf_counter()
            result, count = smallest(stream(n), k)
            times.append(perf_counter()-start)
            assert result == list(range(min(n, k)))
            if n <= 100_000:
                start = perf_counter()
                exact = sorted(stream(n))[:k]
                baseline.append(perf_counter()-start)
                assert exact == result
        print(n, count, round(median(times), 6),
              round(median(baseline), 6) if baseline else "skipped", sep=",")


if __name__ == "__main__":
    print("Line fills", [cache_misses(8, 4, 4, order)
                         for order in ["row", "column", "tile"]])
    print("Combined", combine(summary([0,1,1]), summary([1,1,0])))
    sizes = [1_000, 10_000, 100_000]
    if "--large" in sys.argv:
        sizes += [1_000_000, 10_000_000]
    benchmark(sizes)

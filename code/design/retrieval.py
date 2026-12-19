"""A teaching index inspired by HNSW. Small exact, offline layer construction."""
from heapq import heappop, heappush, heapreplace, nsmallest
from random import Random
from itertools import combinations


def distance(x, y):
    return sum((a-b)**2 for a, b in zip(x, y, strict=True))


def layers(points, m=4, seed=13):
    """Use the nearest earlier points in each layer.
    Add reverse links without trimming them.
    """
    rng = Random(seed)
    levels = [{}]
    for i, vector in enumerate(points):
        height = 0
        while rng.random() < 0.25:
            height += 1
        while len(levels) <= height:
            levels.append({})
        for graph in levels[:height+1]:
            def rank(j):
                return distance(vector, points[j]), j
            links = nsmallest(m, graph, key=rank)
            graph[i] = links
            for j in links:
                graph[j].append(i)
    return levels


def search_layer(graph, entry, width, score):
    """Break ties by ID. Expand a vertex at most once."""
    seen = {entry}
    front = [(score(entry), entry)]
    keep = [(-score(entry), -entry)]
    while front:
        d, i = heappop(front)
        worst = (-keep[0][0], -keep[0][1])
        if len(keep) == width and (d, i) > worst:
            break
        for j in graph[i]:
            if j in seen:
                continue
            seen.add(j)
            value = score(j)
            if len(keep) < width:
                heappush(keep, (-value, -j))
            elif (value, j) < (-keep[0][0], -keep[0][1]):
                heapreplace(keep, (-value, -j))
            else:
                continue
            heappush(front, (value, j))
    return sorted((-d, -i) for d, i in keep)


def query(points, levels, target, k, width):
    if not 1 <= k <= width or k > len(points):
        raise ValueError("use 1 <= k <= width and k <= number of points")
    memo = {}
    def score(i):
        if i not in memo:
            memo[i] = distance(points[i], target)
        return memo[i]
    node = next(iter(levels[-1]))
    for graph in reversed(levels[1:]):
        node = search_layer(graph, node, 1, score)[0][1]
    result = search_layer(levels[0], node, width, score)
    return [i for d, i in result[:k]], len(memo)


def compare_index(n=600, dim=8, queries=40, k=5):
    rng = Random(23)
    def vector():
        return tuple(rng.random() for _ in range(dim))
    points = [vector() for _ in range(n)]
    index = layers(points)
    test = [vector() for _ in range(queries)]
    exact = [set(nsmallest(k, range(n), key=lambda i: (distance(points[i], q), i)))
             for q in test]
    for width in (5, 10, 30, 60):
        hits = cost = 0
        for q, gold in zip(test, exact):
            found, evaluations = query(points, index, q, k, width)
            hits += len(gold.intersection(found))
            cost += evaluations
        print(width, hits, hits/(k*queries), cost/queries)


def cover(passages, k):
    selected, covered = [], set()
    for _ in range(min(k, len(passages))):
        i = min((i for i in passages if i not in selected),
                key=lambda i: (-len(passages[i]-covered), i))
        if not passages[i]-covered:
            break
        selected.append(i)
        covered.update(passages[i])
    return selected, covered


def exact_coverage(passages, costs, budget):
    """Subset oracle for very small collections."""
    best = (0, ())
    for k in range(len(passages)+1):
        for subset in combinations(passages, k):
            if sum(costs[i] for i in subset) <= budget:
                size = len(set().union(*(passages[i] for i in subset)))
                if size > best[0]:
                    best = (size, subset)
    return best


def mask_value(passages, costs, budget):
    """Maximise coverage. Integer fact IDs start at 1."""
    current = {0: 0}
    for key, facts in passages.items():
        bits = sum(1 << (i-1) for i in facts)
        after = current.copy()
        for mask, cost in current.items():
            total = cost + costs[key]
            if total <= budget:
                union = mask | bits
                old_cost = after.get(union, budget + 1)
                after[union] = min(old_cost, total)
        current = after
    return max(mask.bit_count() for mask in current)


if __name__ == "__main__":
    compare_index()
    passages = dict(A={1,2,3,4}, B={1,2,5}, C={3,4,6})
    print(cover(passages, 2))
    print(exact_coverage(passages, dict(A=1, B=1, C=1), 2))

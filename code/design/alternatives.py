"""Changing an assumption. Selection, negative lengths, networks and scaling."""
from random import Random
from fractions import Fraction


def select(a, k, seed=17):
    """Select a zero-based rank, counting duplicates."""
    if not 0 <= k < len(a):
        raise IndexError(k)
    rng = Random(seed)
    while True:
        pivot = rng.choice(a)
        lo = [x for x in a if x < pivot]
        hi = [x for x in a if x > pivot]
        if k < len(lo):
            a = lo
        elif k >= len(a)-len(hi):
            k -= len(a)-len(hi)
            a = hi
        else:
            return pivot


def bellman_ford(vertices, arcs, source):
    """A round reads only distances from the preceding round."""
    infinity = float("inf")
    dist = dict.fromkeys(vertices, infinity)
    dist[source] = 0
    for _ in range(len(vertices)-1):
        after = dist.copy()
        for u, v, w in arcs:
            after[v] = min(after[v], dist[u]+w)
        if after == dist:
            break
        dist = after
    if any(dist[u]+w < dist[v] for u, v, w in arcs):
        raise ValueError("reachable negative cycle")
    return dist


def forest(vertices, edges):
    """Build a minimum forest from edges (u, v, cost)."""
    parent = {u: u for u in vertices}
    size = {u: 1 for u in vertices}
    def root(u):
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u
    result = []
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        a, b = root(u), root(v)
        if a == b:
            continue
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]
        result.append((u, v, w))
    return result


def scaled(items, capacity, epsilon=Fraction(1, 4)):
    """Scale integer profits using rational epsilon."""
    if not 0 < epsilon < 1:
        raise ValueError("epsilon must be in (0, 1)")
    ids = [i for i, (w, v) in enumerate(items)
           if w <= capacity and v > 0]
    if not ids:
        return 0, []
    peak = max(items[i][1] for i in ids)
    unit = Fraction(epsilon) * peak / len(ids)
    profits = [items[i][1] // unit for i in ids]
    inf = capacity + 1
    rows = [[0] + [inf]*sum(profits)]
    for i, gain in zip(ids, profits):
        w = items[i][0]
        old = rows[-1]
        new = old.copy()
        for score in range(gain, len(new)):
            new[score] = min(old[score], old[score-gain] + w)
        rows.append(new)
    score = max(s for s, w in enumerate(rows[-1])
                if w <= capacity)
    take = []
    for j in range(len(ids), 0, -1):
        if rows[j][score] < rows[j-1][score]:
            take.append(ids[j-1])
            score -= profits[j-1]
    return sum(items[i][1] for i in take), take[::-1]


def banded(x, y, k):
    """For k >= 0 return min(edit distance, k+1)."""
    far = k+1
    if abs(len(x)-len(y)) > k:
        return far
    prev = {j: j for j in range(min(k, len(y))+1)}
    for i, a in enumerate(x, 1):
        row = {0: i} if i <= k else {}
        for j in range(max(1, i-k), min(len(y), i+k)+1):
            row[j] = min(far, prev.get(j, far)+1,
                         row.get(j-1, far)+1,
                         prev.get(j-1, far)+(a != y[j-1]))
        prev = row
    return prev[len(y)]


if __name__ == "__main__":
    print(select([8, 2, 5, 5, 1, 9], 3))
    arcs = [("S","A",2), ("S","B",5), ("B","A",-4)]
    print(bellman_ford("SAB", arcs, "S"))
    print(forest("SAB", [("S","A",3), ("S","B",4), ("A","B",2)]))
    print(scaled([(2,3),(3,4),(4,5),(5,5)], 7))

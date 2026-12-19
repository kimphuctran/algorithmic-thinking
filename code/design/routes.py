"""States, a single-use ticket, shortest paths and precedence constraints."""
from collections import deque
from heapq import heappop, heappush
from itertools import count


def trip(edges, start, target, tickets=1):
    """Minimise legs. A leg costs zero or one ticket."""
    source = (start, tickets)
    queue = deque([source])
    parent = {source: None}
    while queue:
        here, left = state = queue.popleft()
        if here == target:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1]
        for there, cost in edges.get(here, ()):
            if left < cost:
                continue
            after = (there, left - cost)
            if after not in parent:
                parent[after] = state
                queue.append(after)
    return None


def shortest(edges, source):
    """Use finite non-negative lengths and lazy deletion."""
    serial = count()
    dist, parent = {source: 0}, {source: None}
    heap = [(0, next(serial), source)]
    while heap:
        value, _, u = heappop(heap)
        if value != dist[u]:
            continue
        for v, length in edges.get(u, ()):
            candidate = value + length
            if candidate < dist.get(v, float("inf")):
                dist[v], parent[v] = candidate, u
                heappush(heap, (candidate, next(serial), v))
    return dist, parent


def project(duration, edges):
    """Return order, starts, slack, critical path and finish.
    Non-negative durations. Prerequisites point to successors.
    """
    following = {u: [] for u in duration}
    pending = dict.fromkeys(duration, 0)
    for u, v in edges:
        following[u].append(v)
        pending[v] += 1
    ready = deque(u for u in duration if pending[u] == 0)
    start, prev, order = dict.fromkeys(duration, 0), {}, []
    while ready:
        u = ready.popleft()
        order.append(u)
        finish = start[u] + duration[u]
        for v in following[u]:
            if v not in prev or finish > start[v]:
                start[v], prev[v] = finish, u
            pending[v] -= 1
            if pending[v] == 0:
                ready.append(v)
    if len(order) != len(duration):
        raise ValueError("Cycle in prerequisites")
    if not order:
        return [], {}, {}, [], 0
    end = max((u for u in order if not following[u]),
              key=lambda u: start[u] + duration[u])
    total = start[end] + duration[end]
    latest = {}
    for u in reversed(order):
        starts = (latest[v] for v in following[u])
        last_finish = min(starts, default=total)
        latest[u] = last_finish - duration[u]
    path = [end]
    while path[-1] in prev:
        path.append(prev[path[-1]])
    slack = {u: latest[u] - start[u] for u in order}
    return order, start, slack, path[::-1], total


if __name__ == "__main__":
    campus = {"S": [("X", 1), ("Y", 0)], "Y": [("X", 0)], "X": [("T", 1)]}
    print(trip(campus, "S", "T"))
    assert trip(campus, "S", "T", 0) is None
    assert len(trip(campus, "S", "T", 2)) == 3
    roads = {"S": [("A", 8), ("B", 2)], "A": [("T", 1)],
             "B": [("C", 2)], "C": [("T", 2), ("S", 1)]}
    print(shortest(roads, "S"))
    d = dict(A=2, B=4, C=3, D=2)
    dependencies = ["AB", "AC", "BD", "CD"]
    print(project(d, dependencies))
    try:
        project(d, dependencies + ["DB"])
    except ValueError as exc:
        print(exc)
    else:
        raise AssertionError("cycle not detected")

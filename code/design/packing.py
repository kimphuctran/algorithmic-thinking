"""0/1 knapsack on (positive weight, non-negative value) integer pairs."""
from fractions import Fraction


def table_pack(items, capacity):
    rows = [[0] * (capacity + 1)]
    for weight, value in items:
        old = rows[-1]
        new = old.copy()
        for room in range(weight, capacity + 1):
            take = value + old[room - weight]
            new[room] = max(old[room], take)
        rows.append(new)
    chosen = []
    room = capacity
    for i in range(len(items), 0, -1):
        if rows[i][room] > rows[i-1][room]:
            chosen.append(i - 1)
            room -= items[i-1][0]
    return rows, chosen[::-1]


def rolling(items, capacity):
    best = [0] * (capacity + 1)
    for weight, value in items:
        for room in range(capacity, weight - 1, -1):
            take = value + best[room - weight]
            best[room] = max(best[room], take)
    return best[-1]


def ordered(items, capacity):
    feasible = [i for i, (w, v) in enumerate(items) if w <= capacity]
    return sorted(feasible, key=lambda i: Fraction(items[i][1], items[i][0]),
                  reverse=True)


def approximate(items, capacity):
    """Return a half-approximation and an upper bound."""
    take, value, room = [], 0, capacity
    for i in ordered(items, capacity):
        w, v = items[i]
        if w > room:
            upper = value + Fraction(room*v, w)
            if v > value:
                return v, [i], upper
            return value, take, upper
        take.append(i)
        value += v
        room -= w
    return value, take, Fraction(value)


def explore(items, capacity, use_bound=True):
    """Try both choices in a depth-first search."""
    order = ordered(items, capacity)
    winner, best, chosen = [], 0, []
    stats = dict(calls=0, cuts=0)

    def limit(i, room, value):
        for j in range(i, len(order)):
            w, v = items[order[j]]
            if w > room:
                return value + (room*v)//w
            room -= w
            value += v
        return value

    def visit(i, room, value):
        nonlocal winner, best
        stats["calls"] += 1
        if value > best:
            best, winner = value, chosen.copy()
        if i == len(order):
            return
        if use_bound and limit(i, room, value) <= best:
            stats["cuts"] += 1
            return
        k = order[i]
        w, v = items[k]
        if w <= room:
            chosen.append(k)
            visit(i+1, room-w, value+v)
            chosen.pop()
        visit(i+1, room, value)

    visit(0, capacity, 0)
    return best, winner, stats


def edit(a, b):
    """Return a unit-cost edit table and an alignment."""
    d = [list(range(len(b)+1))]
    for i, x in enumerate(a, 1):
        row = [i]
        for j, y in enumerate(b, 1):
            row.append(min(d[i-1][j]+1, row[j-1]+1,
                           d[i-1][j-1] + (x != y)))
        d.append(row)
    i, j, pairs = len(a), len(b), []
    while i or j:
        if (i and j and
                d[i][j] == d[i-1][j-1] + (a[i-1] != b[j-1])):
            pairs.append((a[i-1], b[j-1]))
            i, j = i-1, j-1
        elif i and d[i][j] == d[i-1][j]+1:
            pairs.append((a[i-1], None))
            i -= 1
        else:
            pairs.append((None, b[j-1]))
            j -= 1
    return d, pairs[::-1]


if __name__ == "__main__":
    items = [(2, 3), (3, 4), (4, 5), (5, 5)]
    print("Approximation", approximate(items, 7))
    print("Backtracking", explore(items, 7, False))
    print("Bounded", explore(items, 7))
    print("Table", table_pack(items, 7))
    print("Rolling", rolling(items, 7))
    print("Alignment", edit("CART", "CAT"))

"""Fixed-size linear probing, a binary min-heap and two finite stream sketches."""
from hashlib import blake2b
from math import log
DELETED = object()


def position(table, key):
    """Return slot and membership. None marks unused slots."""
    hole = None
    for step in range(len(table)):
        i = (key + step) % len(table)
        entry = table[i]
        if entry is None:
            return (i if hole is None else hole), False
        if entry is DELETED:
            if hole is None:
                hole = i
        elif entry == key:
            return i, True
    if hole is not None:
        return hole, False
    return None, False


def add(table, key):
    i, found = position(table, key)
    if i is None:
        raise OverflowError("grow and reinsert the live keys")
    if not found:
        table[i] = key
    return i


def sift_down(a, i):
    while 2*i + 1 < len(a):
        child = 2*i + 1
        if child + 1 < len(a) and a[child + 1] < a[child]:
            child += 1
        if a[i] <= a[child]:
            return
        a[i], a[child] = a[child], a[i]
        i = child


def build_heap(a):
    for i in range(len(a)//2 - 1, -1, -1):
        sift_down(a, i)


def push(a, x):
    a.append(x)
    i = len(a) - 1
    while i and a[i] < a[(i - 1)//2]:
        parent = (i - 1)//2
        a[parent], a[i] = a[i], a[parent]
        i = parent


def pop_min(a):
    result = a[0]
    last = a.pop()
    if a:
        a[0] = last
        sift_down(a, 0)
    return result


def hash64(key, salt=0):
    """Stable 64-bit digest for the integer keys in this demonstration."""
    s = f"{salt}:{key}".encode("ascii")
    return int.from_bytes(blake2b(s, digest_size=8).digest(), "big")


class Bloom:
    def __init__(self, bits, probes):
        if bits < 1 or probes < 1:
            raise ValueError("use positive sizes")
        self.m, self.k = bits, probes
        self.data = bytearray((bits + 7)//8)

    def places(self, key):
        for j in range(self.k):
            yield divmod(hash64(key, j) % self.m, 8)

    def insert(self, key):
        for byte, bit in self.places(key):
            self.data[byte] |= 1 << bit

    def maybe(self, key):
        return all(self.data[byte] & (1 << bit)
                   for byte, bit in self.places(key))


class Distinct:
    """HyperLogLog for a moderate range. No large-range correction."""
    def __init__(self, p=10):
        if not 7 <= p <= 16:
            raise ValueError("this example uses 7 to 16 index bits")
        self.p = p
        self.register = bytearray(1 << p)

    def insert(self, key):
        h = hash64(key)
        j = h >> (64 - self.p)
        suffix = h & ((1 << (64 - self.p)) - 1)
        rank = 1 + (64 - self.p) - suffix.bit_length()
        self.register[j] = max(self.register[j], rank)

    def estimate(self):
        m = len(self.register)
        alpha = 0.7213 / (1 + 1.079 / m)
        raw = alpha * m * m / sum(2.0**(-r) for r in self.register)
        empty = self.register.count(0)
        if empty and raw <= 2.5*m:
            return m * log(m/empty)
        return raw


if __name__ == "__main__":
    table = [None] * 7
    for item in (10, 17, 24):
        add(table, item)
    print(table)
    table[4] = DELETED
    assert add(table, 24) == 5 and add(table, 31) == 4
    a = [9, 4, 7, 1, 3, 6]
    build_heap(a)
    print(a)
    print([pop_min(a) for _ in range(len(a))])
    f, h = Bloom(100_000, 7), Distinct()
    for key in range(10_000):
        f.insert(key)
        h.insert(key)
        h.insert(key)
    assert all(f.maybe(k) for k in range(10_000))
    print("New keys flagged out of 10000", sum(f.maybe(k) for k in range(10_000, 20_000)))
    print("Estimated distinct count", round(h.estimate()))

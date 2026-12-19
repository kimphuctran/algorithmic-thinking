"""Chapter 6. Character BPE, greedy WordPiece and two causal heads."""
from collections import Counter
from math import exp, isclose, log


def merge(parts, pair):
    out = []
    i = 0
    while i < len(parts):
        if tuple(parts[i:i+2]) == pair:
            out.append(pair[0] + pair[1])
            i += 2
        else:
            out.append(parts[i])
            i += 1
    return out


def train(counts, rounds):
    """Word counts are positive integers. Break ties alphabetically."""
    rows = [(list(w), n) for w, n in counts.items()]
    rules = []
    for _ in range(rounds):
        pairs = Counter()
        for parts, n in rows:
            for pair in zip(parts, parts[1:]):
                pairs[pair] += n
        if not pairs:
            break
        best = min(pairs, key=lambda x: (-pairs[x], x))
        rules.append(best)
        rows = [(merge(p, best), n) for p, n in rows]
    return rules


def encode(word, rules):
    """Assume each letter is in the starting alphabet."""
    parts = list(word)
    for pair in rules:
        parts = merge(parts, pair)
    return parts


def wordpiece(word, vocab):
    """Greedy longest match. Input is a single word of letters."""
    parts = []
    start = 0
    while start < len(word):
        prefix = "" if start == 0 else "##"
        for end in range(len(word), start, -1):
            piece = prefix + word[start:end]
            if piece in vocab:
                parts.append(piece)
                start = end
                break
        else:
            return ["[UNK]"]
    return parts


def dot(row, column):
    return sum(a*b for a, b in zip(row, column, strict=True))


def scalar_head(rows, query, key, value):
    """Project to a one-coordinate causal head. Only past and current rows."""
    keys = [dot(x, key) for x in rows]
    values = [dot(x, value) for x in rows]
    out = []
    for i, row in enumerate(rows):
        q = dot(row, query)
        scores = [q*k for k in keys[:i+1]]
        peak = max(scores)
        mass = [exp(s-peak) for s in scores]
        out.append(dot(mass, values[:i+1]) / sum(mass))
    return out


def two_heads(rows):
    query = (1, 1)
    first = scalar_head(rows, query, (0, log(3)), (4, 0))
    second = scalar_head(rows, query, (log(3), 0), (0, 2))
    return [(u+v, u-v) for u, v in zip(first, second, strict=True)]


if __name__ == "__main__":
    # Synthetic labels from a chip verification index.
    counts = {"ip": 6, "sip": 2, "sim": 3, "sil": 2}
    rules = train(counts, 2)
    assert rules == [("i", "p"), ("s", "i")]
    assert merge(list("aaa"), ("a", "a")) == ["aa", "a"]
    assert encode("sip", rules) == ["s", "ip"]
    assert encode("slip", rules) == ["s", "l", "ip"]
    vocab = {"s", "si", "##ip", "##p"}
    assert wordpiece("sip", vocab) == ["si", "##p"]
    assert wordpiece("sip", vocab - {"##p"}) == ["[UNK]"]
    print("BPE", rules, encode("sip", rules))
    print("WordPiece", wordpiece("sip", vocab))
    rows = [(1, 0), (0, 1)]
    result = two_heads(rows)
    assert result[0] == (4, 4)
    assert all(isclose(a, b) for a, b in zip(result[1], (1.5, 0.5)))
    assert two_heads(rows + [(12, 4)])[:2] == result
    print("Two heads", result)

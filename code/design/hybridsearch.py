"""Hybrid retrieval and decoding using invented inputs. Python 3.10+."""
from collections import Counter
from fractions import Fraction
from math import exp, fsum, isclose, isfinite, log, log1p
from random import Random


def bm25(query, pages, k1=1.0, b=0.75):
    """Small in-memory version. Ignore repeated query terms."""
    docs = {i: text.lower().split() for i, text in pages.items()}
    terms = set(query.lower().split())
    n = len(docs)
    if not n or not all(docs.values()):
        raise ValueError("use nonempty documents")
    average = sum(map(len, docs.values())) / n
    scores = dict.fromkeys(docs, 0.0)
    counts = {i: Counter(words) for i, words in docs.items()}
    for term in sorted(terms):
        df = sum(term in row for row in counts.values())
        idf = log1p((n - df + 0.5) / (df + 0.5))
        for i, row in counts.items():
            f = row[term]
            norm = 1 - b + b * len(docs[i]) / average
            scores[i] += idf * (k1 + 1) * f / (f + k1 * norm)
    return scores


def rank(scores):
    return sorted(scores, key=lambda i: (-scores[i], i))


def fuse(lists, c=1):
    """Sum reciprocal ranks. The first rank is 1."""
    scores = {}
    for ids in lists:
        for r, i in enumerate(ids, 1):
            scores[i] = scores.get(i, 0) + Fraction(1, c + r)
    return scores


def retrieve(query, pages, vectors, q, depth=2, shortlist=2):
    """Use a phrase match to rerank a short fused list."""
    lexical = bm25(query, pages)
    dense = {i: sum(x*y for x,y in zip(q, vectors[i], strict=True))
             for i in pages}
    fused = fuse([rank(lexical)[:depth], rank(dense)[:depth]])
    candidates = rank(fused)[:shortlist]
    words = query.lower().split()
    if not words:
        raise ValueError("empty query")
    def matches(i):
        tokens = pages[i].lower().split()
        return any(tokens[j:j+len(words)] == words
                   for j in range(len(tokens)-len(words)+1))
    return lexical, dense, fused, sorted(candidates, key=lambda i: not matches(i))


def temperature_probs(logits, temperature=1.0):
    """Start with finite scores. Subtract the maximum before division."""
    if not isfinite(temperature) or temperature <= 0:
        raise ValueError("temperature must be finite and positive")
    if not logits or not all(map(isfinite, logits)):
        raise ValueError("use finite logits")
    high = max(logits)
    weights = [exp((z-high)/temperature) for z in logits]
    total = fsum(weights)
    return [w/total for w in weights]


def truncate(probs, *, k=None, p=None):
    """Keep the original ID order. Use one filter at a time."""
    if (k is None) == (p is None):
        raise ValueError("choose one filter")
    if k is not None and not 1 <= k <= len(probs):
        raise ValueError("invalid count")
    if p is not None and not 0 < p <= 1:
        raise ValueError("invalid mass")
    order = sorted(range(len(probs)), key=lambda i: (-probs[i], i))
    out = [0] * len(probs)
    mass = 0
    for r, i in enumerate(order, 1):
        out[i] = probs[i]
        mass += probs[i]
        if r == k or (p is not None and p < 1 and mass >= p):
            break
    return [x/mass for x in out]


def choose(weights, rng):
    """Draw by cumulative mass, ignoring zero weights."""
    ids = [i for i, w in enumerate(weights) if w > 0]
    return rng.choices(ids, weights=[weights[i] for i in ids])[0]


def verify_one(target, draft, rng):
    """Both vectors use the same token IDs and current prefix."""
    pairs = list(zip(target, draft, strict=True))
    i = choose(draft, rng)
    if rng.random() < min(1, target[i] / draft[i]):
        return i, True
    spare = [max(p-q, 0) for p, q in pairs]
    return choose(spare, rng), False


def output_law(target, draft):
    """Use fractions for an exact audit of all paths through one step."""
    pairs = list(zip(target, draft, strict=True))
    assert min(target) >= 0 and min(draft) >= 0
    assert sum(target) == sum(draft) == 1
    kept = [q*min(1, p/q) if q else 0 for p, q in pairs]
    reject = 1 - sum(kept)
    if reject == 0:
        return kept, reject
    spare = [max(p-q, 0) for p, q in pairs]
    return [a + reject*r/sum(spare) for a, r in zip(kept, spare)], reject

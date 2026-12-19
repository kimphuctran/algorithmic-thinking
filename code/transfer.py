"""Fictional emergency desk, reconciliation and text-routing cases."""
from collections import defaultdict


def desk(records, cutoff, capacity):
    """Fixed snapshot. A clinician has supplied every priority code."""
    if type(capacity) is not int or capacity < 0:
        raise ValueError("invalid capacity")
    queue, unknown = [], []
    for key, arrived, received, code in records:
        if max(arrived, received) > cutoff:
            continue
        if code is None:
            unknown.append(key)
        elif code in ("P1", "P2"):
            queue.append((code, arrived, key))
        else:
            raise ValueError("unknown priority code")
    order = [key for _, _, key in sorted(queue)]
    return order[:capacity], order[capacity:], sorted(unknown)


def reconcile(events, invoices):
    """A distinct event is a posting. A repeat ID is a retransmission."""
    copies = defaultdict(set)
    for event, invoice, cents in events:
        if invoice not in invoices or type(cents) is not int or cents < 0:
            raise ValueError("unknown invoice or invalid amount")
        copies[event].add((invoice, cents))
    totals = dict.fromkeys(invoices, 0)
    disputed = set()
    for alternatives in copies.values():
        if len(alternatives) != 1:
            disputed.update(i for i, _ in alternatives)
        else:
            invoice, cents = next(iter(alternatives))
            totals[invoice] += cents
    return {i: ("review" if i in disputed else invoices[i] - totals[i])
            for i in invoices}


def keyword(message):
    words = set(message.casefold().split())
    matches = words & {"book", "camera"}
    return next(iter(matches)) if len(matches) == 1 else "clarify"


arrivals = [("A", 2, 2, "P2"), ("B", 4, 6, "P1"),
            ("C", 3, 3, None), ("D", 5, 5, "P1")]
payments = [("X", "I", 600), ("X", "I", 600), ("Y", "I", 400),
            ("Z", "J", 700), ("Z", "J", 750)]
messages = ["Renew my camera", "Renew my book and camera",
            "Can I keep the kit", "Renew my book, please",
            "Do not renew my camera"]
if __name__ == "__main__":
    for minute in (5, 6):
        print(minute, desk(arrivals, minute, 1))
    print(reconcile(payments, {"I": 1000, "J": 700}))
    for message in messages:
        print(message, "->", keyword(message))

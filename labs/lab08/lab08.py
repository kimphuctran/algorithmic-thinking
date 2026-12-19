"""Lab 08: decide from what the dispatch team could see at the cutoff."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Parcel:
    key: str
    due_minute: int
    arrival_order: int


@dataclass(frozen=True)
class Report:
    key: str
    event_minute: int
    received_minute: int
    sequence: int
    status: str


PARCELS = (
    Parcel("A", 75, 1),
    Parcel("B", 65, 2),
    Parcel("C", 75, 3),
    Parcel("D", 80, 4),
)
REPORTS = (
    Report("A", 52, 54, 1, "blocked"),
    Report("B", 50, 51, 2, "ready"),
    Report("C", 60, 60, 3, "blocked"),
    Report("A", 61, 61, 4, "ready"),
)
LATE_B = Report("B", 58, 68, 5, "blocked")
CUTOFF = 60


def decision_snapshot(
    parcels, reports, cutoff, *, omit_receipt_check=False
):
    """Return statuses by key; None means no admissible report.

    The optional switch deliberately models a broken rule for this lab.
    An event and receipt at the cutoff are both observable.
    """
    parcels, reports = tuple(parcels), tuple(reports)
    by_key = {p.key: None for p in parcels}
    if len(by_key) != len(parcels):
        raise ValueError("parcel keys must be unique")
    newest = {}
    seen_sequences = set()
    for report in reports:
        if report.key not in by_key:
            raise ValueError("report has an unknown parcel key")
        if report.status not in {"ready", "blocked"}:
            raise ValueError("unrecognised status")
        if report.event_minute > report.received_minute:
            raise ValueError("receipt cannot precede the event")
        if report.sequence in seen_sequences:
            raise ValueError("report sequence must be unique")
        seen_sequences.add(report.sequence)
        if report.event_minute > cutoff:
            continue
        if not omit_receipt_check and report.received_minute > cutoff:
            continue
        # Newest event wins; break ties by receipt, then sequence.
        order = (report.event_minute, report.received_minute, report.sequence)
        if report.key not in newest or order > newest[report.key]:
            newest[report.key] = order
            by_key[report.key] = report.status
    return by_key


def review_queue(parcels, statuses, capacity):
    """Return (review now, defer, unknown); none can dispatch stock."""
    parcels = tuple(parcels)
    if type(capacity) is not int or capacity < 0:
        raise ValueError("capacity must be a non-negative integer")
    keys = {p.key for p in parcels}
    if len(keys) != len(parcels) or set(statuses) != keys:
        raise ValueError("statuses must cover exactly the known parcels")
    if set(statuses.values()) - {"ready", "blocked", None}:
        raise ValueError("unrecognised status")
    ordered = sorted(parcels, key=lambda p: (p.due_minute, p.arrival_order, p.key))
    blocked = tuple(p.key for p in ordered if statuses[p.key] == "blocked")
    unknown = tuple(p.key for p in ordered if statuses[p.key] is None)
    return blocked[:capacity], blocked[capacity:], unknown


def dispatch_review(parcels, reports, cutoff, capacity, *, omit_receipt_check=False):
    """Read-only list; decision to dispatch is outside the exercise."""
    parcels = tuple(parcels)
    state = decision_snapshot(
        parcels, reports, cutoff, omit_receipt_check=omit_receipt_check
    )
    return review_queue(parcels, state, capacity)


if __name__ == "__main__":
    base = dispatch_review(PARCELS, REPORTS, CUTOFF, 1)
    late = REPORTS + (LATE_B,)
    valid = dispatch_review(PARCELS, late, CUTOFF, 1)
    invalid = dispatch_review(PARCELS, late, CUTOFF, 1, omit_receipt_check=True)
    assert base == valid == (("A",), ("C",), ("D",))
    assert invalid == (("B",), ("A", "C"), ("D",))
    print("Known at cutoff:", valid)
    print("Broken retrospective replay:", invalid)

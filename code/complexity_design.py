"""Reconcile a parcel manifest against a synthetic carrier scan ledger."""

from timeit import repeat
from statistics import median


def missing_by_scan(manifest, scans):
    """Return unconfirmed keys and comparison count."""
    missing = []
    comparisons = 0
    for parcel in manifest:
        for scanned in scans:
            comparisons += 1
            if parcel == scanned:
                break
        else:
            # No break occurred: the parcel was not found.
            missing.append(parcel)
    return missing, comparisons


def make_scan_index(scans):
    # Duplicate observations add no new parcel key.
    return set(scans)


def missing_with_index(manifest, index):
    """Keep manifest order and leave inputs unchanged."""
    missing = []
    for parcel in manifest:
        if parcel not in index:
            missing.append(parcel)
    return missing


def timed_ms(call, *, repetitions=5, number=5):
    """Median milliseconds per call, not an end-to-end latency estimate."""
    samples = repeat(call, repeat=repetitions, number=number)
    return 1000 * median(samples) / number


def missing_by_scan_unmetered(manifest, scans):
    """Same scan procedure without a comparison counter."""
    missing = []
    for parcel in manifest:
        for scanned in scans:
            if parcel == scanned:
                break
        else:
            missing.append(parcel)
    return missing


def check_examples():
    manifest = ("P01", "P04", "P02", "P06", "P03")
    scans = ("P04", "P08", "P04", "P01", "P03", "P08")
    index = make_scan_index(scans)
    assert len(index) == 4
    assert missing_by_scan(manifest, scans) == (["P02", "P06"], 22)
    assert missing_with_index(manifest, index) == ["P02", "P06"]
    for m, s, expected, comparisons in (
        ((), scans, [], 0),
        (("P01", "P02"), (), ["P01", "P02"], 0),
        (("P01", "P02"), ("P03", "P03"), ["P01", "P02"], 4),
        (("P02", "P01"), ("P01", "P02", "P01"), [], 3),
    ):
        assert missing_by_scan(m, s) == (expected, comparisons)
        assert missing_by_scan_unmetered(m, s) == expected
        assert missing_with_index(m, make_scan_index(s)) == expected


def benchmark_both(parcels=400, events=800):
    # Disjoint identifiers make every scan search reach the end.
    manifest = tuple(f"M{i:05d}" for i in range(parcels))
    scans = tuple(f"S{i:05d}" for i in range(events))
    index = make_scan_index(scans)
    assert missing_by_scan(manifest, scans) == (list(manifest), parcels * events)
    assert missing_with_index(manifest, index) == list(manifest)

    def build_and_query():
        return missing_with_index(manifest, make_scan_index(scans))

    return {
        "scan without counter": timed_ms(
            lambda: missing_by_scan_unmetered(manifest, scans)
        ),
        "index build": timed_ms(lambda: make_scan_index(scans)),
        "query against built index": timed_ms(
            lambda: missing_with_index(manifest, index)
        ),
        "build and query": timed_ms(build_and_query),
    }


if __name__ == "__main__":
    check_examples()
    print("Hand trace and boundary checks passed.")
    for operation, milliseconds in benchmark_both().items():
        print(f"{operation}: {milliseconds:.3f} ms/call")

"""One fixed reporting window at two imaginary museum doors."""

KEYS = {(door, minute) for door in "AB" for minute in (4, 9)}


def range_and_flag(counts, limit=12):
    low = sum(counts.values())
    high = low + 5 * (len(KEYS) - len(counts))
    if low >= limit:
        return low, high, "yes"
    if high < limit:
        return low, high, "no"
    return low, high, "pending"


def window(rows):
    progress = {"A": 0, "B": 0}
    counts, conflict = {}, set()
    for receipt, door, minute, value in rows:
        key = door, minute
        if value == "mark":
            progress[door] = max(progress[door], minute)
        elif key not in KEYS or type(value) is not int or not 0 <= value <= 5:
            yield receipt, "invalid", key
            continue
        elif min(progress.values()) >= 12:
            yield receipt, "archive", key
            continue
        elif key in conflict or counts.get(key) == value:
            continue
        elif key in counts:
            del counts[key]
            conflict.add(key)
        else:
            counts[key] = value
        mark = min(progress.values())
        if mark >= 10:
            phase = "final" if mark >= 12 else "open"
            yield receipt, phase, range_and_flag(counts)


def revisions(rows):
    previous, version = None, 0
    for received, phase, result in window(rows):
        if phase in ("invalid", "archive"):
            continue
        if (phase, result) != previous:
            version += 1
            previous = phase, result
            yield version, received, phase, result


def review(demand, service=2, places=3):
    waiting = 0
    for arrivals in demand:
        total = waiting + arrivals
        served = min(total, service)
        waiting = min(places, total - served)
        missed = total - served - waiting
        yield served, waiting, missed


ROWS = [(5, "A", 4, 4), (6, "B", 4, 3), (10, "A", 10, "mark"),
        (11, "B", 10, "mark"), (12, "A", 9, 5), (13, "A", 9, 5),
        (14, "A", 12, "mark"), (15, "B", 12, "mark"), (16, "B", 9, 2)]


if __name__ == "__main__":
    print(list(revisions(ROWS)))
    print(list(review([4, 3, 5, 0, 0])))

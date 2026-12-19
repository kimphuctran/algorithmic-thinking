"""Synthetic digitisation example; runnable with standard Python 3.9+."""

from typing import NamedTuple


class Page(NamedTuple):
    name: str
    words: int  # Uncertain words in the fixed 100-word region.
    gaps: int   # Gap warnings among ten predefined boundaries.


def fit(labelled_pages):
    # Keep one tally for each label.
    totals = {False: [0, 0, 0], True: [0, 0, 0]}
    for page, needs_correction in labelled_pages:
        counts = totals[needs_correction]
        counts[0] += 1
        counts[1] += page.words
        counts[2] += page.gaps
    centres = {}
    for label, (n, sum_words, sum_gaps) in totals.items():
        if n == 0:
            raise ValueError("Training needs both labels")
        centres[label] = (sum_words / n, sum_gaps / n)
    return centres


def distance(page, centre):
    words, gaps = centre
    return abs(page.words - words) + abs(page.gaps - gaps)


def model_score(page, centres):
    to_clear = distance(page, centres[False])
    to_correction = distance(page, centres[True])
    return to_clear - to_correction


def baseline_score(page):
    return page.words


def queue(pages, score, threshold, capacity):
    if capacity < 0:
        raise ValueError("Negative review capacity")
    eligible = []
    for position, page in enumerate(pages):
        value = score(page)
        if value >= threshold:  # Include equality.
            eligible.append((-value, position, page.name))
    # Highest score first, then earliest arrival.
    eligible.sort()
    return [name for _, _, name in eligible[:capacity]]


def review_cost(reviewed, gold):
    # Only called with independently assigned, complete review labels.
    chosen = set(reviewed)
    missed = sum(needed and name not in chosen for name, needed in gold.items())
    return len(reviewed) + 3 * missed


def labels_for(later_pages):
    return {page.name: need for page, need in later_pages}


def report_flags(pages, score, threshold, gold):
    flagged = {page.name for page in pages if score(page) >= threshold}
    needed = {name for name, label in gold.items() if label}
    return len(flagged & needed), len(flagged - needed), len(needed - flagged)


TRAIN = [
    (Page("A1", 8, 2), True),
    (Page("A2", 4, 8), True),
    (Page("A3", 6, 8), True),
    (Page("A4", 1, 1), False),
    (Page("A5", 7, 1), False),
    (Page("A6", 1, 4), False),
]
VALIDATION = [
    (Page("V1", 4, 7), True),
    (Page("V2", 8, 1), False),
    (Page("V3", 4, 5), False),
    (Page("V4", 3, 6), True),
]
TEST = [
    (Page("T1", 2, 7), True),
    (Page("T2", 7, 2), False),
    (Page("T3", 5, 7), False),
    (Page("T4", 5, 6), True),
    (Page("T5", 6, 6), True),
]


def fit_and_select(training, validation):
    centres = fit(training)
    validation_pages = [page for page, _ in validation]
    validation_gold = labels_for(validation)

    def score(page):
        return model_score(page, centres)

    candidates = []
    for threshold in (1, 3):
        names = queue(validation_pages, score, threshold, capacity=2)
        cost = review_cost(names, validation_gold)
        # If costs tie, choose the higher threshold, as agreed in advance.
        candidates.append((cost, -threshold))
    best_cost, negative_threshold = min(candidates)
    return centres, -negative_threshold, best_cost


def run_checks():
    centres, threshold, validation_cost = fit_and_select(TRAIN, VALIDATION)
    assert centres == {False: (3, 2), True: (6, 6)}
    assert (threshold, validation_cost) == (3, 4)

    def score(page):
        return model_score(page, centres)

    test_pages = [page for page, _ in TEST]
    test_gold = labels_for(TEST)
    assert [score(page) for page in test_pages] == [1, -1, 5, 5, 7]
    assert queue([], score, threshold, 2) == []
    assert queue(test_pages, score, threshold, 0) == []
    assert queue([Page("boundary", 4, 7)], score, threshold, 2) == ["boundary"]
    assert queue(test_pages, baseline_score, 6, 2) == ["T2", "T5"]
    assert queue(test_pages, score, threshold, 2) == ["T5", "T3"]
    assert queue(test_pages, score, threshold, 3) == ["T5", "T3", "T4"]
    assert report_flags(test_pages, baseline_score, 6, test_gold) == (1, 1, 2)
    assert report_flags(test_pages, score, threshold, test_gold) == (2, 1, 1)
    assert review_cost(["T2", "T5"], test_gold) == 8
    assert review_cost(["T5", "T3"], test_gold) == 8
    assert review_cost(["T5", "T3", "T4"], test_gold) == 6

    for action in (lambda: fit(TRAIN[:3]), lambda: queue([], score, 3, -1)):
        try:
            action()
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid input was accepted")


if __name__ == "__main__":
    run_checks()
    print("Digitisation example: training, queue and test checks passed.")

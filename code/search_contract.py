def linear_search(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1



def first_binary_search(values, target):
    """Find the first match in sorted data, or return -1."""
    lo, hi = 0, len(values)
    while lo < hi:
        middle = (lo + hi) // 2
        # Discard only keys known to be smaller.
        if values[middle] < target:
            lo = middle + 1
        else:
            hi = middle
    # The insertion point may hold a larger key.
    if lo < len(values) and values[lo] == target:
        return lo
    return -1


if __name__ == "__main__":
    assert linear_search([9, 2, 4], 9) == 0
    for values in ([], [4], [4, 4, 9], [2, 5, 8, 11, 14, 18, 21, 27, 31]):
        for target in range(34):
            assert first_binary_search(values, target) == linear_search(
                values, target
            )

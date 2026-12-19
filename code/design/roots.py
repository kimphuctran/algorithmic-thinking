"""Integer bisection. No floating-point operation is used."""


def root_digits(n, places):
    """Return truncated and rounded scaled roots."""
    if n < 0 or places < 0:
        raise ValueError("use non-negative integers")
    target = n * 10**(2 * places)
    low, high = 0, target + 1
    while high - low > 1:
        mid = (low + high) // 2
        if mid * mid <= target:
            low = mid
        else:
            high = mid
    up = 4 * target >= (2 * low + 1)**2
    return low, low + int(up)


if __name__ == "__main__":
    for n in (0, 2, 4, 5):
        print(n, root_digits(n, 4))

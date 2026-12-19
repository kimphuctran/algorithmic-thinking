def first_low_run(readings, limit=3, duration=3):
    if type(duration) is not int or duration < 1:
        raise ValueError("duration must be a positive integer")
    run = 0
    for minute, power in enumerate(readings):
        # None is not a zero reading; it interrupts the run.
        if power is not None and power < limit:
            run += 1
            if run == duration:
                return minute - duration + 1
        else:
            run = 0
    return None


if __name__ == "__main__":
    assert first_low_run([8, 2, 1, None, 0, 1, 2, 7]) == 4
    assert first_low_run([8, 2, 1, 0, 0, 1, 2, 7]) == 1
    assert first_low_run([0, 3, 0, 2]) is None  # 3 is not low.
    assert first_low_run([0, 0, 0]) == 0
    assert first_low_run([]) is None
    assert first_low_run([0], duration=1) == 0
    for invalid in (True, False, 0):
        try:
            first_low_run([0], duration=invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid duration was accepted")

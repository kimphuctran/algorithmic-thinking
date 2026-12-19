"""Reference implementations for the data-structure chapter (stdlib only)."""


def energy_by_zone(rows):
    """Sum watt-hours once per validated event."""
    seen = {}
    totals = {}
    for event_id, zone, wh in rows:
        if not isinstance(event_id, str) or not event_id:
            raise ValueError("a non-empty event ID is required")
        if not isinstance(zone, str) or not zone:
            raise ValueError("a non-empty zone is required")
        if type(wh) is not int or wh < 0:
            raise ValueError("invalid watt-hours")

        payload = (zone, wh)
        if event_id in seen:
            # Ignore a repeat only if its payload agrees.
            if seen[event_id] != payload:
                raise ValueError(f"conflicting event {event_id}")
            continue

        seen[event_id] = payload
        totals[zone] = totals.get(zone, 0) + wh
    return totals


from heapq import heappop, heappush


def dispatch(events):
    """Return ticket IDs (or None) for the service events, in order.

    Input tuples are ('add', ID, severity) or ('serve',).
    Larger severity wins; ties go to the earlier accepted arrival.
    """
    waiting = []
    live_ids = set()
    next_arrival = 0
    served = []

    for event in events:
        if event == ("serve",):
            if not waiting:
                served.append(None)
                continue
            _, _, ticket = heappop(waiting)
            live_ids.remove(ticket)
            served.append(ticket)
        elif len(event) == 3 and event[0] == "add":
            _, ticket, severity = event
            if not isinstance(ticket, str) or not ticket:
                raise ValueError("a non-empty ticket ID is required")
            if type(severity) is not int or severity < 0:
                raise ValueError("invalid severity")
            if ticket in live_ids:
                raise ValueError(f"ticket already waiting: {ticket}")
            # heapq puts the smallest key first; negate severity.
            heappush(waiting, (-severity, next_arrival, ticket))
            live_ids.add(ticket)
            next_arrival += 1
        else:
            raise ValueError(f"unrecognised event: {event!r}")
    return served


def _expects_error(action, fragment):
    try:
        action()
    except ValueError as exc:
        assert fragment in str(exc), str(exc)
    else:
        raise AssertionError("expected the input to be rejected")


def _self_test():
    readings = [
        ("E17", "West", 40), ("E18", "East", 30),
        ("E17", "West", 40), ("E19", "West", 20),
    ]
    assert energy_by_zone(readings) == {"West": 60, "East": 30}
    assert energy_by_zone(reversed(readings)) == energy_by_zone(readings)
    assert energy_by_zone([]) == {}
    assert energy_by_zone([("E1", "North", 0)]) == {"North": 0}
    _expects_error(lambda: energy_by_zone([("E1", "North", -1)]),
                   "watt-hours")
    _expects_error(lambda: energy_by_zone([*readings, ("E17", "East", 40)]),
                   "conflicting event E17")

    events = [
        ("add", "R9", 1), ("add", "R2", 3), ("add", "R7", 3),
        ("serve",), ("add", "R3", 4), ("serve",), ("serve",),
        ("serve",), ("serve",),
    ]
    assert dispatch(events) == ["R2", "R3", "R7", "R9", None]
    assert dispatch([]) == []
    assert dispatch([("serve",)]) == [None]
    assert dispatch([("add", "Z", 2), ("add", "A", 2),
                     ("serve",), ("serve",)]) == ["Z", "A"]
    assert dispatch([("add", "Z", 0), ("serve",),
                     ("add", "Z", 0), ("serve",)]) == ["Z", "Z"]
    _expects_error(lambda: dispatch([("add", "R3", 4), ("add", "R3", 4)]),
                   "already waiting")
    _expects_error(lambda: dispatch([("add", "R3", -1)]), "severity")


if __name__ == "__main__":
    _self_test()
    print("Energy and dispatch checks passed.")

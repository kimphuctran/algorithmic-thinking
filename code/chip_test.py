"""Two plants make chips for cars and aircraft in this fictional case.
One tester is available until shift handover. Schedule only whole test batches.
Priority points rank schedules. They provide no test results or shipment approval.

Predict a plan first. Try --at 6 --pick A E, then --at 6 --compare.
Each replay begins with an idle tester. No work carries over between replays.
"""

import argparse
from itertools import combinations
from typing import NamedTuple

HANDOVER = 18
SETUP = 2
PROGRAMS = {"Auto", "Avionics"}


class Job(NamedTuple):
    id: str
    received: int
    program: str | None
    minutes: int
    points: int


JOBS = (
    Job("A", 1, "Auto", 6, 9),
    Job("B", 3, "Avionics", 4, 8),
    Job("C", 4, "Avionics", 5, 10),
    Job("D", 5, None, 2, 6),
    Job("E", 6, "Auto", 4, 8),
    Job("F", 7, "Avionics", 2, 10),
)


def snapshot(at, jobs=JOBS):
    visible = sorted((j for j in jobs if j.received <= at),
                     key=lambda j: (j.received, j.id))
    ready = [j for j in visible if j.program in PROGRAMS]
    held = [j.id for j in visible if j.program not in PROGRAMS]
    return ready, held


def minutes(plan):
    """Group batches by test program to pay for each setup once."""
    return sum(j.minutes for j in plan) + SETUP * len({j.program for j in plan})


def points(plan):
    return sum(j.points for j in plan)


def choose(ids, ready, budget):
    by_id = {j.id: j for j in ready}
    if len(set(ids)) != len(ids):
        raise ValueError("Choose each batch at most once.")
    if not set(ids) <= by_id.keys():
        raise ValueError("Use only eligible IDs from this snapshot.")
    plan = [by_id[i] for i in ids]
    if minutes(plan) > budget:
        raise ValueError(f"This plan needs {minutes(plan)} minutes. Only {budget} remain.")
    return plan


def greedy(ready, budget):
    plan = []
    for job in ready:  # snapshot orders these by receipt minute, then ID
        if minutes(plan + [job]) <= budget:
            plan.append(job)
    return plan


def exact(ready, budget):
    """Try every subset, including the empty plan. Use only for small queues."""
    def rank(plan):
        return -points(plan), minutes(plan), sorted(j.id for j in plan)

    feasible = (plan for n in range(len(ready) + 1)
                for plan in combinations(ready, n) if minutes(plan) <= budget)
    return min(feasible, key=rank)


def report(label, plan, ready, at):
    groups = {}
    for job in sorted(plan):
        groups.setdefault(job.program, []).append(job.id)
    blocks = [f"{program} setup → {' → '.join(ids)}" for program, ids in groups.items()]
    deferred = [j.id for j in ready if j not in plan]
    print(f"\n{label} · {minutes(plan)} minutes · {points(plan)} points · finish at minute {at + minutes(plan)}")
    print("Test order  ", " → ".join(blocks) or "Idle")
    print("Deferred    ", " ".join(deferred) or "None")


def main():
    parser = argparse.ArgumentParser(description="Schedule chip test batches before shift handover.")
    parser.add_argument("--at", type=int, choices=[6, 7], default=6)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--pick", nargs="+", type=str.upper, metavar="ID", help="score your plan")
    action.add_argument("--compare", action="store_true", help="compare receipt order with exhaustive search")
    args = parser.parse_args()
    budget = HANDOVER - args.at
    ready, held = snapshot(args.at)
    print(f"Shared test lab · minute {args.at} · handover at {HANDOVER} · {budget} minutes left")
    print(f"Allow {SETUP} extra minutes per distinct test program. Priority points rank schedules only.")
    print("Batch        Received   Program    Test min   Priority")
    for j in ready:
        print(f"{j.id:<12} {j.received:>8}   {j.program:<8} {j.minutes:>9} {j.points:>10}")
    print("Held for program confirmation   ", " ".join(held) or "None")
    if args.compare:
        report("Receipt order", greedy(ready, budget), ready, args.at)
        report("Best feasible plan", exact(ready, budget), ready, args.at)
    elif args.pick:
        try:
            plan = choose(args.pick, ready, budget)
        except ValueError as exc:
            parser.error(str(exc))
        report("Your plan", plan, ready, args.at)
    else:
        print("Which batches would you test? Try --pick A E, then use --compare to check.")


if __name__ == "__main__":
    main()

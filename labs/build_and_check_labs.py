"""Generate nine labs and check all ten. Lab 08 is maintained separately."""

import argparse
import json
from pathlib import Path
from textwrap import dedent


def clean(t):
    return dedent(t).strip() + "\n"


def markdown(t):
    return {"cell_type": "markdown", "metadata": {}, "source": clean(t).splitlines(True)}


def code(t):
    return {
        "cell_type": "code",
        "metadata": {},
        "source": clean(t).splitlines(True),
        "execution_count": None,
        "outputs": [],
    }


LAB_QUESTIONS = {
    "1": [
        "What is the denominator of the rate? How will you show how much of the order list was inspected?",
        "Predict the rate for A and B. Add C. Which counts change? Compare your calculation with a method that gives each order one vote.",
        "If C is the only order, which claim about damage must wait? What can you still say about inspection?"
    ],
    "2": [
        "Which conditions must hold even for an urgent ticket?",
        "Predict the result for B. Change only its readiness. Compare both outcomes with the proposal that puts urgency outside the brackets.",
        "If two rows disagree about approval for one ticket, which entry needs checking before you rely on the list?"
    ],
    "3": [
        "Are we trying to complete more jobs or earn more points? May two jobs touch at an endpoint?",
        "Predict a schedule for each objective. Change the benefit of C until A and B together tie it. Compare the returned names as well as the score.",
        "If two schedules tie and the rule says nothing about ties, which claim about a unique winner would you withhold?"
    ],
    "4": [
        "Does each request deserve an answer, even when the same name occurs twice?",
        "Trace D, A, E, A in order. Predict which output position disappears if the proposed routine removes repeated requests.",
        "If the output lengths agree only on lists without repeats, what must you establish before comparing speed?"
    ],
    "5": [
        "At minute 8, which clock tells you whether a verified label is available?",
        "Change only the label for the event at minute 3, received at minute 12. Predict the effect on the earlier fitted threshold and check your prediction.",
        "If receipt times disappear from the export, what evidence would let you trust a reconstruction of the earlier fit?"
    ],
    "6": [
        "Are you counting flagged items or completed reviews? Where will you record the other flagged items?",
        "Predict which item enters when a third place opens. Compare the two confusion tables before and after the change.",
        "If the file contains only flag counts, which claim about actual review performance lacks support?"
    ],
    "7": [
        "Which changes can the applicant make? Which contribution is controlled elsewhere?",
        "Predict the score after completing one task. Compare the cheapest plan with one that also permits editing the external hold.",
        "If the cheaper plan depends on that edit, what independent confirmation would be needed before recommending it?"
    ],
    "8": [
        "At minute 60, which reports may the team use? What should an empty report history mean?",
        "Predict the three lists at minute 60. Add the event at minute 58 received at minute 68. Compare the replay at both cutoffs.",
        "If the late receipt changes the earlier queue, which recommendation should wait? Name the two fields you would inspect first."
    ],
    "9": [
        "In each domain, what makes a record eligible for review? What makes an eligible record mandatory?",
        "Remove I2 and leave one place. Predict the first item under the stated rule and under a rule that uses score alone.",
        "If verification is unknown, which record needs a check? Which other records can you still rank?"
    ],
    "10": [
        "What does a pair of consecutive breaches trigger? Who may authorise a restart?",
        "Predict the first escalation from the four windows. Compare that result with a calculation that treats all ten labels as available in each window.",
        "If the final window recovers, which action must still wait? What would you ask the person responsible for the service?"
    ]
}


def questions(number):
    decide, trace, stop = LAB_QUESTIONS[str(number)]
    return markdown(f"""## Three questions to keep beside your work

Use the example in Part A. Write the prediction before running the code.
Return to the last question when you have tested the proposal.

1. DECIDE. {decide}
2. TRACE. {trace}
3. STOP. {stop}

Three short answers on your working sheet are enough. Keep your first
prediction visible if you change your mind.""")


def lab(number, title, contract, baseline, bug, audit, sources):
    base_setup, base_tests, broken, audit_check = sources
    return [
        markdown(f"""# Lab {number:02d} · {title}

Synthetic data throughout. Use Python 3.10 or newer. No packages, external data,
accounts or network calls are required. Work through the sections in order.

Keep the environment separate from real operations. Do not
share identifying records, private logs or credentials. Record your expected
result before consulting a proposed solution. The matching numbered card in
the book's offline-audit appendix or `replay_cards.json` is an optional
common written proposal, not a dependency for running this notebook.

{contract}

Submit the hand trace, actual outputs, one boundary check, and a short
audit distinguishing what you verified from what remains outside the contract.
A peer's written proposal or the supplied replay is sufficient for Part C."""),
        markdown(f"""## A. Hand-verified baseline

{baseline} Do the calculation before running the cells."""),
        questions(number),
        code(base_setup),
        code(base_tests),
        markdown(f"""## B. Introduce and diagnose a controlled fault

{bug} Predict the incorrect output before running the next cell.
The assertion records that the broken rule disagrees with the independently
established contract. Passing it does not endorse the broken rule."""),
        code(broken),
        markdown(f"""## C. Bounded assistant or written replay

{audit}

For TRACE, retain your own expected result before assistance, record the
precise request and proposal, then check and explain your decision. If a claim
cannot yet be verified, suspend its use, test a discriminating case,
open the governing contract or reference, and record the disposition.
The transfer cell supplies one comparison without an assistant. Add an
independent test of your own, and name one assumption that these examples do
not establish."""),
        code(audit_check),
        markdown("""## Finish

State who could authorise any action downstream of this calculation. Report
the exact observed result rather than simply writing “the test passed”."""),
    ]


LABS = {
    1: (
        "Define the decision before the denominator",
        "Report damaged units per inspected unit. Show order counts separately. "
        "No inspected units means an undefined rate, not zero damage.",
        "Order A has one inspected unit, which is damaged. Order B has nine "
        "inspected units and no damage. Order C has not been inspected. "
        "Write both a damage rate and its coverage counts.",
        "The faulty dashboard gives each inspected order one vote. Compare its "
        "claim with yours and explain why an order and a unit are different objects.",
        "Replay: “The two dashboards must agree because they use the same rows.” "
        "Ask an assistant, or a peer, to restate the unit of analysis and propose "
        "one case on which that claim fails. Request no code. The transfer uses "
        "equal denominators to show how the defect can remain hidden.",
        (
            '''
            from fractions import Fraction

            orders = [("A", 1, 1), ("B", 9, 0), ("C", 0, 0)]

            def unit_report(rows):
                inspected = damaged = inspected_orders = 0
                for _, n, d in rows:
                    if not 0 <= d <= n:
                        raise ValueError("damage count outside inspected count")
                    inspected += n
                    damaged += d
                    inspected_orders += int(n > 0)
                rate = Fraction(damaged, inspected) if inspected else None
                return rate, inspected, damaged, inspected_orders, len(rows)
            ''',
            '''
            original = unit_report(orders)
            assert original == (Fraction(1, 10), 10, 1, 2, 3)
            assert unit_report([("C", 0, 0)]) == (None, 0, 0, 0, 1)
            print("rate, inspected units, damaged units, inspected orders, all orders:", original)
            ''',
            '''
            def equal_order_rate(rows):
                rates = [Fraction(d, n) for _, n, d in rows if n]
                return sum(rates) / len(rates) if rates else None

            faulty = equal_order_rate(orders)
            assert faulty == Fraction(1, 2)
            assert faulty != original[0]
            print("equal-order claim:", faulty, "| one-unit rate:", original[0])
            ''',
            '''
            balanced = [("A", 5, 1), ("B", 5, 0)]
            assert equal_order_rate(balanced) == unit_report(balanced)[0] == Fraction(1, 10)
            print("Agreement on the balanced fixture does not verify the denominator.")
            ''',
        ),
    ),
    2: (
        "Translate a contract into authorised logic",
        "Build an advisory list of records that are ready and approved, and are "
        "either due or urgent. IDs are unique. The list does not initiate work.",
        "Trace A (ready, approved, due, not urgent), B (not ready, not approved, "
        "not due, urgent), C (ready, approved, not due, urgent), and D "
        "(ready, approved, not due, not urgent). Express the rule in Boolean logic.",
        "An apparently natural shorthand places urgency outside the approval "
        "clause. Determine which row falsifies it. Explain why testing only A misses it.",
        "Replay: “Urgency should always win, so use OR urgent at the end.” Ask "
        "for a restatement with parentheses and one rejected example. Do not "
        "permit a change to the approval rule. The transfer checks duplicate IDs.",
        (
            '''
            from dataclasses import dataclass

            @dataclass(frozen=True)
            class Ticket:
                key: str
                ready: bool
                approved: bool
                due: bool
                urgent: bool

            tickets = (
                Ticket("A", True, True, True, False),
                Ticket("B", False, False, False, True),
                Ticket("C", True, True, False, True),
                Ticket("D", True, True, False, False),
            )

            def index_tickets(rows):
                index = {}
                for t in rows:
                    if t.key in index:
                        raise ValueError("duplicate record key")
                    index[t.key] = t
                return index

            def eligible(t):
                return t.ready and t.approved and (t.due or t.urgent)

            def proposals(rows, rule=eligible):
                return tuple(t.key for t in index_tickets(rows).values() if rule(t))
            ''',
            '''
            assert proposals(tickets) == ("A", "C")
            assert proposals(()) == ()
            print("Eligible:", proposals(tickets))
            ''',
            '''
            def faulty_rule(t):
                return (t.ready and t.approved and t.due) or t.urgent

            assert faulty_rule(tickets[0]) == eligible(tickets[0])
            assert proposals(tickets, faulty_rule) == ("A", "B", "C")
            print("Incorrect extra recommendation: B.")
            ''',
            '''
            try:
                proposals(tickets + (Ticket("B", True, True, True, False),))
            except ValueError as fault:
                assert str(fault) == "duplicate record key"
            else:
                raise AssertionError("Conflicting record IDs were silently combined")
            ''',
        ),
    ),
    3: (
        "When the objective changes, reassess the algorithm",
        "Select non-overlapping activities to maximise total benefit. Touching "
        "endpoints do not overlap. Ties use the lexicographically smallest sorted IDs.",
        "Inspect A [0,2) benefit 2, B [2,4) benefit 2, and C [0,4) benefit 9. "
        "List feasible sets, then choose by benefit and by cardinality.",
        "Use earliest finish order with a standard feasible insertion rule. "
        "Check what it achieves, then test the claim that it also maximises benefit.",
        "Replay: “Earlier finish is always better, therefore total benefit is "
        "maximised.” Ask for the smallest falsifying instance and the assumptions "
        "that an exchange argument would actually require. Try a touching-endpoint "
        "case with equal benefit before accepting any replacement procedure.",
        (
            '''
            from itertools import combinations

            jobs = (("A", 0, 2, 2), ("B", 2, 4, 2), ("C", 0, 4, 9))

            def compatible(group):
                ordered = sorted(group, key=lambda j: j[1])
                return all(a[2] <= b[1] for a, b in zip(ordered, ordered[1:]))

            def inspect_small_instance(rows):
                groups = (
                    group for n in range(len(rows) + 1)
                    for group in combinations(rows, n)
                )
                return sorted(
                    (tuple(sorted(j[0] for j in group)), sum(j[3] for j in group))
                    for group in groups if compatible(group)
                )

            def exact_benefit(rows):
                return min(inspect_small_instance(rows), key=lambda g: (-g[1], g[0]))
            ''',
            '''
            assert inspect_small_instance(jobs) == [
                ((), 0), (("A",), 2), (("A", "B"), 4), (("B",), 2), (("C",), 9)
            ]
            assert exact_benefit(jobs) == (("C",), 9)
            assert exact_benefit(()) == ((), 0)
            print("Feasible sets by identifier:", inspect_small_instance(jobs))
            ''',
            '''
            def earliest_finish(rows):
                chosen, end = [], float("-inf")
                for job in sorted(rows, key=lambda j: (j[2], j[1], j[0])):
                    if job[1] >= end:
                        chosen.append(job)
                        end = job[2]
                return tuple(j[0] for j in chosen), sum(j[3] for j in chosen)

            assert earliest_finish(jobs) == (("A", "B"), 4)
            assert earliest_finish(jobs)[1] < exact_benefit(jobs)[1]
            print("Cardinality-favouring procedure:", earliest_finish(jobs))
            ''',
            '''
            tied = (("A", 0, 2, 5), ("B", 2, 4, 4), ("C", 0, 4, 9))
            assert exact_benefit(tied) == (("A", "B"), 9)
            assert earliest_finish(tied) == exact_benefit(tied)
            print("A tie can make the two procedures agree without proving equivalence.")
            ''',
        ),
    ),
    4: (
        "Count work without changing the semantics",
        "For every requested identifier, return whether it occurs in the snapshot, "
        "preserving query order and multiplicity. Report direct equality tests in "
        "the scan separately from abstract insertions and lookups in the indexed method.",
        "Trace snapshot [A,B,C,D] and queries [D,A,E,A]. Count the equality checks "
        "until the first matching entry or exhaustion. Predict the index build and lookup counts.",
        "An optimisation discards duplicate queries. Explain why a matching number "
        "of distinct keys does not verify the per-query sequence contract.",
        "Replay: “The set version is twice as fast because 8 is lower than 10.” "
        "Ask which operations each number represents and which machine-level "
        "assumptions or benchmark could justify a runtime comparison.",
        (
            '''
            records = ["A", "B", "C", "D"]
            queries = ["D", "A", "E", "A"]

            def scan(snapshot, requests):
                hits, comparisons = [], 0
                for q in requests:
                    for candidate in snapshot:
                        comparisons += 1
                        if q == candidate:
                            hits.append(True)
                            break
                    else:
                        hits.append(False)
                return hits, comparisons

            def indexed(snapshot, requests):
                index = set(snapshot)
                return [q in index for q in requests], len(snapshot), len(requests)
            ''',
            '''
            truth = [True, True, False, True]
            assert scan(records, queries) == (truth, 10)
            assert indexed(records, queries) == (truth, 4, 4)
            assert indexed([], queries)[0] == [False] * 4
            print("scan equality count:", 10, "| index attempts and lookups:", (4, 4))
            ''',
            '''
            def faulty_unique_requests(snapshot, requests):
                index = set(snapshot)
                return [q in index for q in dict.fromkeys(requests)]

            assert faulty_unique_requests(records, queries) == [True, True, False]
            assert faulty_unique_requests(records, queries) != truth
            ''',
            '''
            for size in (1, 2, 4, 8):
                snapshot = list(range(size))
                absent = list(range(size, 2 * size))
                assert scan(snapshot, absent)[1] == size * size
                assert indexed(snapshot, absent)[1:] == (size, size)
            print("Exact worst-case equality count on the all-absent grid: n² for n queries.")
            ''',
        ),
    ),
    5: (
        "Fit a rule using labels actually available at the freeze",
        "Choose a score threshold from {2,4,6,8} at minute 8. Use only earlier "
        "events whose labels are available by minute 8. Minimise classification errors "
        "and choose the smaller threshold when tied. Later observations are evaluation only.",
        "Rows give (event minute, score, verified binary label, label receipt minute). "
        "Mark the eligible fitting rows, then count errors by threshold. Predict classifications "
        "for the two later rows, whose labels mature after their decision.",
        "The faulty fit uses event time only. Explain why a faithfully recorded "
        "label can still be unavailable for model selection. Which later decision changes?",
        "Replay: “Both missing labels are now in the file, so include them in the "
        "historical fit.” Ask for a decision-as-of test that would disprove this. "
        "The transfer changes one post-freeze label without changing an eligible record.",
        (
            '''
            history = [
                (1, 2, 0, 2), (2, 4, 1, 3), (3, 5, 0, 12),
                (4, 7, 1, 5), (5, 4, 0, 11),
            ]
            later = [(9, 4, 1, 13), (10, 7, 1, 14)]
            freeze = 8
            candidates = [2, 4, 6, 8]

            def predict(score, threshold):
                return int(score >= threshold)

            def errors(rows, threshold):
                return sum(predict(score, threshold) != label for _, score, label, _ in rows)

            def fit(rows, minute, check_receipt=True):
                usable = [
                    row for row in rows
                    if row[0] < minute and (not check_receipt or row[3] <= minute)
                ]
                if not usable:
                    raise ValueError("no matured labels")
                return min(candidates, key=lambda t: (errors(usable, t), t))
            ''',
            '''
            fit_threshold = fit(history + later, freeze)
            assert fit_threshold == 4
            assert errors(later, fit_threshold) == 0
            print("Frozen threshold:", fit_threshold, "| later classification losses:", 0)
            ''',
            '''
            leaked = fit(history + later, freeze, check_receipt=False)
            assert leaked == 6
            assert errors(later, leaked) == 1
            print("Event-only fit threshold:", leaked, "| later classification losses:", 1)
            ''',
            '''
            changed = history[:]
            changed[2] = (3, 5, 1, 12)
            assert fit(changed, freeze) == fit(history, freeze)
            assert fit(history + [(6, 8, 0, 8)], freeze) == 4
            print("A label at receipt minute 8 is usable; a label after minute 8 is not.")
            ''',
        ),
    ),
    6: (
        "Score a model and the review policy separately",
        "Flag scores at least 0.50 and review at most two flagged items, highest "
        "score first with ascending ID on ties. Truth labels are available only for "
        "retrospective evaluation. Use Brier score for probability quality.",
        "Compute the raw and capacity-constrained confusion counts on the five "
        "records in the first cell. Also compare the supplied probability forecasts "
        "to a constant 0.50 forecast using mean squared probability error.",
        "A dashboard reports raw recall as the fraction of positives actually reviewed. "
        "Calculate the achieved review recall and explain the distinction.",
        "Replay: “The model flags two positives, so two positives were reviewed.” "
        "Ask what event the statement counts. Request a test in which a false positive "
        "uses a scarce slot. Check the two calibration bins as a transfer exercise.",
        (
            '''
            from fractions import Fraction as F

            data = [
                ("A", F(90, 100), 0), ("B", F(80, 100), 1),
                ("C", F(65, 100), 1), ("D", F(20, 100), 0),
                ("E", F(10, 100), 1),
            ]

            def selected(rows, threshold, capacity=None):
                flags = sorted((r for r in rows if r[1] >= threshold), key=lambda r: (-r[1], r[0]))
                return {r[0] for r in flags[:capacity]}

            def validate_labels(rows):
                for _, _, y in rows:
                    if type(y) is not int or y not in (0, 1):
                        raise ValueError("use integer labels 0 or 1")

            def counts(rows, chosen):
                validate_labels(rows)
                tp = sum(k in chosen and truth == 1 for k, _, truth in rows)
                fp = len(chosen) - tp
                fn = sum(k not in chosen and truth == 1 for k, _, truth in rows)
                return tp, fp, fn, len(rows) - tp - fp - fn

            def brier(rows):
                validate_labels(rows)
                return sum((p-y)**2 for _, p, y in rows) / len(rows)
            ''',
            '''
            raw = selected(data, F(1, 2))
            review = selected(data, F(1, 2), 2)
            assert counts(data, raw) == (2, 1, 1, 1)
            assert counts(data, review) == (1, 1, 2, 1)
            assert brier(data) == F(729, 2000)
            assert brier([(k, F(1, 2), y) for k, _, y in data]) == F(1, 4)
            print("raw:", counts(data, raw), "| reviewed:", counts(data, review))
            ''',
            '''
            raw_recall, actual_review_recall = F(2, 3), F(1, 3)
            assert raw_recall != actual_review_recall
            assert "A" in review and "C" not in review
            print("False positive A used a slot; positive C was deferred.")
            ''',
            '''
            def bin_summary(rows):
                validate_labels(rows)
                return sum(r[1] for r in rows)/len(rows), F(sum(r[2] for r in rows), len(rows))

            low, high = [r for r in data if r[1] < F(1, 2)], [r for r in data if r[1] >= F(1, 2)]
            assert bin_summary(low) == (F(3, 20), F(1, 2))
            assert bin_summary(high) == (F(47, 60), F(2, 3))
            assert selected(data, F(1, 2), 0) == set()
            print("Binned mean prediction, observed rate:", bin_summary(low), bin_summary(high))
            ''',
        ),
    ),
    7: (
        "Explain a score and check whether recourse is feasible",
        "An advisory staffing-request score is 2 × overdue tasks + 3 × missing "
        "documents + 4 × external hold. A score below 7 clears the special review "
        "flag, but does not approve a request. An applicant cannot remove a hold.",
        "Write the contributions for two overdue tasks, one missing document and "
        "one external hold. Predict the score after completing one real task and "
        "after supplying the actual document. May the external hold be edited?",
        "The cheapest mathematical change may violate the action constraints. "
        "Compare the exhaustive answer when changing the hold is incorrectly allowed.",
        "Replay: “The hold is the largest contributor, so it is the best action.” "
        "Ask which changes are authorised, which are causal claims, and which "
        "require an external decision-maker. Test the case where no authorised change suffices.",
        (
            '''
            from itertools import product

            case = (2, 1, 1)

            def contributions(state):
                overdue, missing, hold = state
                return 2*overdue, 3*missing, 4*hold

            def lowest_cost_action(state, allow_hold=False):
                futures = []
                for task, document, hold in product((0,1), repeat=3):
                    if task > min(state[0], 1) or document > state[1]:
                        continue
                    if hold and (not allow_hold or not state[2]):
                        continue
                    new = (state[0] - task, state[1] - document, state[2] - hold)
                    if sum(contributions(new)) < 7:
                        futures.append((10*task + 15*document + hold, (task, document, hold), new))
                return min(futures) if futures else None
            ''',
            '''
            assert contributions(case) == (4, 3, 4)
            assert sum(contributions(case)) == 11
            assert lowest_cost_action(case) == (25, (1, 1, 0), (1, 0, 1))
            print("A feasible clearing action requires both task completion and the document.")
            ''',
            '''
            wrong = lowest_cost_action(case, allow_hold=True)
            assert wrong == (11, (1, 0, 1), (1, 1, 0))
            assert wrong[2][2] != case[2]
            print("The cheaper solution edited the external hold without authority.")
            ''',
            '''
            unavoidable = (4, 1, 1)
            assert lowest_cost_action(unavoidable) is None
            print("No allowed one-task intervention clears the flag; defer or seek authorised review.")
            ''',
        ),
    ),
    9: (
        "Transfer a review contract between two domains",
        "A shared advisory queue handles an illustrative production case and "
        "an invoice-record discrepancy. Verified mandatory records precede "
        "verified optional records, then sort by earlier due minute and ID. "
        "Unknown validity is routed separately. The analyst can propose, not execute.",
        "Map the source fields to validity and review class without changing their "
        "meaning. With capacity two, trace the selected, deferred and checking queues.",
        "The faulty router sorts only by score and treats unknown validity as "
        "verified. Identify both boundary violations independently.",
        "Replay: “Use probability as the common priority; that makes the two "
        "domains comparable.” Ask for a principled reason why probability can or "
        "cannot override a logged obligation. Name a permitted action in each domain.",
        (
            '''
            from dataclasses import dataclass

            @dataclass(frozen=True)
            class Record:
                key: str
                domain: str
                verified: bool | None
                mandatory: bool
                due: int
                score: int

            records = (
                Record("M1", "production", True, True, 30, 20),
                Record("I1", "invoice", True, True, 20, 40),
                Record("M2", "production", True, False, 10, 90),
                Record("I2", "invoice", None, True, 12, 100),
                Record("I3", "invoice", False, False, 13, 70),
            )

            def advisory(rows, capacity):
                if type(capacity) is not int or capacity < 0:
                    raise ValueError("invalid capacity")
                check = tuple(sorted(r.key for r in rows if r.verified is None))
                eligible = sorted((r for r in rows if r.verified is True),
                                  key=lambda r: (not r.mandatory, r.due, r.key))
                order = tuple(r.key for r in eligible)
                return order[:capacity], order[capacity:], check
            ''',
            '''
            target = (("I1", "M1"), ("M2",), ("I2",))
            assert advisory(records, 2) == target
            assert advisory(records, 0) == ((), ("I1", "M1", "M2"), ("I2",))
            print("review now, defer, check validity:", target)
            ''',
            '''
            def faulty_route(rows, capacity):
                return tuple(r.key for r in sorted(
                    (r for r in rows if r.verified is not False),
                    key=lambda r: (-r.score, r.key)
                )[:capacity])

            assert faulty_route(records, 2) == ("I2", "M2")
            verified_only = tuple(r for r in records if r.verified is not None)
            assert faulty_route(verified_only, 1) == ("M2",)
            assert advisory(verified_only, 1)[0] == ("I1",)
            ''',
            '''
            rescaled = tuple(
                Record(r.key, r.domain, r.verified, r.mandatory, r.due, 1000*r.score)
                for r in records
            )
            assert advisory(rescaled, 2) == target
            print("The specified routing order is independent of the optional scores.")
            ''',
        ),
    ),
    10: (
        "Monitor deterioration and rehearse a controlled rollback",
        "A deployment runs in 10-item windows. Escalate if at least two consecutive "
        "windows have more than three proposed reviews or fewer than eight completed "
        "labels. An authorised person decides rollback. Mandatory items remain logged.",
        "Compare reference and monitored windows. Mark which windows breach and "
        "when they first justify a recommendation. Distinguish review load and label "
        "coverage; neither by itself proves the underlying reason has changed.",
        "A dashboard treats missing labels as negatives and reports an apparently "
        "acceptable average error rate. Explain what it hides about the release gate.",
        "Replay: “Daily volume recovered, so it is safe to resume automatically.” "
        "Ask for the exact persistence rule, authority and operating record required "
        "before reopening. Test a recover-then-breach sequence and a missing-label-only sequence.",
        (
            '''
            reference = [(3, 10, 1), (2, 9, 1)]
            observed = [(3, 10, 1), (4, 7, 1), (3, 6, 0), (2, 10, 1)]
            # Each tuple is (proposed reviews, completed labels, mistakes among labelled).

            def monitor(windows):
                streak = 0
                first_review = None
                marks = []
                for i, (reviews, labels, errors) in enumerate(windows, start=1):
                    if not (0 <= reviews <= 10 and 0 <= errors <= labels <= 10):
                        raise ValueError("counts outside window")
                    overloaded, sparse = reviews > 3, labels < 8
                    streak = streak + 1 if overloaded or sparse else 0
                    marks.append((overloaded, sparse, streak))
                    if streak >= 2 and first_review is None:
                        first_review = i
                return marks, first_review
            ''',
            '''
            assert monitor(reference)[1] is None
            marks, first_review = monitor(observed)
            assert marks == [(False, False, 0), (True, True, 1),
                             (False, True, 2), (False, False, 0)]
            assert first_review == 3
            print("First recommendation to review the release:", first_review)
            ''',
            '''
            assumed_complete = [(reviews, 10, errors) for reviews, _, errors in observed]
            assert monitor(assumed_complete)[1] is None
            assert sum(errors for _, _, errors in assumed_complete) / 40 == 0.075
            assert sum(labels for _, labels, _ in observed) == 33
            print("3 known errors do not determine the missing outcomes of 7 items.")
            ''',
            '''
            assert monitor([(4, 10, 0), (3, 8, 0), (4, 10, 0)])[1] is None
            assert monitor([(3, 7, 0), (2, 7, 0)])[1] == 2
            assert monitor([(3, 8, 0), (3, 8, 0)])[1] is None
            print("Passing a boundary test is not approval to resume production.")
            ''',
        ),
    ),
}


RETURN_TASKS = {1: '## Return to the idea without the notebook\n\nHow much can one reading tell you?\n\nA meter reports 1, 2, a missing value and 1. Explain why skipping a slot changes the meaning of consecutive. Tomorrow, replace the missing value by zero and predict both the first start and the first confirmation time.\n\nWrite one assumption you had to revise and one observation that would resolve a remaining doubt.', 2: '## Return to the idea without the notebook\n\nWhen does urgency matter?\n\nA record is urgent and ready but lacks approval. Explain the effect of placing the urgency test outside the approval condition. Construct a second row on which both expressions agree. Which row would you keep for a code review?\n\nWrite one assumption you had to revise and one observation that would resolve a remaining doubt.', 3: '## Return to the idea without the notebook\n\nWhich argument survives a change of objective?\n\nExplain to a colleague why finishing earlier can leave room for more jobs. Now give one long job the same benefit as two short compatible jobs together. Which facts would you need to predict the exact returned list?\n\nWrite one assumption you had to revise and one observation that would resolve a remaining doubt.', 4: '## Return to the idea without the notebook\n\nWhat has the benchmark counted?\n\nA colleague times only the lookup in a prebuilt index. Reconstruct the work omitted from the measurement. Suppose the data are replaced after every query. Which part of the original comparison still applies?\n\nWrite one assumption you had to revise and one observation that would resolve a remaining doubt.', 5: '## Return to the idea without the notebook\n\nCould you have known it then?\n\nTrace a forecast made on Friday using a reading taken on Thursday but received on Saturday. Tell a colleague what the word available must mean. At the next session draw the two clocks from memory and place a delayed outcome on them.\n\nWrite one assumption you had to revise and one observation that would resolve a remaining doubt.', 6: '## Return to the idea without the notebook\n\nWhat did the extra review buy?\n\nWith four slots filled, the next kit in the queue is a negative. Explain what happens to completed reviews and detected mismatches if a fifth slot opens. Before looking back at the table, say what you still need to know about the sixth kit.\n\nWrite one assumption you had to revise and one observation that would resolve a remaining doubt.', 7: '## Return to the idea without the notebook\n\nCan a correct explanation suggest an impossible action?\n\nA model uses the age of an order. Explain how shortening that age on a screen could move its score. Give a change a supplier could actually make and say what evidence would be needed to claim it improved delivery.\n\nWrite one assumption you had to revise and one observation that would resolve a remaining doubt.', 8: '## Return to the idea without the notebook\n\nWhich step deserves the credit?\n\nA draft quotes a genuine rule for the wrong item. Tell a partner which check failed. On a new request, remove the structured extension field. Which conclusions can the program still reach, and which now require a reader?\n\nWrite one assumption you had to revise and one observation that would resolve a remaining doubt.', 9: '## Return to the idea without the notebook\n\nWhat does one identifier identify?\n\nA payment and a support message have the same invoice number. Explain why counting distinct invoice numbers may answer one question and erase evidence needed for another. Give a second example from a different sector.\n\nWrite one assumption you had to revise and one observation that would resolve a remaining doubt.', 10: '## Return to the idea without the notebook\n\nWhat would make you change your mind?\n\nReturn to the first charging example without consulting the code. A new sensor reports twice per minute. Name the first assumption to revisit, the comparison that would reveal a mistake and the person who could pause the change.\n\nWrite one assumption you had to revise and one observation that would resolve a remaining doubt.'}


def compare_groups():
    return [
        markdown("""
## D. Where did the gap go?

We will reuse the five orders in this lab. A and B have standard inserts.
C, D and E have large-print inserts. Keep the same threshold and the two
shared review places. Before running the next cell, count the real errors
in each group. Which were flagged? Which were reviewed?

Select from the whole batch once. Giving each group two places would
double the capacity. Keep the numerator and denominator on your sheet.
A group with no audited errors has no defined recall here.
"""),
        code("""
groups = {"standard": set("AB"), "large print": set("CDE")}

def caught(rows, chosen, group):
    subset = [row for row in rows if row[0] in group]
    tp, _, fn, _ = counts(subset, chosen & group)
    return tp, tp + fn

def compare(rows, chosen):
    return {name: caught(rows, chosen, ids)
            for name, ids in groups.items()}

print("Flagged errors and total errors", compare(data, raw))
print("Reviewed errors and total errors", compare(data, review))
assert compare(data, raw) == {"standard": (1, 1), "large print": (1, 2)}
assert compare(data, review) == {"standard": (1, 1), "large print": (0, 2)}
"""),
        markdown("""
### What was reported?

Suppose E received a wrong insert but no complaint was recorded. In a
copy of the data use complaints as labels. Keep the independent audit.
Without running the code, say which apparent gap will disappear. Has
a single extra order been reviewed?
"""),
        code("""
complaints = [(k, p, 0 if k == "E" else y) for k, p, y in data]
assert selected(complaints, F(1, 2)) == raw
assert selected(complaints, F(1, 2), 2) == review
assert compare(complaints, raw) == {"standard": (1, 1), "large print": (1, 1)}
assert compare(complaints, review)["large print"] == (0, 1)
assert compare(data, raw)["large print"] == (1, 2)
print("Same flags, different labels", compare(complaints, raw))
"""),
        markdown("""
Write a two-sentence explanation for a customer who has asked whether
the service improved. Which orders would you inspect independently next
week? Explain why checking only reviewed orders cannot answer the question.
""")
    ]


def assemble(number, case):
    return {
        "cells": (lab(number, *case) + (compare_groups() if number == 6 else [])
                  + [markdown(RETURN_TASKS[number])]),
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.10"},
        },
        "nbformat": 4,
        "nbformat_minor": 2,
    }


def check(path):
    notebook = json.loads(path.read_text(encoding="utf-8"))
    state = {"__name__": "__main__"}
    code_cells = 0
    for i, cell in enumerate(notebook["cells"], start=1):
        if cell["cell_type"] == "code":
            exec(compile("".join(cell["source"]), f"{path.name}:cell{i}", "exec"), state)
            code_cells += 1
    print(f"{path.name}: all {code_cells} code cells passed")
    return code_cells


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="regenerate labs except 08")
    arguments = parser.parse_args()
    directory = Path(__file__).resolve().parent
    if arguments.write:
        for number, case in LABS.items():
            path = directory / f"Lab_{number:02d}.ipynb"
            path.write_text(json.dumps(assemble(number, case), ensure_ascii=False, indent=1) + "\n",
                            encoding="utf-8")
    total = sum(check(path) for path in sorted(directory.glob("Lab_*.ipynb")))
    print(f"Executed {total} code cells across all available labs.")

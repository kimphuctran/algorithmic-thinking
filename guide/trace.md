# TRACE worksheet

[Reader’s map](README.md) · [Semester plans](semester.md) · [Replay cards](../labs/replay_cards.json)

Use this sheet with Section 3.9 and Appendix D. Start with one claim. Write your prediction before you reveal the proposed answer. A classmate, a replay card or an AI assistant can supply the proposal.

## Copy into a notebook

```text
Lab or project
Source of the proposal
Decision owner and time of decision

T  Think     Which rule matters? What output do I predict for this input?
R  Request   What single change do I want? Which behaviour must stay fixed?
A  Analyse   Where can the proposal first disagree with my prediction?
C  Check     Which independent calculation or test will distinguish them?
E  Explain   What do I accept, repair or reject? What remains uncertain?

Original input
Expected output by hand
Observed output
First point of disagreement
Changed input and prediction
Result after the change
Claim to suspend and person responsible for the next check
```

If a claim fails a check, use **STOP**. *Suspend* the disputed claim. *Test* a small case that exposes the difference. *Open* the original record or rule. *Prove*, correct or reject the claim, then repeat the test.

## Example · How many sample trays?

A shared laboratory receives chips from an automotive sensor line and an aircraft display line. In this exercise a tray has eight slots. Each sample occupies one slot. First assume any two samples can share a tray. How many trays should the technician prepare?

| Step | A student’s record |
| --- | --- |
| Think | Eight samples fill one tray. For nine samples I predict two trays. |
| Request | A teammate suggests `n // 8` for any non-negative integer number of samples. |
| Analyse | The formula counts full trays. There is no slot left for the ninth chip. |
| Check | One chip already exposes the problem. I need one tray and the formula returns zero. I would hold the packing estimate. |
| Explain | A partly filled tray still counts. I added a tray whenever the remainder was positive and checked both sides of each capacity boundary. |

```python
def trays_needed(n):
    full, leftover = divmod(n, 8)
    return full + int(leftover > 0)

for chips, expected in [(0, 0), (1, 1), (7, 1), (8, 1), (9, 2), (16, 2), (17, 3)]:
    assert trays_needed(chips) == expected
```

The lab adds a traceability rule for this exercise. Each tray can hold only one lot. Compare eight chips from one lot with four chips from each of two lots. Which input is missing from the function?

In the [chip testing capstone](semester.md#chip-testing-capstone), lots using the same test program share the setup time. What would the scheduler miss if it remembered only the minutes remaining?

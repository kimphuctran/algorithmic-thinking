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

## Example · How many sample cards?

A textile studio mounts up to eight fabric swatches per card. Each swatch must be mounted whole. The studio wants the fewest cards it needs to prepare.

| Step | A student’s record |
| --- | --- |
| Think | I can put eight swatches on the first card. For nine swatches I predict two cards. |
| Request | A classmate suggests `n // 8` to count the cards for any non-negative integer `n`. |
| Analyse | The formula counts full cards. I drew a ninth swatch and found it had nowhere to go. |
| Check | For one swatch I need one card. The proposal returns zero. I would hold the estimate until the studio checks how partial cards count. |
| Explain | A partly filled card still counts. I added one whenever the remainder was positive and checked both sides of a full card. |

```python
def cards_needed(n):
    full, leftover = divmod(n, 8)
    return full + int(leftover > 0)

for count, expected in [(0, 0), (1, 1), (7, 1), (8, 1), (9, 2)]:
    assert cards_needed(count) == expected
```

The studio manager now adds a rule that two different collections cannot share a card. Give two orders with the same total number of swatches that need different numbers of cards. Which input is missing from the function?

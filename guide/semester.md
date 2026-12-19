# Two ways through a semester

[Reader’s map](README.md) · [TRACE worksheet](trace.md) · [Chip testing capstone](#chip-testing-capstone)

The two routes use the same fourteen weeks. A design class can focus on what makes an algorithm correct. An applied class can ask what happens to the people and records affected by its output. Both can finish with the same shift handover at a shared chip test lab.

## Algorithm design

| Weeks | Workbench | Bring to class |
| --- | --- | --- |
| 1–2 | Chapters 1–2 · [Routes](../labs/Design_1_Routes.ipynb) | Two arrivals at the same vertex with different legal next moves. |
| 3–4 | Chapter 3 · [Structures](../labs/Design_2_Structures.ipynb) | A trace of a deletion and the invariant that makes the next lookup work. |
| 5–6 | Chapter 4 · Revisit Routes and try [Scheduling](../labs/Scheduling.ipynb) | A graph with two competing paths and a schedule that changes when the objective changes. |
| 7–8 | Chapter 4 · [Packing](../labs/Design_3_Packing.ipynb) | A decision tree, a table and a way to recover the chosen items. |
| 9–10 | Chapter 5 · [Scale](../labs/Design_4_Scale.ipynb) | One bound on lost value and one measured cost. Separate setup from repeated work. |
| 11–12 | Chapters 6 and 9 · [Tokens](../labs/GenAI_1_Tokens.ipynb), [Retrieval](../labs/Design_5_Retrieval.ipynb), [Decoding](../labs/Design_6_Decoding.ipynb) | The first step where a promising passage or prefix disappears. |
| 13–14 | Chapters 11–12 · chip test scheduling review | A proof or counterexample, a storage bound and an independent replay by a peer. |

## Information systems and applied engineering

| Weeks | Chapters and labs | Bring to class |
| --- | --- | --- |
| 1 | 1–2 · [01](../labs/Lab_01.ipynb) | A denominator, its unit and the coverage of the available records. |
| 2–3 | 3 · [02](../labs/Lab_02.ipynb) | A truth table with one urgent request that lacks approval. |
| 4–5 | 4 · [03](../labs/Lab_03.ipynb) | Two feasible schedules and a reason for preferring each one. |
| 6 | 5 · [04](../labs/Lab_04.ipynb) | A count of comparisons, index insertions and lookups on the same requests. |
| 7–8 | 6 · [05](../labs/Lab_05.ipynb) | A timeline that distinguishes event time from receipt time. |
| 9 | 7 · [06](../labs/Lab_06.ipynb) | A reconciliation of flags, completed reviews and unserved cases. |
| 10 | 8 · [07](../labs/Lab_07.ipynb) | A proposed action and the person who has permission to take it. |
| 11–12 | 9 · [08](../labs/Lab_08.ipynb) | A dispatch replay and one independently checked edit. |
| 13 | 10 · [09](../labs/Lab_09.ipynb) | A field whose meaning changes when a rule moves to a new setting. |
| 14 | 11–12 · [10](../labs/Lab_10.ipynb) | A pause and recovery drill, followed by the chip test scheduling review. |

## Chip testing capstone

[Try the scheduler](https://kimphuctran.github.io/algorithmic-thinking/#chip-testing) · [Run the Python example](../code/chip_test.py) · [Keep a TRACE record](trace.md)

One factory makes sensor chips for cars. Another supplies integrated circuits for aircraft displays. Both send sample lots to a shared test lab. At the end of the shift, one tester is free. The next team takes over at minute 18. You have twelve minutes to work with at minute 6. An engineer expects another request soon. Should you start now or wait?

This is a fictional teaching case. The product mix, plant relationships, times and priorities are invented. The exercise schedules test work only. It cannot certify a part, waive a required test or authorise a shipment.

### The event log

Read only the rows available at the time of your decision. Cover the last row before planning at minute 6. The receipt time records when the request became visible to the lab.

| Lot | Sample | Received at minute | Test program | Run time in minutes | Priority points |
| --- | --- | ---: | --- | ---: | ---: |
| A | Battery current sensor IC | 1 | Auto | 6 | 9 |
| B | Cockpit display driver IC | 3 | Avionics | 4 | 8 |
| C | Display interface IC | 4 | Avionics | 5 | 10 |
| D | Pilot lot with an incomplete record | 5 | Unknown | 2 | 6 |
| E | Wheel speed sensor IC | 6 | Auto | 4 | 8 |
| F | Display backlight controller IC | 7 | Avionics | 2 | 10 |

Each job can run at most once and must finish in full. Loading a test program occupies the tester for two minutes. Group the jobs by program so that each program loads once. Using both programs costs four minutes of setup. The tester handles one operation at a time.

Compare two independent plans. A team starting at minute 6 has twelve minutes. A team waiting until minute 7 has eleven. In both scenarios the tester starts idle. Include requests received exactly at the chosen cutoff. A visible lot with an unknown test program goes on hold for an engineer to review. A late request cannot influence an earlier plan.

Maximise total priority points by handover. Finishing exactly at minute 18 is allowed. Break a tie by choosing the shorter schedule, then the lexicographically smallest sorted list of lot IDs. The shift lead reviews the proposal. Deferred lots stay in the queue for the next team.

### Your shift review

1. At minute 6, propose two different plans by hand. Draw the setup intervals and the test runs. Which choice earns more points?
2. Build a baseline that scans eligible lots by receipt time, then ID. Accept a lot when it fits, including any new setup. After a rejection, keep scanning. Compare this with enumerating every eligible subset. Report selected, deferred and held lots, elapsed minutes and points.
3. Change only F’s points and replay minute 6. Why should the result stay fixed? Now use the minute 7 snapshot. To separate the loss of one minute from the arrival of another lot, repeat minute 7 with F removed.
4. Test an exact fit, zero capacity and a tied score. Explain what a partial solution has to remember about the programs already included. Give a bound on the number of subsets your search considers.
5. The shift lead reserves capacity for lot A. How does that change your feasible set? If a test is already running, explain why a new plan calculated for an idle tester may be misleading.

### Follow the two production lines

* **Automotive sensors.** A second set of readings appears for the same lot after handover. Which timestamp tells you whether the first shift could have used the correction? Compare with [Lab 08](../labs/Lab_08.ipynb).
* **Aircraft displays.** An optical inspection station reports lower contrast after a camera adjustment. Can a one-pixel shift explain the reading? Reproduce the [calibration experiment](../labs/Transfer_2.ipynb) and state which conclusion you would withhold.
* **Shared test lab.** An assistant retrieves a note for the right lot but a different program revision. Decide which fields must match before the note can support a recommendation. Test your rule with two similar records in the [retrieval workshop](../labs/Design_5_Retrieval.ipynb).

### Reproduce a decision

Run from the repository root with Python 3.10 or later. These example plans are starting points for comparison.

```bash
python3 code/chip_test.py --at 6 --pick A E
python3 code/chip_test.py --at 7 --pick B F
```

Record your prediction before trying `--compare` in place of `--pick A E`. Compare the first decision where your choices differ from the baseline. Exchange a runnable notebook, a hand calculation and your TRACE record with a second team. Ask them what information the shift lead would have needed at minute 6 to justify waiting for a request that had yet to arrive.

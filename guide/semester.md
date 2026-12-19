# Two ways through a semester

[Reader’s map](README.md) · [TRACE worksheet](trace.md) · [Studio capstone](#studio-capstone)

The two routes use the same fourteen weeks. A design class can focus on what makes an algorithm correct. An applied class can ask what happens to the people and records affected by its output. Both can finish with the same studio problem.

## Algorithm design

| Weeks | Workbench | Bring to class |
| --- | --- | --- |
| 1–2 | Chapters 1–2 · [Routes](../labs/Design_1_Routes.ipynb) | Two arrivals at the same vertex with different legal next moves. |
| 3–4 | Chapter 3 · [Structures](../labs/Design_2_Structures.ipynb) | A trace of a deletion and the invariant that makes the next lookup work. |
| 5–6 | Chapter 4 · Revisit Routes and try [Scheduling](../labs/Scheduling.ipynb) | A graph with two competing paths and a schedule that changes when the objective changes. |
| 7–8 | Chapter 4 · [Packing](../labs/Design_3_Packing.ipynb) | A decision tree, a table and a way to recover the chosen items. |
| 9–10 | Chapter 5 · [Scale](../labs/Design_4_Scale.ipynb) | One bound on lost value and one measured cost. Separate setup from repeated work. |
| 11–12 | Chapters 6 and 9 · [Tokens](../labs/GenAI_1_Tokens.ipynb), [Retrieval](../labs/Design_5_Retrieval.ipynb), [Decoding](../labs/Design_6_Decoding.ipynb) | The first step where a promising passage or prefix disappears. |
| 13–14 | Chapters 11–12 · Studio review | A proof or counterexample, a storage bound and an independent replay by a peer. |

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
| 14 | 11–12 · [10](../labs/Lab_10.ipynb) | A pause and recovery drill, followed by the studio review. |

## Studio capstone

*A new companion exercise for either route, using fictional data.*

A textile studio has 12 minutes of press time left. Each ink colour used costs two minutes of setup, paid once because jobs of the same colour run together. Which complete sample jobs should the studio propose to the technician?

| Job | Receipt minute | Ink | Press minutes | Points |
| --- | ---: | --- | ---: | ---: |
| A | 1 | Blue | 6 | 9 |
| B | 3 | Red | 4 | 7 |
| C | 4 | Red | 5 | 8 |
| D | 5 | Unknown | 2 | 6 |
| E | 6 | Blue | 4 | 8 |
| F | 7 | Red | 2 | 9 |

Take the snapshot at minute 6, including messages received at that minute. Keep rows received later out of the decision. Put visible jobs with unknown ink on a separate list for the technician. Each other visible job may run once. Maximise total points within the 12 minutes, including setup. Break ties by preferring less total time, then the lexicographically smallest sorted list of job IDs. This is a classroom recommendation. The technician retains control of the press.

1. Sketch a feasible choice and the minutes it consumes. Record a competing choice before writing code.
2. For the baseline, scan eligible jobs by receipt time, breaking ties by ID. Accept a job whenever it still fits, including any new setup. Keep scanning after a rejection. Compare this with enumerating every eligible subset. Report selected IDs, deferred IDs, jobs awaiting clarification, total minutes and points for each method.
3. Test zero capacity, an exact fit, a tied score and a late message. At the original cutoff, change only F’s points. Then advance the cutoff to minute 7. Predict what can change in each run.
4. The design group should explain what a partial solution must remember about ink colours and bound the cost of enumeration. The applied group should rehearse a pause after the technician reports a wrong ink code, preserving any work already started.

Exchange one runnable notebook, one hand calculation and a [TRACE record](trace.md) with another team. Ask them to change one input and predict the result before execution. Close the review by identifying a question the sample data cannot answer.

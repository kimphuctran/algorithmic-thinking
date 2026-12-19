# A reader’s map

[Semester plans](semester.md) · [Chip testing project](semester.md#chip-testing-capstone) · [TRACE worksheet](trace.md) · [Student notes](../README_STUDENT.txt)

Three counters have **4, 2 and 2** people waiting. The rule says to take the first shortest queue. Write down the counter you expect. Now imagine six people reading the same display at the same instant. Keep both guesses for Chapter 12.

Open [First Steps](../labs/First_Steps.ipynb) to try the loop. GitHub displays the cells. To run them, open a copy in Jupyter or upload it to Google Colab. Choose a fresh Python 3.10+ kernel and work from the top. The examples use synthetic data and the Python standard library. If you have only a terminal, run `python3 code/first_queue.py` from the repository root.

### From a campus queue to a chip test lab

Two factories supply chips for automotive sensors and aircraft displays. At a shared lab, three test stations replace the cafeteria counters. [Assign six incoming samples](https://kimphuctran.github.io/algorithmic-thinking/?lab=queue#experiments). How does updating the queue after each assignment affect the wait? When would a count of chips be a poor estimate of workload?

Follow the same production context into [design verification search](../labs/GenAI_1_Tokens.ipynb), [optical inspection](../labs/Transfer_2.ipynb) and [shift handover](semester.md#chip-testing-capstone). All production examples are fictional.

## Read by chapter

The ten numbered labs start in Chapter 2. Compare your hand result with the first run, then change one input. The table gives you a question to investigate each time.

| Chapter | Open | What would change your answer? |
| --- | --- | --- |
| 1 · Why algorithms? | [First Steps](../labs/First_Steps.ipynb) | If the comparison changes from `<` to `<=`, which inputs expose it? |
| 2 · State and representation | [Lab 01](../labs/Lab_01.ipynb) | How can two inspectors use the same orders and report different damage rates? |
| 3 · Data structures and rules | [Lab 02](../labs/Lab_02.ipynb) | Which pair of requests would expose a misplaced bracket in the approval rule? |
| 4 · Search and dynamic programming | [Lab 03](../labs/Lab_03.ipynb) | When would you accept fewer jobs on the same bench? |
| 5 · Correctness and cost | [Lab 04](../labs/Lab_04.ipynb) | If a faster search drops a repeated request, what will its caller see? |
| 6 · Statistical learning | [Lab 05](../labs/Lab_05.ipynb) | Could a label received tomorrow affect a model fitted today? |
| 7 · Evaluation and capacity | [Lab 06](../labs/Lab_06.ipynb) | Which errors can a team catch if it reviews only the first few flags? |
| 8 · Explanation and control | [Lab 07](../labs/Lab_07.ipynb) | Who can actually make the change the explanation suggests? |
| 9 · Search with generative AI | [Lab 08](../labs/Lab_08.ipynb) | At minute 60, which parcel can enter the one available review slot? |
| 10 · Decisions across sectors | [Lab 09](../labs/Lab_09.ipynb) | Which production rule survives a move to invoice review? |
| 11 · Field evaluation | [Lab 10](../labs/Lab_10.ipynb) | What evidence would you need before restarting a paused service? |
| 12 · Return to the queue | [Python](../code/first_queue.py) · [C99](../code/queue.c) | What happens if the display updates after every arrival instead of after all six? |

## Follow an algorithm

You can start any design notebook independently. The final column points to the companion implementation for a closer look.

| Notebook | Experiment | Code |
| --- | --- | --- |
| [1 · Routes](../labs/Design_1_Routes.ipynb) | Visit the same stop twice. What changes if you still hold a ticket? | [States and paths](../code/design/routes.py) |
| [2 · Structures](../labs/Design_2_Structures.ipynb) | Delete the middle key after a collision. Can the search still find the last one? | [Structures](../code/design/structures.py) |
| [3 · Packing](../labs/Design_3_Packing.ipynb) | Can you recover the chosen instruments after reducing the table to one row? | [Knapsack and alignment](../code/design/packing.py) |
| [4 · Scale](../labs/Design_4_Scale.ipynb) | If each block keeps its 64 smallest entries, can we recover the 64 smallest overall? | [Selection](../code/design/scale.py) |
| [5 · Retrieval](../labs/Design_5_Retrieval.ipynb) | Widen the search. Which missing neighbours reappear, and at what cost? | [Graph search](../code/design/retrieval.py) |
| [6 · Decoding](../labs/Design_6_Decoding.ipynb) | Change the checker’s rewards. Can the preferred answer change while every token probability stays fixed? | [Decoding](../code/design/decoding.py) |

## Try a workshop

| Chapter | Notebook | First move |
| --- | --- | --- |
| 4 | [Scheduling](../labs/Scheduling.ipynb) | Draw the intervals and mark where jobs can touch. |
| 6 | [Tokens and attention](../labs/GenAI_1_Tokens.ipynb) | Predict the first merge in a chip verification index. How would the tokenizer split `slip`? |
| 9 | [Retrieval and sampling](../labs/GenAI_2_Retrieval.ipynb) | Choose the manual you expect the search to find. |
| 9 | [Vision agent](../labs/Vision_Agent.ipynb) | Spend the first of two readings on a missing pixel. |
| 9 | [Library desk](../labs/Library_Desk.ipynb) | Identify which document covers the camera loan. |
| 9 | [Gemini in Colab](../labs/Gemini_Colab.ipynb) | Mark the instant service starts for each person. You can use the supplied suggestions offline. |
| 10 | [Transfer](../labs/Transfer.ipynb) | Identify a field whose meaning depends on its setting. |
| 10 | [Wafer images and engineering training](../labs/Transfer_2.ipynb) | Shift the calibration image one pixel. Then ask which engineers had a chance to complete an exercise. |
| 11 | [Streams](../labs/Streams.ipynb) | Decide what you can say before the second door reports. |

For a second opinion, pick the matching [replay card](../labs/replay_cards.json) after writing your prediction. The proposals contain deliberate mistakes. Use the [TRACE worksheet](trace.md) to show a classmate the first point of disagreement.

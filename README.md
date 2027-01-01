[![Algorithmic Thinking in the Age of Generative AI by Kim Phuc Tran. Assign a chip to one of three test stations in the interactive lab. Click to try it.](docs/interface.png)](https://kimphuctran.github.io/algorithmic-thinking/)

<p align="center">
  <strong><a href="https://kimphuctran.github.io/algorithmic-thinking/">Open the interactive lab</a></strong> &nbsp; · &nbsp;
  <a href="https://kimphuctran.github.io/algorithmic-thinking/#chip-testing">Schedule chip tests</a> &nbsp; · &nbsp;
  <a href="https://kimphuctran.github.io/algorithmic-thinking/#notebooks">26 notebooks</a> &nbsp; · &nbsp;
  <a href="https://colab.research.google.com/github/kimphuctran/algorithmic-thinking/blob/master/labs/First_Steps.ipynb">Start in Colab</a> &nbsp; · &nbsp;
  <a href="https://github.com/kimphuctran/algorithmic-thinking/archive/refs/heads/master.zip">Download ZIP</a>
</p>

# Algorithmic Thinking in the Age of Generative AI

**English** · [Français](README.fr.md) · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

[First-year ENSAIT students · Algorithmique (taught in French)](https://kimphuctran.github.io/algorithmic-thinking/ensait/) · A 15-hour introduction to algorithm design for textile engineering students. Learn logic on paper and in pseudocode, practise in Python, and explore textile materials, wearables and supply-chain decisions through one continuous four-hour lecture, one two-hour tutorial and three three-hour labs.

[ENSAIT International Semester · Textile and Fashion Innovation (INNO01)](https://kimphuctran.github.io/algorithmic-thinking/inno01/) · Eight hours of illustrated lectures in English with four browser labs on garment design, smart textiles, visual inspection and fashion demand.

*From Real-World Problems to Responsible Computational Solutions*  
[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) · ENSAIT, Université de Lille · Student companion

Six chips reach a shared test lab together. Three stations have four, two and two samples waiting. The routing software sends each chip to the first shortest queue. **What happens when all six assignments use the same snapshot?**

[Choose a station](https://kimphuctran.github.io/algorithmic-thinking/?lab=queue#experiments), then switch to an update after every assignment. This experiment takes the cafeteria problem from Chapters 1 and 12 into a semiconductor plant. The loop stays the same. What changes is the information available to the next decision.

## Can the shortest queue get crowded?

Six chips arrive for testing. The three stations already have 4, 2 and 2 chips waiting. Where would you send the first one?

[![The six chips wait a total of 27 minutes using the original counts and 18 minutes when the counts are updated after each assignment.](teaching-figures/queue-refresh.svg)](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/figures/?lang=en#queue-refresh)

Try both rules. Add up the waiting times to see what changes when each decision uses a fresh count.

[View the figure](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/figures/?lang=en#queue-refresh) · [Try the exercise](https://kimphuctran.github.io/algorithmic-thinking/?lang=en&lab=queue#experiments)

## Two plants, one chip tester

An automotive sensor plant and an aircraft display plant need the same tester before shift handover. One lot has an incomplete record. A late request may arrive in a minute. Would you keep the machine idle while you wait?

[![A shared test lab with five sample lots, two test programs and twelve minutes before handover. Select lots to build a schedule.](docs/chip-testing.png)](https://kimphuctran.github.io/algorithmic-thinking/#chip-testing)

[Try the scheduler](https://kimphuctran.github.io/algorithmic-thinking/#chip-testing) · [Read the project brief](guide/semester.md#chip-testing-capstone) · [Compare two algorithms in Python](code/chip_test.py)

The case uses invented production records and times. Priority points help decide which lots to test before handover. Only a separate quality review can determine whether a tested lot is ready for release in this exercise.

Follow the two lines into the [chip verification search index](labs/GenAI_1_Tokens.ipynb), [optical inspection and training](labs/Transfer_2.ipynb) and a [TRACE exercise on sample traceability](guide/trace.md).

## Four experiments to try in a browser

| Experiment | Make a prediction | Continue in Python |
| --- | --- | --- |
| [Queues](https://kimphuctran.github.io/algorithmic-thinking/?lab=queue#experiments) · Ch. 1 & 12 | Which chip waits longest if all assignments use the same counts? | [First steps](labs/First_Steps.ipynb) |
| [Packing](https://kimphuctran.github.io/algorithmic-thinking/?lab=packing#experiments) · Ch. 4 | Should the item with the most points per kilogram go in first? | [Knapsack and dynamic programming](labs/Design_3_Packing.ipynb) |
| [Retrieval](https://kimphuctran.github.io/algorithmic-thinking/?lab=retrieval#experiments) · Ch. 9 | Which two passages give a model the most distinct facts? | [Search and coverage](labs/Design_5_Retrieval.ipynb) |
| [Decoding](https://kimphuctran.github.io/algorithmic-thinking/?lab=decoding#experiments) · Ch. 6 & 9 | Can the most probable first token lead away from the most probable pair? | [Beam and tree search](labs/Design_6_Decoding.ipynb) |

<details>
<summary>Preview the packing and decoding experiments</summary>

| [Pack four instruments](https://kimphuctran.github.io/algorithmic-thinking/?lab=packing#experiments) | [Follow a token path](https://kimphuctran.github.io/algorithmic-thinking/?lab=decoding#experiments) |
| --- | --- |
| [![Knapsack experiment with a seven-kilogram limit](docs/packing.png)](https://kimphuctran.github.io/algorithmic-thinking/?lab=packing#experiments) | [![Decoding tree with beam width two](docs/decoding.png)](https://kimphuctran.github.io/algorithmic-thinking/?lab=decoding#experiments) |

</details>

## Find your chapter

The [reader’s map](guide/README.md) connects all **12 chapters** to **10 numbered labs, 6 design notebooks and 10 workshops**. Each notebook stands on its own. The [notebook library](https://kimphuctran.github.io/algorithmic-thinking/#notebooks) lets you filter by chapter, open a copy in Colab or read the source on GitHub.

| Book section | What you will investigate | Start here |
| --- | --- | --- |
| I · Chapters 2–3 | Decide what a state must remember. Test a rule, delete a key and repair a heap. | [Routes](labs/Design_1_Routes.ipynb) · [Structures](labs/Design_2_Structures.ipynb) |
| II · Chapters 4–5 | Change the objective, recover an optimal solution and count the work saved. | [Scheduling](labs/Scheduling.ipynb) · [Scale](labs/Design_4_Scale.ipynb) |
| III · Chapters 6–8 | Date the labels, follow attention weights and measure how many flags a team can review. | [Tokens](labs/GenAI_1_Tokens.ipynb) · [Evaluation](labs/Lab_06.ipynb) · [Recourse](labs/Lab_07.ipynb) |
| IV · Chapters 9–11 | Search under a budget, replay a decision and decide when a service should pause. | [Vision agent](labs/Vision_Agent.ipynb) · [Gemini workshop](labs/Gemini_Colab.ipynb) · [Streams](labs/Streams.ipynb) |

<details>
<summary>Preview the searchable notebook library</summary>

[![Chapter filters, progress ticks and links to Colab and GitHub](docs/library.png)](https://kimphuctran.github.io/algorithmic-thinking/#notebooks)

</details>

## Audit a proposal

One order has a single inspected unit, which is damaged. Another has nine inspected units, all intact. Two analysts report damage rates of 50% and 10%. Which question did each answer?

Open the [11 audit cases](https://kimphuctran.github.io/algorithmic-thinking/#audit). Write your prediction before revealing the proposal. Each proposal contains a deliberate mistake. Use **TRACE** to record how you spotted it and which claim should wait for more evidence. [See a worked example](guide/trace.md) or inspect the [case data](labs/replay_cards.json).

Download your notes as Markdown before leaving the page. Notes stay in the current tab. The notebook checkmarks are saved separately in your browser when storage is available.

## Teach a semester

The [two 14-week routes](guide/semester.md) cover algorithm design and applied engineering. In the [chip testing capstone](guide/semester.md#chip-testing-capstone), one team defends its algorithm and another tests the recommendation against late and incomplete records. They exchange roles for the shift review.

## Run locally

[Download and unzip the companion](https://github.com/kimphuctran/algorithmic-thinking/archive/refs/heads/master.zip). Open `docs/index.html` in a browser to work offline. The four experiments, chip scheduler and all audit cases work without a server. Online links to Colab and GitHub require a connection.

For the code, use Python 3.10 or later. Run these commands from the repository root.

```bash
python3 code/first_queue.py
python3 code/chip_test.py --at 6 --pick A E
python3 code/chip_test.py --at 7 --compare
python3 code/design/packing.py
python3 code/design/decoding.py
python3 tools/check.py
```

The last command checks the Python sources, runs the test suites, executes each notebook in a fresh interpreter and compares the queue example with [C99](code/queue.c) if a compiler is installed. It takes no third-party packages. To edit notebook cells locally, use Jupyter. In Colab, save a copy before making changes.

All examples use synthetic data. The generative AI exercises run with fixed examples and small probability tables. Chat is optional. No model download, GPU or API key is needed. See the [original student notes](README_STUDENT.txt) for additional commands.

## Project history

My teaching during 2016–2023 helped shape the idea of starting with a practical decision and asking students to work out the rule behind it. In 2026–2027 I developed and shared these exercises so students can test their rules on problems such as assigning chips to busy test stations.  
— Kim Phuc Tran

## Citation and permissions

Tran, K. P. (2026). *Algorithmic Thinking in the Age of Generative AI: From Real-World Problems to Responsible Computational Solutions*. Revised teaching manuscript, December 2026.

[Companion citation](CITATION.cff) · [Report an error](https://github.com/kimphuctran/algorithmic-thinking/issues/new/choose) · [Author website](https://sites.google.com/view/kim-phuc-tran)

© 2026 Kim Phuc Tran. This edition specifies no separate open-source licence. Please contact the author about reuse or redistribution. The textbook and instructor materials are separate from this student companion.

ALGORITHMIC THINKING IN THE AGE OF GENERATIVE AI
Student companion | Kim Phuc Tran
Revised teaching manuscript, December 2026
GitHub companion with automotive and avionics chip examples

Unzip this archive before you start. Keep code/ and labs/ together.
You can read Chapters 1 and 12 with a sheet of paper. In Chapter 1,
guess which counter the program chooses before you run code/first_queue.py.
Start with labs/First_Steps.ipynb for help with the loop. The optional
file code/queue.c reproduces it in C99.

Use Python 3.10 or later. Each notebook has
its own examples. Open it in Jupyter or upload it to Google Colab.
Choose a Python kernel, start a fresh session and work from the top.
The exercises use invented data and the Python standard library.
No API key, GPU, private data or AI account is needed to run the code.

If you have come for the Gemini workshop, open labs/Gemini_Colab.ipynb
and turn to Section 9.8. In Colab, choose File, then Upload notebook.
Save your own copy. Predict the waiting times before you run the first
example. The suggested questions for Gemini are optional. If you have
no access to chat, use the sample suggestions and test them yourself.
Only share the invented examples. Read any proposed changes before
you apply them. Restart the session and rerun your copy before you
give it to a classmate.

Chapter   Notebook
  2       labs/Lab_01.ipynb
  3       labs/Lab_02.ipynb
  4       labs/Lab_03.ipynb and labs/Scheduling.ipynb
  5       labs/Lab_04.ipynb
  6       labs/Lab_05.ipynb
  7       labs/Lab_06.ipynb
  8       labs/Lab_07.ipynb
  9       labs/Lab_08.ipynb, labs/Library_Desk.ipynb and labs/Gemini_Colab.ipynb
 10       labs/Lab_09.ipynb and labs/Transfer.ipynb
 11       labs/Lab_10.ipynb

For a quick demonstration, run the following command from this directory.

    python3 code/transfer.py

To run the ten numbered labs and the extra checks for Lab 08 locally,
use the commands below. On Windows, you can use py -3 for python3.

    python3 labs/build_and_check_labs.py
    cd labs/lab08
    python3 -m unittest -v

For extra practice, open labs/replay_cards.json or Appendix D after
your first attempt. These proposals contain deliberate errors. Look
for an example that exposes each one. The Companion Code Map in the
book points to the other scripts.

Algorithm design route
----------------------
The archive contains 26 notebooks. The six Design files are independent.
Start with Design_3_Packing.ipynb for the rucksack workshop in Section 4.13.
The first trace can be done with four cards and a pencil.

  labs/Design_1_Routes.ipynb       Tickets, shortest paths, critical paths, networks
  labs/Design_2_Structures.ipynb   Probing, heaps, membership and distinct counts
  labs/Design_3_Packing.ipynb      Search trees, table updates, alignment and scaling
  labs/Design_4_Scale.ipynb        Top k, memory access and parallel summaries
  labs/Design_5_Retrieval.ipynb    Graph search, recall, overlapping evidence
  labs/Design_6_Decoding.ipynb     Attention, beam search and tree search

Open one notebook in a fresh session and run its cells from top to bottom.
The fourteen Python modules under code/design/ supply the functions for the book.
From the unzipped directory, try these commands.

  python3 code/design/roots.py
  python3 code/design/packing.py
  python3 code/design/scale.py --large

The first command reports pairs of integers representing the truncated
and rounded roots in ten-thousandths. The last runs three trials at each
size up to ten million generated entries and sorts the full sequence only
through 100,000. Timing depends on your machine. The retrieval graph is a
teaching example inspired by HNSW. The decoding exercises use fixed token
probabilities and test scores. No model download or online call is required.

Other workshops
---------------
  labs/First_Steps.ipynb          Chapter 1. Predict a tie and read the first loop.
  labs/GenAI_1_Tokens.ipynb       Chapter 6. Tokenise chip terms and follow two heads.
  labs/GenAI_2_Retrieval.ipynb    Chapter 9. Find the manual and sample a token.
  labs/Vision_Agent.ipynb         Chapter 9. Which missing pixel should we read?
  labs/Transfer_2.ipynb           Chapter 10. Inspect wafer images and plan training.
  labs/Streams.ipynb              Chapter 11. Revise counts as late data arrive.

The ten numbered labs use the questions introduced in Section 3.9.
For Lab 01 you can return to those questions after reading Chapter 3.
State a rule, predict an answer and identify a check that might overturn it.
Decide which claim to withhold if it fails. Keep a working copy of the code
and your first prediction. The image, search and decoding experiments use
synthetic inputs with reproducible choices. No model weights are required.

Chip testing project
--------------------
The website adapts the opening queue to a lab serving automotive and
avionics chip factories. The book and First_Steps use the original
cafeteria example. Both follow the same tie rule. The token and
inspection workshops use synthetic engineering data, so examples can
differ from the printed version. Open docs/index.html and choose Chip
testing. Plan the final test runs before shift handover. See the project
brief in guide/semester.md.

  python3 code/chip_test.py --at 6 --pick A E

Working from the printed examples
---------------------------------
When copying code, use the .py files or the matching notebook cells to
preserve indentation. Chapter 6 uses code/ai_algorithm_design.py.
Listing 7.1 is taken from code/evaluation.py. Pass the rows into policy
explicitly. Exercise 7.4 uses the twelve orders from Chapter 7. The
extension to Lab 06 tests the same idea on its separate five orders.
The shared queue is built before splitting the results by format.
Appendix B links the examples to standard search terms and symbols.

The course map is on page x. The TRACE card and a paired exercise
are on page 258 at the start of Appendix D. This edition specifies no
separate open-source licence for the code. Contact the author about reuse
or redistribution.

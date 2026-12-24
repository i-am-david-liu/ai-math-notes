# Code for the Hofstadter Q-recursion with random index shifts
Belongs to [this note](../../notes/hofstadter-q-sequence-random-shifts-defined-for-all-n.md). Needs gcc, and Python 3 with numpy.

- [`check_b.py`](check_b.py): checks the constants and identities. `python3 check_b.py`, seconds, ends with `ALL PASS`.
- [`sim_b.c`](sim_b.c): simulates the rule. `gcc -O2 -o sim_b sim_b.c -lm`; usage in its header.
- [`table_b.py`](table_b.py): runs the simulation table of section 8 in this folder, after building `sim_b`. Up to 90 s, 0.54 GB. Output kept in [`table_b.txt`](table_b.txt).
- [`referee.c`](referee.c): a separate implementation, written by the AI session that checked the proof.

In the code the rule is called "Rule B".

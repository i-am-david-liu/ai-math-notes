# Code for Hofstadter's Q-recursion from a random start
Belongs to [this note](../../notes/hofstadter-q-sequence-random-start-variance-triples-first-doubling.md). Needs gcc, and Python 3 without extra packages.

- [`check_start.py`](check_start.py): checks constants, Lemma 3 for short paths, the block theorem and the simulated ratios. `python3 check_start.py`, about 15 s, ends with `ALL PASS`.
- [`rankcheck.py`](rankcheck.py): the enumeration for Lemma 3. `python3 rankcheck.py 5`; each further step takes several times longer.
- [`ratios.c`](ratios.c): the simulation of section 8, usage in its header. Per-seed output kept in [`ratios.tsv`](ratios.tsv): m, seed, ratios of doublings 1 to 5. Five doublings from L = 10^7 need 1.3 GB.
- [`pointwise.c`](pointwise.c): the simulation at single n mentioned in section 6.

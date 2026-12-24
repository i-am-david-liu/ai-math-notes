# Code for the note on what was tried on Hofstadter's Q-sequence
Belongs to [this note](../../notes/hofstadter-q-sequence-why-defined-for-all-n-is-still-open-what-was-tried.md). Needs gcc, and Python 3 without extra packages.

- [`check_tried.py`](check_tried.py): checks Proposition C, Lemma D, the seven doublings and the shares of fresh steps. `python3 check_tried.py`, about 10 s, up to 1.5 GB, ends with `ALL PASS`.
- [`verify.c`](verify.c) and [`k5.tsv`](k5.tsv): the program and the start for Proposition C. [`k1.tsv`](k1.tsv), [`k2.tsv`](k2.tsv), [`k3.tsv`](k3.tsv) and [`k4.tsv`](k4.tsv) are the starts for one to four doublings. File format: a header `k m L n D(n) count`, then exceptions `i D(i)` to the background defined in `verify.c`.
- [`norm.py`](norm.py): the numbers U_k and the rate 4.556. [`sync.cpp`](sync.cpp): the test of how a repeating background recovers after a disturbance.
- [`check_spike.py`](check_spike.py): chains of doublings from one unusual value, including the designed starts. About 15 s.
- [`fresh.c`](fresh.c), [`fresh.tsv`](fresh.tsv): how often a step reads new places. L = 2 x 10^7, three seeds per m; columns are listed in the header of `fresh.c`.
- [`probe.c`](probe.c), [`probe.tsv`](probe.tsv): the averages behind statement (S) for k = 1, mean and standard error of six seeds at L = 10^7. The first table is the random start, the second a start that already follows the ideal model.
- [`measurements/`](measurements/variance/PREREG.md): the variance and moment measurements of section 5, with the plan written before each run, deviations from it, programs and results. A record of what was done: the large word files that `run.sh` reads are not included, so it does not run as it is.

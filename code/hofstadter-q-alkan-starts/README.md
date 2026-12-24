# Code for Alkan's starts of Hofstadter's Q-recursion
Belongs to [this note](../../notes/hofstadter-q-sequence-alkan-starts-survive-at-least-32768-times-their-length.md). Needs gcc, and Python 3 without extra packages.

- [`check_alkan.py`](check_alkan.py): audits the table, recomputes eight of its rows, tests Theorem 3 on longer starts, and runs the next script. `python3 check_alkan.py`, about 20 s, up to 1.4 GB, ends with `ALL PASS`.
- [`check_block_growth.py`](check_block_growth.py): the constants of section 2 in exact fractions, and Theorem 4 on many starts. About 5 s.
- [`certify.c`](certify.c): finds and checks certificates. The full table is `./certify 14 2 10802`, most of an hour when split by length over 4 cores, 1.4 GB each. It reports FAIL for some short lengths, which are settled by direct survival instead.
- [`certificates-14.tsv`](certificates-14.tsv): one row per even length up to 10,800: cut c0, least M, periods at levels 12 to 14, largest |D|. "direct" means that no certificate was found and the sequence was run to 32,768 L.

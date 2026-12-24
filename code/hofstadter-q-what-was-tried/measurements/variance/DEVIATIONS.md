PREREG.md is unchanged (sha256 1fbc9307...). Logged afterwards:
- Generation 26 was not run (time).
- Chain b: 64 stretches of 147456 base indices, one per 786432 (18.75 % of its base period). Its stretches have open edges, so its
  local variance (3 % above the full-period V_15) regresses to the mean and pulls its ratios down slightly. Chain a covers its base and has no such edges.
- The chains differed by >3 SE at k = 23, 24, 25, so the preregistered SE replacement was applied.
- Fits from k = 14 use an assumed SE of 0.0025 for the exact ratios 14 and 15 (the spread between attractor words); not specified before.
- explore.py (c_k limits, single-chain fits) and qcheck.c are exploratory and had no vote.

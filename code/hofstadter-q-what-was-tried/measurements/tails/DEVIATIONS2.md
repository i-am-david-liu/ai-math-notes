PREREG2.md unchanged (sha in PREREG2.sha). Logged afterwards:
- Stationarity F test is blind for the bulk words: their variance profile repeats inside every 147456-chunk, so F = 0.1 while
  the profile's CV is 0.38 and it is the same from one generation to the next. Verdict for bulk taken from the CV and the
  profile correlation instead, which is exploratory.
- lambda_10, model A: chi2 p = 0.001 too. The drop rule was written only for B, so A was kept; the verdict does not depend on it.
- The combined "limit" SE of m_p does not include the difference between chains, which is far larger; both chains are given.
- Q jackknife SE of m_p (32 groups) measures the spread of the position profile, not sampling noise.
- explore2.py and fine/ (stretches of 4096 base indices) are exploratory.

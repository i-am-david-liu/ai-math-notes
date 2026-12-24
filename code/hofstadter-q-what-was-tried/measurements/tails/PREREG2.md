# Preregistration 2 (tails of D), 2026-12-23, written before any moment above the 2nd was computed
## Already known (not blind)
- Variances and rho of W_12..W_25 and of Q to 2^29; variance ratios 3.366 (k=12) to 3.409 (k=25), limit about 3.413 to 3.44.
- sup|D| of the streamed words stayed below 8 sigma. Q: sup|D|/sigma not computed by me per octave.
- c_k for every k up to 25 (so the c_k test below fits on k <= 16 only, but I have seen the answer).
- Pinn 1998: distribution of n^-0.88 (Q - n/2) "strongly non-Gaussian", tails fitted by 8.1 erfc(10.2x), 8.1 erfc(-10.5x).
- My expectation: near-Gaussian locally, with a variance that depends on position and is inherited along n -> n/2, so
  kurtosis slightly above 3 in the bulk words and larger in Q.
## Data
Bulk words: exact words k = 12..15; streamed chains a (full base period of w14.0) and b (64 stretches of w15b.0), k up to 25, as in
the first study. Q: octaves (2^j, 2^(j+1)], j up to 28, each cut into 512 equal slices.
## Statistics
Central moments mu_p, p = 2..12; m_p = mu_p/mu_2^(p/2); lambda_p = mu_p(k)/mu_p(k-1) on matching stretches;
sup/sigma; P(|D| > t sigma), t = 1..8. All sums in double precision on values scaled by a fixed sigma.
Effective sample size of the p-th moment: (sum |x|^p)^2 / sum |x|^(2p); a moment with ESS < 1000 is reported but not used.
Errors: delete-one jackknife over 64 chunks per chain (Q: 32 groups of 16 slices); chains combined by inverse variance;
SE replaced by half the chain difference where that is larger.
## Decision (a): "lambda_10 < 2^9 with margin" (bulk words)
YES if lambda_10 + 3 SE < 0.95 * 512 = 486.4 at every k = 21..25 AND the extrapolated limit + 3 SE < 486.4 under both
A (limit - A lam^k) and B (limit - C/k), fitted on k = 16..25 (B dropped if chi2 p < 0.01).
NO if lambda_10 - 3 SE > 512 at two or more of k = 21..25, or a surviving limit - 3 SE > 512. Otherwise UNDECIDED.
Same numbers for p = 12 (0.95 * 2048) and for Q reported, no vote.
## Decision (b): standardised moments, for p = 4 and p = 6 (both must agree, else undecided)
Fit m_p on k = 16..25 with A; slope = weighted line through k = 20..25.
- GROWING: slope > 3 SE and fitted lam >= 0.95.
- GAUSSIAN: limit within 3 SE of 3 (15) and within 1 % (3 %) of it.
- OTHER FIXED: limit more than 3 SE from 3 (15), and lam < 0.95 or |slope| < 3 SE.
- else UNDECIDED.
Caveat fixed now: chunks of one chain share one ancestry, so "limit" means the limit along these chains.
## Stationarity
Per octave, F = 16 * var(means of D^2 over 32 groups) / mean within-group variance of the slice means of D^2 (32 groups x 16 slices).
POSITION-DEPENDENT if F > 3 in each of the last three octaves/generations. Same test for bulk words (64 chunks x 9 sub-stretches).
Also reported: kurtosis within slices, and the part explained by the variance profile, 3 <v^2>/<v>^2.
## c_k formula
One amplitude each, weighted fit on k = 12..16: (I) c = A (sigma_k/2^k)^2, (II) c = A/sigma_k, sigma_k measured.
SE of c for k <= 15 from scatter between words. Predict k = 20..25; HIT if chi2 over the six (measurement SE as above plus the
common amplitude error, full covariance) has p > 0.01, else MISS. Relative errors reported either way.

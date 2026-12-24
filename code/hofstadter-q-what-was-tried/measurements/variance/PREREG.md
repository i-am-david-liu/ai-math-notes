# Preregistration, 2026-12-23, written before any generation >= 16 was computed
Known when writing (exact full periods, attr.c; chain a = w11.0,w12.0,w13.0,w14.0; chain b = w12.0,w13.1,w14b.0,w15b.0):
V_11 245929.63; V_12 827918.36; V_13 2792007.5 (a), 2794231.5 (b); V_14 9427713 (a), 9428436.5 (b); V_15 31917198 (b).
Ratios 12..15: 3.366, 3.372, 3.377/3.374, 3.385. Different attractor words differ by 0.1 to 0.6 % in V.
Also known: Q's own spread factor in the doubling to 2^28 is 1.845 (squared 3.404), from the project's notes. So this is not blind.

## Statistic
R_k = V_k / V_{k-1}, V = variance (mean removed) of the frozen word. k = index of W_k (W_1 has period 8).

## Data
Streaming the whole chain of generations at once (each generation reads only a moving window of its parent).
Two chains: base w14.0 (a) and base w15b.0 (b), every generation covering the matching stretch of the base.
Generations 16 to 25 (26 if it fits). Chain a covers its full base period; chain b as much of its base as time allows, spread evenly.
Both generations of a ratio are measured on matching stretches (n and n/2).
Error: delete-one jackknife over 64 base chunks per chain; a chain's ratios are combined by inverse variance. If the chains
differ by more than 3 combined SE at more than one generation, the SE is replaced by half the difference where larger.

## Extrapolation (fits use k = 16..K, weighted by SE)
- A (main): R_k = R - A*lam^k, lam free in (0,1). Reason: the model's error is the correlation c_k between the two parents,
  about one spread apart; that should fall like a power of the spread, so geometrically in k.
- B (alternative, slow): R_k = R - C/k.
SE of R from redoing the fit in the jackknife (successive ratios share a V), times sqrt(chi2/dof) if that exceeds 1.
A model with chi2 p < 0.01 is dropped. If both are dropped: undecided.

## Decision
- "excludes x" (x = 3.41421 or 3.39): |R - x| > 3 SE in every surviving model.
- Otherwise x is "undecided".
Sensitivity (reported, no vote): fits from k = 14 and k = 18.
Any corrections slower than 1/k are not covered; the verdict is conditional on A or B being the right family.

## Secondary, no vote
Exact identity R_k = 2(1+c_k)/(1.5+1.5 rho1+rho2), with 1+c_k = var(D(a)+D(b)) / (2 V_{k-1}); the model says c_k -> 0,
rho1 -> 1-sqrt2 = -0.41421, rho2 = -(1+rho1)/2 = -0.29289, rho3 = 0.35355, rho4 = -0.03033. Cross-check on Q itself.
Wed Dec 23 09:51:05 PM EST 2026

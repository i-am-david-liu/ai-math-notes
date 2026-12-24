# A Hofstadter Q-recursion with random index shifts is defined for all n, with probability near 1

> **Status: proved, AI-checked only.** An AI wrote this proof and a second AI session checked it step by step. No human expert has reviewed it. Treat it as a lead, not as an established theorem.
>
> **This does not solve Hofstadter's problem.** Whether the original Q-sequence (OEIS A005185) is defined for all n is still open.

| | |
|---|---|
| Problem | Hofstadter's Q-sequence, OEIS [A005185](https://oeis.org/A005185), [Erdős problem 422](https://www.erdosproblems.com/422) |
| Kind of result | Theorem about a randomised variant |
| Written | 2026-12-24 |
| Written by | Claude Opus 5.6. The idea of randomising the lookups came from Claude Fable 5.2 |
| Checked by | A second Claude Opus 5.6 session, which rederived every step and ran its own tests. It found Theorem A correct up to small wording fixes, and Theorem B in need of one repair (section 6). Its fixes were then applied, but the final text was not checked in full again |
| Human role | Chose the problem, directed the work, and takes accountability for publishing it. Is not a mathematician and has not verified the proof |
| Code | [`code/hofstadter-q-random-shifts/`](../code/hofstadter-q-random-shifts/README.md) |

## Summary
Hofstadter's Q-sequence follows Q(n) = Q(n − Q(n−1)) + Q(n − Q(n−2)). It is unknown whether it is defined for every n, because a lookup could one day fall outside the sequence. This note moves each lookup by a random whole number of size at most n^ε, with 1/2 < ε < 0.8858. For this randomised rule, every sufficiently long start whose values are close enough to n/2 continues for ever with probability near 1. The distance |2Q(n) − n| then grows no faster than about n^0.886, the exponent predicted for the original sequence by Cloitre's heuristic model. The random shifts supply the independence that nobody can prove for the original rule, so the method does not transfer to it.

## Exact statement
**The rule.** Let Q(1), …, Q(L) be given positive integers. For n > L,

Q(n) = Q(n − Q(n−1) + ξ_n) + Q(n − Q(n−2) + ξ_{n−1}).

- The ξ_n are independent. ξ_n is uniform on all integers from −R(n) to R(n), with R(n) = ⌊n^ε⌋. ξ_L is any fixed integer in its range.
- Each shift is used twice: in the first lookup of step n and in the second lookup of step n+1. In the original rule these two places are always neighbours, and sharing the shift keeps them so.
- The process *dies* if a lookup falls outside [1, n−1]. With all shifts 0 this is Hofstadter's rule.
- D(n) = 2Q(n) − n measures twice the distance from n/2. λ = 2+√2 and β* = ½log₂λ = 0.88577….

**Theorem A (survival, any start close to n/2).** Let ½ < ε < β* and 0 < κ ≤ 0.1. There are L₀, C and c > 0, depending on ε and κ only, such that the following holds for every L ≥ L₀ and every fixed start of positive integers Q(1..L) with |D| ≤ m on [1, L] and 1 ≤ m ≤ L^{1−κ}. With probability at least 1 − L^{−c}, Q(n) is defined for all n, and for all n > L

|D(n)| ≤ C×max(m, L^ε)×(n/L)^{β*}×n^{κ/4} ≤ n^{1−κ/2}.

**Corollary.** On the event of Theorem A, almost surely limsup log|D(n)|/log n ≤ β*.

**Theorem B (growth from a random start).** Let in addition D(i) be independent and uniform on the integers of [−m, m] with the parity of i (adjusted for i < m+2 so that Q(i) ≥ 1), with L^{ε+κ} ≤ m ≤ L^{1−κ} (so ε+2κ ≤ 1). Let W₀ be the variance of D over [1, L] and W_k the variance over (2^{k−1}L, 2^kL]. Then with probability at least 1 − CL^{−c}, for **all** k ≥ 0 at once,

|W_{k+1}/W_k − (3 − ρ_k)| ≤ C L^{−c}, with ρ₀ = 0 and ρ_{k+1} = (ρ_k−1)/(3−ρ_k) → 1−√2.

So the variance grows per doubling by factors close to 3, 10/3, 17/5, …, within CL^{−c} of 2+√2 for large k. Also c₁λ^k m² ≤ W_k ≤ c₂λ^k m² with absolute constants: the spread of D grows like n^{β*}.

## What this does not show
- Nothing about the original rule, where every shift is 0.
- Nothing for shifts of size √n or less (ε ≤ ½). The method stops there, see section 7 of the proof.
- L₀ is not computed and is astronomically large. The theorem certifies no concrete start, and simulations can illustrate it but not test it at that size.
- Probability near 1, not certainty. The start must be long and close to n/2, unlike Hofstadter's start 1, 1.
- Exact convergence of the variance ratio to 2+√2 for a fixed L.

## Related work and other names
Search terms: Hofstadter Q-sequence, meta-Fibonacci sequence, nested recurrence, self-referential recursion, well-definedness, "does Q(n) die", weak death, stochastic or noisy perturbation.

- **Q plus (−1)^n.** Mantovanelli ([arXiv 2603.29622](https://arxiv.org/abs/2603.29622), computer-assisted) and Cloitre ([arXiv 2604.06237](https://arxiv.org/abs/2604.06237)) prove that this variant is defined for all n. It is deterministic and starts short, and it becomes orderly enough to describe by finitely many patterns. The rule here is random and stays irregular. Neither result implies the other.
- **The exponent.** Pinn ([chao-dyn/9803012](https://arxiv.org/abs/chao-dyn/9803012)) measured the spread of Q as about n^0.88. The value 0.8858 and the factor √(2+√2) per doubling are from a heuristic model in Cloitre's [October 2026 talk](https://sites.math.rutgers.edu/~zeilberg/expmath/cloitre2026.pdf).
- **Randomised Hofstadter rules.** None was found in four web searches and the papers at hand (December 2026). This is not a claim of novelty.

## Main idea
1. Write the rule for D. It becomes a stable linear filter fed by the two values read, so D(n) is a weighted sum of recent reads with quickly fading weights.
2. The shift makes each pair of neighbouring values read a uniform draw from a window of about 2n^ε places, given everything before. This is the only use of randomness.
3. Whatever windows the sequence steers itself to, the local variance grows by at most 2+√2 = 3.414 per doubling. Survival needs less than 4.
4. Rare extreme values could still kill it. A high moment, averaged over windows, shows that two of them are almost never read close together once ε > ½. A single one grows by at most 1.33 per doubling, less than the typical spread (1.85), so it fades into the crowd.
5. All bounds hold until the first time one of them fails. The chance that any ever fails sums to a small number.

## What failed on the way
- **Shifts by even numbers only.** This keeps odd and even positions apart. A difference between the two classes can then grow by a factor of up to 2 per doubling, which is critical, and the proof needed an unproved assumption to exclude it. Shifts by any integer remove the problem.
- **Counting extreme values per window.** The bound on the count gains a factor log n with every doubling. Replacing the count by a windowed p-th moment, with p large and fixed, removed this.
- **Small shifts, down to C log³ n, by even numbers.** Here survival was only reduced to two unproved conditions, on extreme values and on parity. Simulations showed no sign that either fails.
- **The original rule.** Without shifts, one would have to show that the values read are on average unrelated to the current state of the sequence. Measurements support this and no proof was found.

## Open questions, and where to look for an error
- Can ε be taken at or below ½? Down to a bounded shift?
- Is there an argument that uses randomness in the start only?
- **Check first:** the concentration of p-th moments and the stopping time (sections 2 and 4), intervals that contain L (section 2), the order in which constants are chosen, and the stopping argument for lower bounds in section 6, which was repaired after the check.

If you find a mistake, please open an issue. The note will be corrected or marked as withdrawn, not deleted.

## How to check it
```
python3 code/hofstadter-q-random-shifts/check_b.py
```
Needs Python 3 with numpy, and gcc. It runs in seconds and ends with `ALL PASS`. It checks the constants, the exact identities and a small simulation. It does not check the probabilistic argument.

# Full proof
Matrix inequalities are in the Loewner order. C denotes constants that may change from line to line. "Draw" means the pair of values read through one shift, and "big draw" an unusually large one.

### 1. Setting

a_n = n − Q(n−1) = (n+1−D(n−1))/2 and p_n = a_n + ξ_n. The second read is a_{n−1}+1+ξ_{n−1} = p_{n−1}+1. Adding up 2Q = D + position gives exactly

(1.1) D(n) + ½D(n−1) + ½D(n−2) = X_n + Y_n + 3/2, with X_n = D(p_n) + ξ_n and Y_n = D(p_{n−1}+1) + ξ_{n−1}.

**Draws.** Put Z_i = (X_i, Y_{i+1}) = (D(p_i)+ξ_i, D(p_i+1)+ξ_i), and let F_i be generated by ξ_{L+1..i}. Let I_i = [a_i−R(i), a_i+R(i)]. If I_i ∪ (I_i+1) ⊂ [1, i−1], then given F_{i−1} the draw Z_i is uniform over p ∈ I_i of (D(p)+p−a_i, D(p+1)+p−a_i). **This is the only use of the jitter.**

**Pairs.** V_n = (D(n), D(n+1)). With h_{−1} = 0, h₀ = 1, h_k = −½(h_{k−1}+h_{k−2}), |h_k| ≤ 1.07×2^{−k/2} and T_j = [[h_j, h_{j−1}],[h_{j+1}, h_j]] (j ≥ −1), the solution formula is, for n ≥ L,

(1.2) V_n = B_n + Σ_{i=L+1}^{n+1} T_{n−i} Z_i, where |B_n| ≤ C + C(m+R(L))2^{−(n−L)/2}.

**Norm.** Σ* = ½[[1, 1−√2],[1−√2, 1]] and N(z)² = zᵀΣ*^{−1}z = (1+√2)(x²+y²) + 2xy. Facts used (matrix inequalities are in the Loewner order):

- (N1) 𝓛(Σ) := Σ_j T_jΣT_jᵀ is monotone, and 𝓛(Σ*) = λΣ*. Monotone, because Σ ≤ Σ′ gives TΣTᵀ ≤ TΣ′Tᵀ. To compute it, note that 𝓛(Σ) is the covariance of (u_n, u_{n+1}) for the stationary filter u_n = −½u_{n−1} − ½u_{n−2} + X_n + Y_n driven by independent pairs (X_n, Y_{n+1}) with covariance Σ. Let v be the mean of the two variances in Σ and w the covariance. The input X_n + Y_n has variance 2v and lag-one covariance w, and no other covariances. The sums A_j = Σ_i h_i h_{i+j} are A₀ = 3/2 and A₁ = A₂ = −½. So Var u_n = 2vA₀ + 2wA₁ = 3v − w and Cov(u_n, u_{n+1}) = 2vA₁ + w(A₀+A₂) = w − v. Hence 𝓛: (v, w) → (3v−w, w−v), with equal diagonal entries. The eigenvalues are 2±√2 (and 0), and the top eigenvector is v = 1, w = 1−√2.
- (N2) zzᵀ ≤ N(z)²Σ* (Cauchy–Schwarz).
- (N3) ‖T_j‖_N ≤ g := 1.3202 for all j, and ‖T_j‖_N ≤ C2^{−j/2}. Note g < √λ = 1.8478.
- (N4) g_p := Σ_j‖T_j‖_N^p satisfies g_p ≤ 0.68×λ^{p/2} for p ≥ 4, since g₄/λ² = 0.679 and each ‖T_j‖_N/√λ < 1.

**Constants.** ν = (ε−½)/4. Fix p ≥ max(40, 4/κ) and θ = (½+ν)/p. Then θ ≤ κ/4 and θ ≤ 0.015, and

(1.3) **2pθ = 1+2ν > 1, and pθ = ½+ν = ε − 3ν < ε.**

This double inequality is the heart of the proof and the reason for ε > ½. Let c > 0 be small depending on ε, κ, in particular c ≤ (β*−ε)/2. C denotes constants depending on ε, κ, p. J = J(n) = ⌈8log₂n⌉.

### 2. The bounds that propagate

M = C×max(m, L^ε), with C such that N(V_n) ≤ M for n ≤ L (|D(L+1)| ≤ 3m+2R(L+1)+2). Note M ≤ CL^{1−κ}. Define s(x) = A(x) = S(x) = M for x ≤ L, and for x > L

- s(x) = ΓM×h(x)×(x/L)^{β*}, with h(x) = exp(K₀(1−(x/L)^{−c})) ∈ [1, e^{K₀}],
- A(x) = A₀M×(x/L)^{β*−c},
- S(x) = Λ₀×x^θ×s(x).

The constants are chosen in the order A₀, Γ ≥ A₀, A_p, Λ₀, K₀, then L₀. An interval K = [x₀, y] of integers is **admissible** if |K| ≥ R(y). The bounds are:

- (E1) |mean_K D| ≤ A(y),
- (E2) mean_K V_nV_nᵀ ≤ s(y)²Σ*,
- (E3) mean_K N(V_n)^p ≤ A_p s(y)^p,
- (E4) N(V_y) ≤ S(y).

It suffices to prove (E1)–(E3) for |K| ≤ 2R(y)+2: a longer interval splits into admissible ones of such lengths, the bounds are averages, and A and s are nondecreasing.

Here s is only an upper bound for the local spread, so the start need not be random. For x ≤ L all four bounds hold trivially, by (N2).

**Stopping.** Let τ be the first n at which one of the bounds, for data in [1, n], fails. Below, the draws after τ are replaced by 0, so all bounds may be used at every draw. {τ ≥ i} is F_{i−1}-measurable.

**Reads.** By (E4), |D(n−1)| ≤ S(n) for n ≤ τ. So all reads of step n, and the intervals I_n and I_n+1, lie in n/2×[1−ω, 1+ω] with

ω(n) = C(S(n)+R(n))/n ≤ C e^{K₀} L^{θ−κ}(n/L)^{−(1−β*−θ)} + Cn^{ε−1} ≤ L^{−c}(n/L)^{−c}.

They are inside [1, n−3], so the process does not die before τ. The intervals I_n and I_n+1 are admissible, having 2R(n)+1 points at positions below n. Let z = z(x) = ⌊(1+ω)x/2⌋, a fixed number, with ω increased by O(J/x) if needed. No step in x−J..x+1 reads beyond z, and the bounds at all these reads are at most their values at z. Two cases:

- **z ≤ L.** Everything read is bounded by M, and R ≤ CM. The new bounds follow if A₀, Γ, Λ₀ are large.
- **z > L.** Then (2.1) s(x)/s(z) ≥ √λ×exp(c′K₀(x/L)^{−c}) with c′ > 0. The factor (1+ω)^{−β*} is absorbed. Also A(x)/A(z) ≥ 2^{β*−c}(1−o(1)) > 1.7, and A(z)/s(z) + R(x)/s(z) ≤ C(x/L)^{−c}, since M ≥ L^ε and c < β*−ε.

An interval containing L is treated by adding the sums over its two parts. The old part is bounded pointwise by M, and the concentration errors below are relative to R(y) ≤ |K|, whatever the length of the new part.

### 3. (E1): only a gain-1 channel

Sum (1.1) over K. The left side is 2Σ_K D + O(S). On the right, Σ_K(X_n+Y_n) = Σ_K(X_n+Y_{n+1}) + O(S+R). Since Eξ_n = 0 and ξ_n runs over consecutive integers,

E[X_n+Y_{n+1} | F_{n−1}] = mean_{I_n}D + mean_{I_n+1}D, of size ≤ 2A(z).

**No alternating component can enter.** Both coordinates of the draw are averages over full intervals containing both parities. For D = (−1)^p α, each is at most α/(2R+1), wherever a_n lies. The parity of p is equally mixed in the pair, so the pair structure does not reintroduce it. Therefore

|mean_K D| ≤ A(z) + 3/4 + (martingale average) + C(S+R)/R(y).

By Azuma, with increments ≤ C(S(z)+R), the martingale average is ≤ C(S+R)×y^{ν/2}/√R(y) ≤ y^{−0.15}s(z), except with probability e^{−y^{ν/2}}. With (2.1) for A, and since y^{−0.15}s(z) ≤ L^{−c}A(z), this is ≤ A(y). ∎(E1)

For a deterministic start the mean may be as large as m, but it does not grow, while s grows by 1.848 per doubling. That is why any hugging start is allowed.

### 4. (E2) and (E3): second and p-th moments over windows

Write μ_i = E[Z_i | F_{i−1}], so |μ_i| ≤ 2A(z). Then V_n = M_n + r_n, where M_n = Σ_{n−J<i≤n+1} T_{n−i}(Z_i−μ_i). The rest r_n collects B_n, the predictable part and the draws before n−J. For z > L, N(r_n) ≤ C A(z) + C ≤ C(x/L)^{−c}s(z).

**Conditional second moment.** Given F_{i−1}, E Z_iZ_iᵀ ≤ (1+CR/s(z))²s(z)²Σ* by (E2) on I_i. By orthogonality of the martingale differences and (N1),

(4.1) E[M_nM_nᵀ | F_{n−J}] ≤ λ(1+CR/s(z))² s(z)²Σ*.

**Conditional p-th moment.** In a Euclidean norm, for every δ > 0 there is C_δ with

(4.2) |x+y|^p ≤ |x|^p + p|x|^{p−2}⟨x,y⟩ + C_δ|x|^{p−2}|y|² + (1+δ)|y|^p.

(If |x| ≤ η|y| with η small, the last term suffices. Otherwise use Taylor's formula.) Apply this to the partial sums of M_n in order of i. The linear term has conditional mean 0. With j = n−i, E[N(T_j(Z_i−μ_i))² | F_{i−1}] ≤ C2^{−j}s(z)². By Young's inequality with weights δ2^{−j/4}, the third term is at most Cδ2^{−j/4}|x|^p + C′_δ2^{−j/4}s(z)^p. The fourth has mean at most (1+δ)‖T_j‖_N^p(1+δ)A_p s(z)^p, for A_p large enough to absorb μ_i and ξ_i. Multiplying up,

(4.3) E[N(M_n)^p | F_{n−J}] ≤ [(1+Cδ)g_pA_p + C_δ] s(z)^p.

**Concentration.** Use the one value J = J(y) for all of K. Split K into J+2 residue classes. Inside a class, the M_n use disjoint, ordered blocks of draws, so f(M_n) minus its conditional mean is a martingale difference sequence. By (E4), N(M_n) ≤ C(S(z)+R) ≤ Cy^θs(z). Freedman's inequality uses (range b) and (conditional variance ≤ b×E|f|).

- For f = the entries of M_nM_nᵀ: b = Cy^{2θ}s², and the error y^{−ν}s² relative to R(y) terms fails with probability ≤ exp(−c y^{ε−2ν−2θ}/J²).
- For f = N(M_n)^p: b = Cy^{pθ}s^p, and a unit error s^p fails with probability ≤ exp(−c y^{ε−pθ}/J²) = exp(−c y^{3ν}/J²), by (1.3).

**(E2).** With ρ = C(x/L)^{−c} bounding the ratio N(r_n)/s(z), (a+b)(a+b)ᵀ ≤ (1+ρ)aaᵀ + (1+1/ρ)bbᵀ gives

mean_K V_nV_nᵀ ≤ λ×exp(C(y/L)^{−c})×s(z)²Σ*.

By (2.1) this is ≤ s(y)²Σ* if K₀ is large. The errors y^{−ν} are smaller than (y/L)^{−c} once c ≤ ν.

**(E3).** By Minkowski's inequality in L^p, (mean_K N(V_n)^p)^{1/p} ≤ ([(1+Cδ)g_pA_p + C_δ + 1]^{1/p} + C)×s(z). By (N4), g_p^{1/p} < √λ×0.68^{1/p}. So for δ small and then A_p large, the bracket is < √λ×A_p^{1/p}. ∎

### 5. (E4): never two big draws

Call the draw Z_i **big for n** if n−J < i ≤ n+1 and N(Z_i) > n^θs(z). By (E3) on I_i, P(big | F_{i−1}) ≤ Cn^{−pθ}. Conditioning successively,

P(two or more draws are big for n) ≤ CJ²n^{−2pθ} = CJ²n^{−1−2ν}.

**This is summable over n > L**, with sum ≤ CL^{−2ν}log²L. Outside this event, (1.2) gives

N(V_n) ≤ g×(S(z)+CR) + Σ_j‖T_j‖_N×n^θs(z) + (draws before n−J: ≤ n^{−3}S) + |B_n| ≤ g×S(z) + C n^θs(z).

The first term is the single big draw, whose pair is multiplied by one T_j. This bounds the pair, not only the coordinate. Since S(n)/S(z) ≥ √λ(1−o(1)) > 1.84 > g = 1.3202, the right side is ≤ S(n) = Λ₀n^θs(n) for Λ₀ large. ∎(E4)

No count of big values is propagated. (E3) says that values above n^θs have density at most Cn^{−pθ} in every window, and (E4) keeps the p-th powers below n^{pθ} ≪ R, which is what (E3) needs for concentration. The two bounds support each other exactly when ½ < pθ < ε.

**End of proof of Theorem A.** Before τ all bounds hold. The probability that a bound fails at some n > L is at most CL^{−2ν}log²L + Σ_{y>L}Cy^{ε+1}exp(−y^{c}) ≤ L^{−c}. So τ = ∞ with probability ≥ 1−L^{−c}, and |D(n)| ≤ S(n) ≤ C max(m,L^ε)n^θ(n/L)^{β*}, with θ ≤ κ/4. Since max(m,L^ε) ≤ L^{1−κ} and β* ≤ 1−κ, this is ≤ Cn^{1−3κ/4} ≤ n^{1−κ/2}. ∎

**Proof of the corollary.** Given ε and κ′ < κ, restart at N = 2^k. The whole past [1, N] is then a fixed start with |D| ≤ CN^{1−κ/2}, where C absorbs the first start, and ξ_N is given. This satisfies the hypothesis for N^{κ′} for every small κ′ ≤ κ/3. Theorem A then gives |D(n)| ≤ C_N n^{β*+κ′/4} for all n > N, except with probability N^{−c(κ′)}. These are summable over k, so almost surely the bound holds from some N on. Let κ′ → 0. ∎

### 6. Theorem B

Now M is of order m, all start window means at positions ≥ L/3 are ≤ mL^{−c} (Hoeffding; nothing lower is read), and R(L)/m ≤ L^{−κ}. Repeat §3 with A(x) = CL^{−c}M(x/L)^{β*−c}. All relative errors in §4 become ≤ e(x) := CL^{−c}(x/L)^{−c}, and they now hold in both directions, because (4.1) becomes an identity up to such errors.

**Stopping, for lower bounds.** With draws set to 0 after τ, the conditional covariance could fall below its target when τ lies inside the memory window. So for Theorem B let τ also include the first failure of the Claim below, and after τ replace each draw by an independent, bounded, mean-zero pair with covariance U_k, k being the level read. All estimates then hold in both directions up to and beyond τ, and as before τ = ∞ with probability ≥ 1−CL^{−c}. With this,

(6.1) E[M_nM_nᵀ | F_{n−J}] = E[Σ_iT_{n−i}×(mean_{I_i}VVᵀ)×T_{n−i}ᵀ | F_{n−J}] + O(e(n)s(z)²)Σ*.

Let U₀ = (m²/3)×Id and U_{k+1} = 𝓛(U_k). On matrices with equal diagonal v and off-diagonal w, 𝓛 is (v, w) → (3v−w, w−v), so (U_{k+1})₁₁/(U_k)₁₁ = 3−ρ_k, and U_k is between constant multiples of λ^km²Σ*.

**Regular positions.** Let w₀ = 0 and w_{k+1} = w_k + C sup_{n≥2^kL}ω(n) + CL^{−c}. Here the last term is replaced by a geometric sequence with sum CL^{−c}, so sup w_k ≤ CL^{−c}. Call x k-regular if 2^{k−1}L(1+w_k) ≤ x ≤ 2^kL(1−w_k), and for k = 0 if L/3 ≤ x < L. If n is (k+1)-regular, all intervals read in steps n−J..n+1 are k-regular.

**Claim.** For every admissible K of k-regular positions, −η_kλ^km²Σ* ≤ mean_K VVᵀ − U_k ≤ η_kλ^km²Σ*, with η_k ≤ CL^{−c}.

For k = 0 this is Hoeffding's inequality (the products D(p)D(p+1) are 1-dependent). For the step, the conditional covariances of a (k+1)-regular window are 𝓛 applied, term by term, to matrices within ±η_kλ^km²Σ* of U_k. By (N1) the result is within ±η_kλ^{k+1}m²Σ* of U_{k+1}, whichever windows the path visits. Concentration and the remaining errors add e(2^kL). So η_{k+1} ≤ η_k + Ce(2^kL), and the sum converges to CL^{−c}.

Cut the k-regular part of block k into admissible intervals. The irregular part is a fraction ≤ CL^{−c} of the block and has mean square ≤ Cλ^km² by (E2). The block mean is ≤ CL^{−c}λ^{k/2}m by (E1). Hence W_k = (U_k)₁₁(1+O(L^{−c})) for all k. ∎

### 7. Limits of the method

- **ε > ½.** With J₀ big draws allowed per memory, the requirement is (J₀+1)pθ > 1 and pθ < ε, that is ε > 1/(J₀+1). But two big draws can raise the maximum by 2.2248 per doubling in any norm (`check_b.py`), above 1.8478 and even above 2. Going below ½ needs a proof that the path seldom returns to windows holding the largest values.
- **Polylog threshold.** With second moments only (p = 2), (1.3) would need θ > ¼, and the bound n^{β*+¼} is useless. With a count of values above K×s×√log n, one big value produces up to order log n affected values, so the count bound multiplies by log n per doubling unless levels are graded. The p-th moment is that grading.
- **ε < β\*.** This is used in R/s → 0. For larger ε the jitter itself drives D.
- **m ≤ L^{1−κ}** rather than m ≤ cL. The factor n^θ in S costs this. The tail bound is polynomial, not √log n.
- **True rule.** (1.1) without ξ, (1.2) and (N1)–(N4) hold. The conditional law of a draw, hence §§3–6, does not.
- L₀ is not computed and is astronomically large (p ≥ 40). The simulation illustrates the statements, and does not test the constants.

### 8. Simulation

R is refreshed every 64 steps. Random start, L = 32768, m = 2000, 5 seeds, 12 doublings, n ≤ 1.3×10⁸. "window mean" and "alternating" are the largest |mean D| and |mean (−1)ⁿD| over disjoint windows of 2R+1, in units of σ. sup is max N(V_n)/σ.

| ε | block | R | ratio (sd) | model 3−ρ | ρ₁ | window mean | alternating | sup |
|---|---|---|---|---|---|---|---|---|
| 0.55 | 1 | 445 | 3.459 (.030) | 3 | −0.333 | 0.037 | 0.071 | 8.3 |
| | 6 | 2998 | 3.430 (.007) | 3.4141 | −0.413 | 0.012 | 0.038 | 9.2 |
| | 12 | 29532 | 3.4176 (.0006) | 3.4142 | −0.4142 | 0.005 | 0.013 | 11.0 |
| 0.65 | 1 | 1350 | 4.171 (.061) | 3 | −0.287 | 0.024 | 0.023 | 8.3 |
| | 6 | 12854 | 3.489 (.005) | 3.4141 | −0.401 | 0.006 | 0.015 | 9.4 |
| | 12 | 191900 | 3.4258 (.0007) | 3.4142 | −0.4124 | 0.002 | 0.005 | 10.4 |
| 0.75 | 1 | 4093 | 10.22 (.10) | 3 | −0.150 | 0.011 | 0.009 | 9.2 |
| | 6 | 55107 | 3.702 (.004) | 3.4141 | −0.368 | 0.002 | 0.005 | 10.1 |
| | 12 | 1246973 | 3.4868 (.0008) | 3.4142 | −0.4023 | 0.001 | 0.001 | 10.7 |

No run died. The first ratios are far from 3 because R is not small against m here, and m is not small against L. The excess in the first ratio is 2×mean(R²)/m² + a×m/L. The first term is the exact contribution of ξ. The second comes from the block edges. Four runs with different (L, m) give the same a = 5.35–5.90 (`check_b.py`). In the regime of Theorem B (L = 2²⁰, m = 30000, ε = 0.55) the ratios are 3.177, 3.354, 3.409, 3.423, 3.423, 3.419, 3.421, 3.419.

Deterministic starts (constant D = m, runs of ±m, Alkan's start; one seed each) also survive all 12 doublings, with last ratios 3.4200, 3.4175 and 3.4196. For D = m the mean stays near m while σ grows, so mean/σ falls from 6.4 to 0.005, as §3 says.

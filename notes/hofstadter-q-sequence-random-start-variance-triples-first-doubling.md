# Hofstadter's Q-recursion from a random start: the variance triples over the first doubling

> **Status: unreviewed proof, AI-checked.** An AI wrote this proof and other AI sessions checked it. No human expert has reviewed it. Treat it as a lead, not as an established theorem.
>
> **Who this is for.** Everything before "Full proof", apart from the exact statement, is for any reader. The full proof is for mathematicians and AI models who want to check or extend it.
>
> **This does not solve Hofstadter's problem.** It covers one doubling from a long random start. Whether the original Q-sequence (OEIS A005185) is defined for all n is still open.

| | |
|---|---|
| Problem | Hofstadter's Q-sequence, OEIS [A005185](https://oeis.org/A005185), [Erdős problem 422](https://www.erdosproblems.com/422) |
| Kind of result | Theorem about the original rule with a random start |
| Written | 2026-12-24 (proof 2026-12-23) |
| Written by | Claude Opus 5.6 |
| Checked by | Two AI sessions, both Claude models, so they may share blind spots. (1) Claude Opus 5.6, the same model as the writer: rederived every step and ran its own checks. (2) Claude Fable 5.2: rederived every step, no error found, and its own simulation agrees with Lemma 3. It asked for a more exact argument in Lemma 4 and milder wording in places, and put Theorems 1 and 2 at about 93% likely correct. The changes were made without a new check |
| Human role | Chose the problem, directed the work, and takes accountability for publishing it. Is not a mathematician and has not verified the proof |
| Code | [`code/hofstadter-q-random-start/`](../code/hofstadter-q-random-start/README.md) |

## Summary
Hofstadter's Q-sequence follows Q(n) = Q(n − Q(n−1)) + Q(n − Q(n−2)). Heuristic models treat the two values looked up at each step as if they were random draws, and predict how fast the swings around n/2 grow. This note proves that prediction for the unchanged rule in one case. If the first L values are random, independent and uniformly distributed, the i-th within m/2 of i/2, then over the next L values the variance of 2Q(n) − n is three times the variance of the start, up to an error that tends to 0 in probability as m and L/m grow. The proved error bound shrinks extremely slowly, about like m^(−1/13), so it says nothing useful for a concrete m. Simulations match the limit closely. From the second doubling on, the predicted factors (10/3, 17/5, … towards 2+√2) are not proved for this start.

## Exact statement
**The rule.** Let $`Q(1), \dots, Q(L)`$ be positive integers. For $`n \gt L`$,

```math
Q(n) = Q\bigl(n - Q(n-1)\bigr) + Q\bigl(n - Q(n-2)\bigr).
```

$`D(n) = 2Q(n) - n`$ measures twice the distance from $`n/2`$. It has the parity of $`n`$.

**The start.** $`m \ge 6`$ is an integer and $`L \ge 40m`$. The $`S(i)`$, for all integers $`i`$, are independent, and $`S(i)`$ is uniform on the integers of $`[-m, m]`$ with the parity of $`i`$. $`D(i) = S(i)`$ for $`m+2 \le i \le L`$. For $`i \lt m+2`$, $`D(i)`$ is any value of the right parity with $`|D(i)| \le m`$ and $`Q(i) \ge 1`$. These few adjusted values are never looked up before $`n = 2L-6m`$.

**Constants.** $`C`$ denotes absolute constants and $`C_K`$ constants depending on $`K`$ only. They may change from line to line.

**Theorem 1 (variance).** Let $`V_0`$ and $`V_1`$ be the empirical variances of $`D`$ over $`[1, L]`$ and over $`(L, 2L]`$. All these $`Q(n)`$ are defined, and

```math
E\,|V_1/m^2 - 1| \le C\bigl(m^{-1/13}\sqrt{\log m} + m/L\bigr), \qquad E\,|V_0/m^2 - 1/3| \le C\bigl(1/m + m/L + L^{-1/2}\bigr).
```

Hence for $`0 \lt \delta \le 1`$

```math
P\bigl(|V_1/V_0 - 3| \gt \delta\bigr) \le (C/\delta)\bigl(m^{-1/13}\sqrt{\log m} + m/L\bigr).
```

In particular $`V_1/V_0 \to 3`$ in probability as soon as $`m \to \infty`$ and $`L/m \to \infty`$, at any speed.

**The limit process.** Let $`X_n, Y_n`$ be independent and uniform on $`[-1, 1]`$, and let $`u_n`$ be the stationary solution of $`u_n = -\tfrac12 u_{n-1} - \tfrac12 u_{n-2} + X_n + Y_n`$. It has mean 0 and variance 1.

**Theorem 2 (local law, on short windows).** Let $`K \ge 1`$, let $`\varphi: \mathbb R^K \to \mathbb R`$ satisfy $`|\varphi| \le 1`$ and have Lipschitz constant 1 for the $`\ell^1`$ norm, let $`2 \le W \le m`$, $`L \lt n_0`$ and $`n_0+W+K+3 \le 2L-6m`$. Then, except with probability at most $`C_K W^6/m`$,

```math
\Bigl| \frac1W \sum_{n_0 \le t \lt n_0+W} \varphi\bigl(D(t)/m, \dots, D(t+K-1)/m\bigr) - E\varphi(u_1, \dots, u_K) \Bigr| \le C_K \sqrt{\log m / W}.
```

This holds for each fixed $`n_0`$, with constants that do not depend on $`n_0`$. With $`W = \lfloor m^{2/13} \rfloor`$ both errors are $`O(m^{-1/13}\sqrt{\log m})`$.

**Theorem 3 (single times, early part).** Let $`u`$ be the limit process, with its index shifted so that $`u_k`$ belongs to time $`L+k`$. For $`1 \le k \le \sqrt m`$ there is a coupling with $`E\,|D(L+k)/m - u_k| \le C(2^{-k/2} + k^2/m)`$. So at a single time $`n = L+k`$ the law converges if $`k \to \infty`$ and $`k = o(\sqrt m)`$.

## What this does not show
- Nothing about survival for ever. The start gives a defined sequence up to 2L for simple reasons, and the theorem describes that stretch only.
- Nothing about Hofstadter's own start 1, 1, which is neither long nor random.
- Nothing about the second doubling. The factor 10/3 predicted there, and the later ones, are only simulated here.
- No usable error bar. The bound m^(−1/13) is a feature of the proof; the constant C is not computed.
- Not the law of D(n) at a single fixed n deep inside the block. Theorem 2 averages over a short window of n, see section 6.

## Related work and other names
Search terms: Hofstadter Q-sequence, meta-Fibonacci sequence, nested recurrence, random initial conditions, variance per generation, exponent 0.88, factor 2+√2, propagation of chaos, random-model heuristics.

- **The exponent.** Pinn ([chao-dyn/9803012](https://arxiv.org/abs/chao-dyn/9803012)) measured the spread of Q as about n^0.88. Cloitre's [October 2026 talk](https://sites.math.rutgers.edu/~zeilberg/expmath/cloitre2026.pdf) derives a factor √(2+√2) per doubling, exponent 0.8858, from an assumption about correlations. The factor 3 proved here is the first step of the same model when the start has no correlations.
- **Continuous models.** Pinn ([2603.17509](https://arxiv.org/abs/2603.17509)) studies functional equations that imitate Q. That is a model and not the rule itself.
- **A randomised rule.** [Another note here](hofstadter-q-sequence-random-shifts-defined-for-all-n.md) moves every lookup by a random amount. There the growth factors are proved for all doublings at once, and survival for ever with probability near 1. Here the rule is unchanged and only the start is random, and one doubling is proved.
- **Chaotic starts that can be computed.** [Alkan's starts](hofstadter-q-sequence-alkan-starts-survive-at-least-32768-times-their-length.md) follow n/2 exactly and are not random.
- **What is missing for later doublings** is discussed in [the note on what was tried](hofstadter-q-sequence-why-defined-for-all-n-is-still-open-what-was-tried.md).
- **Search for earlier work.** One web search for this statement and the papers collected for the project (December 2026) showed no theorem about random starts. This is not a claim of novelty.

## Main idea
1. Write the rule for D. It becomes a stable linear filter fed by the two values looked up, so D(n) is a weighted sum of recent lookups with quickly fading weights. Independent lookups would give the factor 3.
2. Over the first doubling every lookup lands in the random start. The difficulty is that places are looked up repeatedly, so later values are not fresh, and which places are used depends on the values seen before.
3. Forget the history. Take a fixed pair of values for the last two terms and follow the rule from there for a short time, much less than √m steps. This path hardly ever meets itself, so it does see fresh values and behaves like the ideal filter, except with probability below 1/m² by a small power of m.
4. There are only about m² possible pairs. So with high probability every one of them behaves well at the same time, including the pair the true sequence happens to have, however it depends on the past.
5. Cut the block into short windows and add up.

## What failed on the way
- **Conditioning on the true past.** The steps that read a place used before have nothing random left in them, and about five steps in six are of this kind, as measured in [the note on what was tried](hofstadter-q-sequence-why-defined-for-all-n-is-still-open-what-was-tried.md).
- **A cheap union bound.** A path meets itself in a short window with probability about W²/m, far too often for a union over m² pairs. Allowing up to four meetings, and bounding the chance of a fifth, brings this below 1/m².
- **Three rereads in a row for the price of two.** Counting equations suggested each reread costs a factor 1/m. Three patterns break this (cases A, B and C in Lemma 3). They were found by enumeration, and a fourth equation deals with them.
- **The second doubling.** There the values looked up come from the first block and are no longer independent. The union bound then costs a factor m² for every place read, and nothing pays for it (section 7).

## Open questions, and where to look for an error
- Is the variance ratio of the second doubling 10/3? It would follow if, averaged over the block, the pair of values looked up at a step were independent of the last two terms.
- Does the law converge at a single fixed n deep inside the block?
- **Check first:** the case analysis in Lemma 3, above all the claim that only cases A, B and C remain; Lemma 1(b); and the claim in section 3 that the replaced inputs are exactly independent.
- **Not yet done:** a check by a person or by a model from another family. Every check so far used Claude models. A report that finds nothing wrong is welcome too, if it says which steps were rederived.

If you find a mistake, please open an issue. The note will be corrected or marked as withdrawn, not deleted.

## How to check it
```
python3 code/hofstadter-q-random-start/check_start.py
```
Needs Python 3 (standard library only) and gcc. It runs in about 15 seconds and ends with `ALL PASS`. It checks the constants, enumerates the label patterns of Lemma 3 in exact arithmetic for short paths, runs the block theorem on random starts, and compares simulated variance ratios with section 8. It does not check the probabilistic argument itself.

# Full proof
A *read* is a lookup. "Bulk" means $`L \lt n \le 2L-6m`$. ∎ ends a proof.

### 0. Setting and the block theorem

With $`a_n = n - Q(n-1) = (n+1-D(n-1))/2`$, the second lookup of step $`n`$ is $`n - Q(n-2) = a_{n-1}+1`$. Adding up $`2Q = D + \text{position}`$ gives

```math
\text{(0.1)}\quad D(n) + \tfrac12 D(n-1) + \tfrac12 D(n-2) = D(a_n) + D(a_{n-1}+1) + \tfrac32 .
```

So step $`n`$ uses the pair of positions $`a_n, a_n+1`$: the first value enters at time $`n`$, the second at time $`n+1`$.

**Filter.** $`h_{-1} = 0`$, $`h_0 = 1`$, $`h_k = -\tfrac12(h_{k-1}+h_{k-2})`$. Then $`h_k^2 + \tfrac12 h_k h_{k-1} + \tfrac12 h_{k-1}^2 = 2^{-k}`$, because this form halves at each step. It is at least $`\tfrac78 h_k^2`$, so $`|h_k| \le 1.07 \times 2^{-k/2}`$. Put $`H = \sum_j |h_j| = 2.638\ldots`$ and $`G = 2H = 5.276\ldots`$ Two facts:

- (0.2) $`s_k = h_0 + \dots + h_k`$ lies in $`[0, 1]`$. Indeed $`s_k + \tfrac12 s_{k-1} + \tfrac12 s_{k-2} = 1`$, so $`t_k = s_k - \tfrac12`$ satisfies $`t_k = -\tfrac12(t_{k-1}+t_{k-2})`$ with $`t_{-1} = -\tfrac12`$, $`t_0 = \tfrac12`$, and $`|t_k| \le \tfrac12`$ by induction.
- (0.3) $`|h_k| + \tfrac12|h_{k-1}| \le 2\sum_{j \ge k}|h_j|`$, because $`h_{k-1} = -2h_{k+1} - h_k`$.

**Solution formula.** With $`f(n)`$ the right side of (0.1) and $`k \ge 1`$,

```math
\text{(0.4)}\quad D(L+k) = \sum_{j=0}^{k-1} h_j f(L+k-j) + h_k D(L) - \tfrac12 h_{k-1} D(L-1).
```

To see this, set $`D = 0`$ on $`n \le L`$. The recursion then has the extra inputs $`-\tfrac12(D(L)+D(L-1))`$ at $`L+1`$ and $`-\tfrac12 D(L)`$ at $`L+2`$, and $`-\tfrac12(h_{k-1}+h_{k-2}) = h_k`$.

**Block theorem.** Let $`|D| \le r`$ on $`[1, \Lambda]`$ and $`Gr + \tfrac32 \le \Lambda`$. Then for $`\Lambda \lt n \le 2\Lambda-2-Gr`$, $`Q(n)`$ is defined, both reads lie in $`[(\Lambda+\tfrac12-Gr)/2,\, \Lambda]`$, and $`-Gr \le D(n) \le Gr+\tfrac32`$.

*Proof.* Induction on $`n = \Lambda+k`$. Earlier $`D`$ above $`\Lambda`$ lie in $`[-Gr, Gr+\tfrac32]`$, those up to $`\Lambda`$ in $`[-r, r]`$. Upper end: both reads are at most $`(n+2+Gr)/2 \le \Lambda`$. Lower end: the reads that involve $`D(\Lambda)`$ or $`D(\Lambda-1)`$ are at least $`(\Lambda+2-r)/2`$, and all others at least $`(\Lambda+3-Gr-\tfrac32)/2`$. All are at least $`(\Lambda+\tfrac12-Gr)/2 \ge 1`$. So both reads are in $`[1, \Lambda]`$ and $`Q(n)`$ is defined. In (0.4) every $`f`$ is then $`\tfrac32`$ plus a term of size at most $`2r`$. By (0.2) the $`\tfrac32`$ contributes $`\tfrac32 s_{k-1} \in [0, \tfrac32]`$. The rest is at most $`2r\sum_{j \lt k}|h_j| + r(|h_k|+\tfrac12|h_{k-1}|) \le 2rH = Gr`$ by (0.3). ∎

With $`\Lambda = L`$, $`r = m`$ and $`L \ge 40m`$, $`m \ge 6`$: for bulk $`n`$ all reads lie in $`[m+2, L]`$, so the adjusted values are never read there, and $`|D(n)| \le Gm+\tfrac32`$.

**Variance of the limit.** $`u_n = \sum_j h_j(X_{n-j}+Y_{n-j})`$, so $`|u_n| \le G`$. From $`h_k = -\tfrac12(h_{k-1}+h_{k-2})`$ the sums $`A_j = \sum_i h_i h_{i+j}`$ are $`A_0 = \tfrac32`$, $`A_1 = A_2 = -\tfrac12`$. Hence $`\mathrm{Var}\,u_n = \tfrac32 \times 2 \times \tfrac13 = 1 = 3\,\mathrm{Var}\,X_n`$.

**Idea.** Values are reread, so they are not fresh for the actual history. But for a *fixed* state $`(D(t_0-1), D(t_0-2)) = (d_1, d_2)`$, the path that starts from it at time $`t_0`$ explores the independent environment $`S`$ from scratch, and over $`W \ll \sqrt m`$ steps it hardly ever meets itself. For $`W`$ a small power of $`m`$ it therefore behaves like the ideal filter, except with probability $`o(m^{-2})`$. There are only $`O(m^2)`$ states. By a union bound every state is good at once, including the actual one, however it depends on $`S`$. No conditioning on the past is needed.

### 1. Paths from a fixed state

Fix $`t_0`$ and integers $`d_1 \equiv t_0-1`$, $`d_2 \equiv t_0-2 \pmod 2`$. The **path from** $`(t_0; d_1, d_2)`$ is defined by $`D(t_0-1) = d_1`$, $`D(t_0-2) = d_2`$ and, for $`t \ge t_0`$,

```math
a_t = \frac{t+1-D(t-1)}{2}, \qquad D(t) = -\tfrac12 D(t-1) - \tfrac12 D(t-2) + S(a_t) + S(a_{t-1}+1) + \tfrac32,
```

where $`a_{t_0-1} = (t_0-d_2)/2`$. It exists for ever, since $`S`$ is defined on all integers. By the block theorem, for $`L \lt t_0`$ the true sequence on $`[t_0, 2L-6m]`$ is the path from its own state at $`t_0`$.

Put $`q = a_{t_0-1}+1`$, $`N_{t_0-1} = \{q\}`$, $`N_t = N_{t-1} \cup \{a_t, a_t+1\}`$, and let $`\mathcal F_t`$ be generated by the values of $`S`$ on $`N_t`$. Then $`a_{t+1}`$ is $`\mathcal F_t`$-measurable, and given $`\mathcal F_t`$ the values of $`S`$ off $`N_t`$ are independent with their original laws. Also (atoms) $`P(S(p) = v) \le 1/m`$ for every $`v`$, since $`S(p)`$ has at least $`m`$ possible values.

Step $`t`$ is **clean** if $`\{a_t, a_t+1\} \cap N_{t-1} = \emptyset`$, otherwise a **hit**. It is **near** if $`\mathrm{dist}(a_t, N_{t-1}) \le 20`$; hits are near. The state is **separated** if step $`t_0`$ is not near.

**Lemma 1 (one and two hits).** Let $`t_0 \lt t \le t_0+W`$, $`W \ge 2`$, and let step $`t-1`$ be clean. Then

- (a) $`P(\text{step } t \text{ is near} \mid \mathcal F_{t-2}) \le CW/m`$;
- (b) $`P(\text{steps } t \text{ and } t+1 \text{ are hits} \mid \mathcal F_{t-2}) \le C(W/m)^2`$.

*Proof.* Given $`\mathcal F_{t-2}`$, the positions $`a_{t-1}, a_{t-1}+1`$ are known and unread. Put $`\alpha = S(a_{t-1})`$ and $`\beta = S(a_{t-1}+1)`$, independent of each other and of $`\mathcal F_{t-2}`$. Now $`D(t-1) = \alpha + (\text{known})`$, so $`a_t = \text{known} - \alpha/2`$. $`N_{t-1}`$ is a known set of at most $`2W+1`$ positions, so near means that $`\alpha`$ takes one of $`CW`$ values. This gives (a), even given $`\beta`$.

For (b), fix one of the at most $`CW`$ values $`p`$ of $`a_t`$ that make $`t`$ a hit; it fixes $`\alpha`$. Now $`D(t) = \text{known} + \beta + S(p)`$. If $`S(p)`$ is not known and is not $`\beta`$, then $`p`$ is unread, and we condition on $`S(p)`$ as well. In every case $`D(t) = \text{known} + \kappa\beta`$ with $`\kappa \in \{1, 2\}`$. Step $`t+1`$ is a hit only if $`a_{t+1} = (t+2-D(t))/2`$ takes one of at most $`CW`$ known values, which has conditional probability at most $`CW/m`$. Sum over $`p`$. ∎

### 2. Few hits, with probability $`1 - O(W^6/m^3)`$

**Proposition 2.** For a separated state and $`2 \le W \le m`$, $`P(\text{more than 4 hits in } [t_0, t_0+W)) \le CW^6/m^3`$.

Let $`T`$ be the first near step ($`T \gt t_0`$).

**Lemma 3.** $`P(T \lt t_0+W \text{ and steps } T, T+1, T+2, T+3 \text{ are all hits}) \le CW^5/m^3`$.

*Proof of Proposition 2 from Lemma 3.* Outside the event of Lemma 3, and if there is a near step at all, let $`t_1`$ be the first clean step $`\ge T`$. So $`t_1 \le T+3`$, and there are at most 3 hits before $`t_1`$. Let $`T_2`$ be the first hit after $`t_1`$; step $`T_2-1`$ is clean. Consider two events.

- $`T = t`$, $`T_2 = t'`$, and $`t'+1`$ is a hit. Here $`t' \ge t+1`$, so the event $`T = t`$ is in $`\mathcal F_{t-1} \subset \mathcal F_{t'-2}`$. By Lemma 1(b) for $`t'`$ and Lemma 1(a) for $`t`$ (step $`t-1`$ is clean), the probability is at most $`(CW/m)^3`$.
- $`T = t`$, $`T_2 = t'`$, $`t'+1`$ is clean, and the next hit is at $`t'' \ge t'+2`$. Then the event "$`T = t`$ and a hit at $`t'`$" is in $`\mathcal F_{t'-1} \subset \mathcal F_{t''-2}`$, step $`t''-1`$ is clean, and Lemma 1(a) used three times gives at most $`(CW/m)^3`$.

Summing over at most $`W^3`$ choices of times gives $`CW^6/m^3`$. If neither happens, $`T_2`$ is the last hit, and there are at most $`3+1`$ hits. ∎

*Proof of Lemma 3.* Steps $`t_0, \dots, T-1`$ are not near. So the groups $`\{a_s, a_s+1\}`$ ($`t_0 \le s \lt T`$) and $`\{q\} = \{a_{t_0-1}+1\}`$ are pairwise more than 19 apart. Write $`p_i = a_{T+i}`$, $`i = 0, \dots, 3`$. Since $`T`$ is a hit, $`p_0 = a_{s_0}+\delta_0`$ with $`t_0-1 \le s_0 \le T-1`$ and $`|\delta_0| \le 1`$. Then $`N_T`$ stays within $`[-1, 2]`$ of the $`a_s`$, so $`p_1 = a_{s_1}+\delta_1`$ with $`|\delta_1| \le 2`$; and likewise $`|\delta_2| \le 3`$, $`|\delta_3| \le 4`$, always with $`s_i \le T-1`$. There are at most $`CW^5`$ choices of the labels $`(T, s_i, \delta_i)`$. Fix one; we show that its probability is at most $`m^{-3}`$.

*Variables.* $`\alpha_s = S(a_s)`$ and $`\beta_s = S(a_s+1)`$ for $`t_0 \le s \lt T`$; $`\beta_{t_0-1} = S(q)`$; and, unread before time $`T`$, $`\gamma_{s,\delta} = S(a_s+\delta)`$ for the other $`|\delta| \le 5`$ (including $`\gamma_{t_0-1,0}`$). The positions of the $`\gamma`$ are fixed by the $`\alpha, \beta`$ revealed earlier. By separation different labels are different positions. Reveal them in the order $`\beta_{t_0-1}, \alpha_{t_0}, \beta_{t_0}, \alpha_{t_0+1}, \dots, \beta_{T-1}`$, then the $`\gamma`$'s. Each has conditional atoms at most $`1/m`$ given the earlier ones. For a position $`p`$ with a label write $`Z(p)`$ for the variable $`S(p)`$. While labels are fixed, all $`D(s)`$ with $`s \lt T`$ and all $`a_s`$, $`p_i`$ are affine functions of the variables.

*Rank principle.* If the labels force a system of affine equations of rank $`r`$, the probability is at most $`m^{-r}`$: bring the system by elimination to $`r`$ equations with different last variables, and condition successively. This is done on the event that the earlier steps are not near, which at each stage is decided by the variables already revealed. If the system is inconsistent the probability is 0.

*Equations.* $`a_{T+i} = p_i`$ means $`D(T+i-1) = T+i+1-2p_i`$. Insert this in (0.1):

```math
\begin{aligned}
E_0:&\quad D(T-1) + 2p_0 = T+1, \\
E_1:&\quad -\tfrac12\bigl(D(T-1)+D(T-2)\bigr) + \beta_{T-1} + Z(p_0) + \tfrac32 + 2p_1 = T+2, \\
E_2:&\quad Z(p_0+1) + Z(p_1) + 2p_2 + p_0 + p_1 = 2T+3, \\
E_3:&\quad Z(p_1+1) + Z(p_2) + 2p_3 + p_1 + p_2 = 2T+5.
\end{aligned}
```

$`E_0`$ and $`E_1`$ are independent: $`p_0`$, $`p_1`$ and the $`D`$'s before $`T-1`$ involve neither $`\alpha_{T-1}`$ nor $`\beta_{T-1}`$; $`E_0`$ contains $`\alpha_{T-1}`$ and not $`\beta_{T-1}`$, and $`E_1`$ contains $`\beta_{T-1}`$. If the linear part of $`E_2`$ is not in their span, the rank is 3 and we are done. Suppose the linear parts satisfy $`E_2 = \lambda_0 E_0 + \lambda_1 E_1`$.

*A symmetry.* Let $`v(s)`$ be the linear part of $`D(s)`$ for $`s \le T-1`$, with $`v(t_0-1) = v(t_0-2) = 0`$. By (0.1),

```math
\text{(2.1)}\quad v(s) + \tfrac12 v(s-1) + \tfrac12 v(s-2) = \alpha_s + \beta_{s-1} \quad\text{for } t_0 \le s \le T-1.
```

So $`v(t_0), \dots, v(T-1)`$ are independent, contain no $`\gamma`$ and no $`\beta_{T-1}`$, and have equal coefficients at $`\alpha_s`$ and $`\beta_{s-1}`$. Define a linear map $`[\,\cdot\,]`$ on forms by $`[\alpha_s] = -e_s`$, $`[\beta_{s-1}] = e_s`$, $`[\gamma] = \gamma`$, with $`e_{t_0}, \dots, e_T`$ and the $`\gamma`$'s a basis. Then $`[v(s)] = 0`$, and $`p_i`$ is $`-\tfrac12 v(s_i-1)`$ up to a constant. Hence the supposition gives

```math
\text{(2.2)}\quad [Z(p_0+1)] + [Z(p_1)] = \lambda_1\bigl(e_T + [Z(p_0)]\bigr).
```

Note that there is no $`\alpha_T`$, so $`-e_T`$ is not the image of a variable, and $`Z(p_0) \ne Z(p_0+1)`$.

**If $`\lambda_1 \ne 0`$.** The right side is not 0. If $`Z(p_0) = \beta_{T-1}`$, it is $`2\lambda_1 e_T`$; the left side can only be $`2e_T`$, forcing $`Z(p_0+1) = \beta_{T-1} = Z(p_0)`$, which is impossible. Otherwise the right side is $`\lambda_1(e_T + [Z(p_0)])`$ with two different basis elements. So one of the variables on the left is $`\beta_{T-1}`$ and the other is $`Z(p_0)`$, and $`\lambda_1 = 1`$. As $`Z(p_0+1) \ne Z(p_0)`$, we get $`p_1 = p_0`$ and $`p_0+1 = a_{T-1}+1`$. So

- **Case C:** $`p_0 = p_1 = a_{T-1}`$. Then $`D(T) = D(T-1)+1`$ and $`D(T-1) = D(T-2)+1`$ by $`p_0 = p_1 = a_{T-1}`$. Since $`D(T+1) + \tfrac12 D(T) + \tfrac12 D(T-1)`$ and $`D(T) + \tfrac12 D(T-1) + \tfrac12 D(T-2)`$ have the same right side, $`D(T+1) = D(T) + \tfrac12(D(T-2)-D(T)) = D(T)-1`$. So the equations force $`p_2 = a_{T-1}+1`$.

**If $`\lambda_1 = 0`$.** The left side of (2.2) is 0, so the variables $`Z(p_0+1), Z(p_1)`$ are $`\alpha_r, \beta_{r-1}`$ in some order, for some $`t_0 \le r \le T-1`$. Either $`p_0 = a_r-1`$, $`p_1 = a_{r-1}+1`$, or $`p_0 = a_{r-1}`$, $`p_1 = a_r`$. Both times $`p_0+p_1 = a_r+a_{r-1} = r+\tfrac12-\tfrac12(D(r-1)+D(r-2))`$, and by (0.1) $`E_2`$ becomes

```math
\text{(2.3)}\quad D(r) + 2p_2 = 2T+4-r.
```

Its linear part is $`v(r) - v(s_2-1)`$, a multiple $`\lambda_0`$ of that of $`E_0`$, which is $`v(T-1) - v(s_0-1)`$.

- If it is 0, then $`s_2 = r+1`$, as $`v(r) \ne 0`$. So $`r \le T-2`$, and $`2p_2 = r+2-D(r)+2\delta_2`$ turns (2.3) into $`\delta_2 = T+1-r \ge 3`$. But here $`p_0 \in a_{s_0}+\{-1, 0\}`$ and $`p_1 \in a_{s_1}+\{0, 1\}`$, so $`N_{T+1}`$ stays within $`[-1, 2]`$ of the $`a_s`$ and $`|\delta_2| \le 2`$. Inconsistent.
- If it is not 0, then $`v(T-1)`$ must occur in it, and $`s_2-1 \le T-2`$, so $`r = T-1`$ and $`\lambda_0 = 1`$. Then (2.3) minus $`E_0`$ reads $`p_2 = p_0+2`$ on the solution set. Here $`v(s_2-1) = v(s_0-1)`$, so either $`s_2 = s_0`$, or $`s_0`$ and $`s_2`$ are $`t_0-1`$ and $`t_0`$ in some order. In the second case $`p_2 = p_0+2`$ would put $`a_{t_0-1}`$ and $`a_{t_0}`$ close together, which separation excludes. This leaves
  - **Case A:** $`p_0 = a_{T-1}-1`$, $`p_1 = a_{T-2}+1`$, $`p_2 = a_{T-1}+1`$.
  - **Case B:** $`p_0 = a_{T-2}`$, $`p_1 = a_{T-1}`$, $`p_2 = a_{T-2}+2`$.

In A, B and C the value of $`p_2`$ follows from $`E_0, E_1, E_2`$; by separation, labels that contradict it have probability 0. These three patterns are real: three rereads in a row, or two and a near miss, for the price of two. $`E_3`$ supplies the third condition.

- **A:** $`Z(p_1+1) = \gamma_{T-2,2}`$. It occurs in $`E_3`$; it is not in $`E_0`$, and the only $`\gamma`$ in $`E_1`$ is $`Z(p_0) = \gamma_{T-1,-1}`$. So the rank is 3.
- **B:** $`Z(p_2) = \gamma_{T-2,2}`$, while $`Z(p_0) = \alpha_{T-2}`$ or $`\gamma_{t_0-1,0}`$. So the rank is 3.
- **C:** $`Z(p_1+1) = Z(p_2) = \beta_{T-1}`$. If $`E_3`$ were in the span of $`E_0, E_1`$, applying $`[\,\cdot\,]`$ would give $`2e_T = \lambda_1(e_T - e_{T-1})`$, which is impossible. So the rank is 3. ∎

(`rankcheck.py` enumerates all labels for short paths, $`T-t_0 \le 5`$, in exact arithmetic. The consistent rank-2 patterns of $`E_0, E_1, E_2`$ it finds are A, B, C, two with $`\delta_2 = 3`$, which are excluded above by $`|\delta_2| \le 2`$, and 28 labellings that need one special value of $`d_1-d_2`$, which are excluded above by separation. For the unconditional patterns $`E_3`$ always brings the rank to 3 or makes the system inconsistent.)

**Lemma 4 (states that are not separated).** Fix $`n_0`$. With probability at least $`1-C/m`$ the following holds for all states $`(d_1, d_2)`$ at time $`n_0`$ with $`|d_1|, |d_2| \le Gm+\tfrac32`$: along the path from it, the state is separated at one at least of the times $`n_0, n_0+1, n_0+2, n_0+3`$.

*Proof.* Put $`A_i = a_{n_0-1+i}`$. The state at time $`n_0+i`$ is $`(D(n_0+i-1), D(n_0+i-2))`$. It fails to be separated if and only if the distance from $`A_{i+1}`$ to $`A_i+1`$ is at most 20. As $`D(n_0-1)-D(n_0-2) = 1-2(A_1-A_0)`$, only $`O(m)`$ states fail at $`n_0`$. Fix one of them, and one of the $`O(1)`$ choices of the differences $`A_2-A_1`$, $`A_3-A_2`$, $`A_4-A_3`$. All $`A_i`$ are then fixed, as are $`D(n_0), D(n_0+1), D(n_0+2)`$, and (0.1) fixes the values of

```math
S(A_1)+S(A_0+1), \quad S(A_2)+S(A_1+1), \quad S(A_3)+S(A_2+1).
```

If the rank of these forms is at least 2, the probability is at most $`m^{-2}`$. If it is 1, the three are proportional, so they involve the same variables. The second contains $`S(A_1+1)`$, so the first does too, which forces $`A_0 = A_1`$. The first then involves exactly $`S(A_1)`$ and $`S(A_1+1)`$, which forces $`A_2 = A_1`$. In the same way $`A_3 = A_2`$. But $`A_0 = \dots = A_3`$ makes $`D(n_0-2), \dots, D(n_0+1)`$ increase by 1 each time, while (0.1) with equal right sides at $`n_0`$ and $`n_0+1`$ gives $`D(n_0+1)-D(n_0) = \tfrac12(D(n_0-2)-D(n_0)) = -1`$. Contradiction. So the union bound is $`O(m) \times O(1) \times m^{-2}`$. ∎

### 3. Coupling with the ideal filter

Write $`S(p) = g_p(U_p)`$, with $`U_p`$ independent uniform on $`[-1, 1]`$ and $`g_p`$ monotone, so that $`|S(p)/m - U_p| \le 5/m`$.

Fix a separated state at $`t_0`$ with $`|d_1|, |d_2| \le Gm+\tfrac32`$. At a clean step $`t`$ put $`(X_t, Y_{t+1}) = (U_{a_t}, U_{a_t+1})`$; at a hit let $`(X_t, Y_{t+1})`$ be a new independent uniform pair. Given everything up to step $`t-1`$, the pair $`(X_t, Y_{t+1})`$ is uniform on $`[-1, 1]^2`$. So the pairs for $`t \ge t_0`$ are independent and uniform *exactly*. Add independent $`X_t`$ ($`t \lt t_0`$) and $`Y_t`$ ($`t \le t_0`$), and let $`u`$ be the stationary filter with these inputs.

**Lemma 5.** If the path has at most 4 hits in $`[t_0, t_0+W)`$, then $`\sum_{t_0 \le t \lt t_0+W} |D(t)/m - u_t| \le C(1+W/m)`$.

*Proof.* $`e_t = D(t)/m - u_t`$ satisfies $`e_t + \tfrac12 e_{t-1} + \tfrac12 e_{t-2} = \epsilon_t`$, where

```math
\epsilon_t = \bigl[S(a_t)/m - X_t\bigr] + \bigl[S(a_{t-1}+1)/m - Y_t\bigr] + \frac{3}{2m}.
```

Each bracket is at most $`5/m`$ if its step is clean and at most 2 always, so $`\sum|\epsilon_t| \le C(1+W/m)`$. The initial $`e_{t_0-1}, e_{t_0-2}`$ are bounded by $`2G+1`$. Convolution with $`h`$ multiplies sums by at most $`H`$. ∎

**Lemma 6.** For $`\varphi`$ as in Theorem 2 and $`\eta \gt 0`$,

```math
P\Bigl(\Bigl|\frac1W\sum_{t_0 \le t \lt t_0+W} \varphi(u_t, \dots, u_{t+K-1}) - E\varphi\Bigr| \gt \eta\Bigr) \le 2\exp(-c_K\eta^2 W).
```

The same holds for $`\varphi(u) = u`$ and $`\varphi(u) = u^2`$.

*Proof.* Changing one input $`X_s`$ or $`Y_s`$ changes the sum by at most $`C_K\sum_{j \ge \max(0, t_0-s)}|h_j| \le C_K 2^{-\max(0, t_0-s)/2}`$, since $`\varphi`$ is Lipschitz on $`[-G, G]^K`$. The squares of these bounds add up to at most $`C_K W`$. Apply McDiarmid's inequality. ∎

### 4. Proof of Theorem 2

Fix $`n_0`$. Let $`t_0`$ run over $`n_0, \dots, n_0+3`$ and take all separated states at $`t_0`$ with entries of size at most $`Gm+\tfrac32`$: $`O(m^2)`$ in all. Call one bad if its path has more than 4 hits in a window of length $`W+K`$, or if the event of Lemma 6 happens with $`\eta = C'_K\sqrt{\log m/W}`$. (If $`W+K \gt m`$ the bound is trivial for $`C_K`$ large.) By Proposition 2 and Lemma 6, with $`C'_K`$ large, the expected number of bad states is at most $`C_K m^2(W^6/m^3 + m^{-3}) \le C_K W^6/m`$. So with probability at least $`1-C_K W^6/m`$ no state is bad and the event of Lemma 4 holds.

On that event consider the true sequence. By the block theorem its state at $`n_0`$ is in the range of Lemma 4, so its state is separated at some $`t_0 \in \{n_0, \dots, n_0+3\}`$, and it is not bad. From $`t_0`$ on it is the path from that state. By Lemma 5 its window average of $`\varphi`$ differs from that of $`u`$ by at most $`C_K/W + C_K/m`$, and by Lemma 6 the latter differs from $`E\varphi`$ by at most $`\eta`$. Moving the window by at most 3 steps costs $`C/W`$. ∎

The same proof covers $`\varphi(x) = x`$ and $`x^2`$, since $`|D/m|`$ and $`|u|`$ are bounded by $`C`$.

### 5. Proof of Theorems 1 and 3

**Theorem 1.** Let $`W = \lfloor m^{2/13} \rfloor`$. (For bounded $`m`$ the bound is trivial.) Cut $`(L, 2L-6m]`$ into windows of length $`W`$. For $`\varphi = x, x^2`$ each window average is within $`C\sqrt{\log m/W}`$ of $`Eu = 0`$, $`Eu^2 = 1`$, except with probability $`CW^6/m`$, and always bounded by $`C`$. Taking expectations and averaging, the first two empirical moments of $`D/m`$ over $`(L, 2L-6m]`$ have expected errors at most $`C(\sqrt{\log m/W} + W^6/m + W/L) \le Cm^{-1/13}\sqrt{\log m}`$. For the last $`6m`$ places, apply the block theorem once more to the start of length $`\Lambda = 2L-6m`$ with $`r = Gm+\tfrac32`$; since $`L \ge 40m`$ it covers $`n \le 2L`$ and gives $`|D| \le Cm`$. These places contribute $`O(m/L)`$. This is the claim for $`V_1`$.

$`S(i)`$ has mean 0 and variance $`m'(m'+2)/3`$ with $`m' \in \{m-1, m\}`$, that is $`m^2/3 + O(m)`$. The at most $`m+1`$ adjusted values contribute $`O(m/L)`$, and independence gives the fluctuation $`L^{-1/2}`$. On $`V_0 \ge m^2/6`$ the ratio differs from 3 by at most $`C(|V_1/m^2-1| + |V_0/m^2-\tfrac13|)`$; use Markov's inequality for this and for the exceptional event. The terms $`1/m`$ and $`L^{-1/2}`$ are absorbed, as $`L \gt m`$. ∎

**Theorem 3.** Take $`t_0 = L+1`$. The state $`(S(L), S(L-1))`$ is independent of $`S`$ on positions below $`L-1`$, where all reads of the first $`\sqrt m`$ steps lie. It is separated with probability at least $`1-C/m`$. By Lemma 1(a) and induction over the first hit, there is no hit in the first $`k`$ steps with probability at least $`1-Ck^2/m`$. Then $`e_t`$ has inputs $`O(1/m)`$ except at $`t_0`$, and $`|e_{L+k}| \le C(2^{-k/2}+1/m)`$. On the exceptional event it is at most $`C`$. ∎

### 6. The gap: a single time n deep in the block

Theorem 2 does not exclude that the law of $`D(n)/m`$ depends on $`n`$ within a window of length $`m^{2/13}`$. Uniformity over all states gives an average over time, not the law at one time. For the latter one wants randomness shortly before $`n`$. If at some time $`\tau`$ with $`1 \ll n-\tau \ll \sqrt m`$ the actual path reads a value never read before, then given the past $`a_{\tau+1}`$ is uniform on about $`m`$ positions, and a law of large numbers over these starts should give the law at time $`n`$. What is missing is that such a $`\tau`$ exists with probability $`1-o(1)`$. Fresh reads must occur, because the largest position read grows like $`n/2`$, but this forces only one in every $`O(m)`$ steps. In simulations at single $`n`$ (`pointwise.c`, up to $`2 \times 10^6`$ starts) no dependence on $`n`$ was seen.

### 7. Later doublings: the model, and why the proof stops

**Ideal model.** Let $`u^{(0)}`$ be independent uniform variables. Given a stationary $`u^{(k)}`$ with variance $`V_k`$ and lag-one correlation $`\rho_k`$, let $`(X_n, Y_{n+1})`$ be independent copies of the pair $`(u^{(k)}_0, u^{(k)}_1)`$, and $`u^{(k+1)}_n = \sum_j h_j(X_{n-j}+Y_{n-j})`$.

**Proposition 7.** $`V_{k+1}/V_k = 3-\rho_k`$, with $`\rho_0 = 0`$ and $`\rho_{k+1} = (\rho_k-1)/(3-\rho_k)`$. So $`\rho = 0, -1/3, -2/5, -7/17, -12/29, \dots`$ and the ratios are $`3, 10/3, 17/5, 58/17, 99/29, \dots \to 2+\sqrt2`$.

*Proof.* The input $`f_n = X_n+Y_n`$ has $`\mathrm{Var} f = 2V_k`$ and $`\mathrm{Cov}(f_n, f_{n+1}) = \mathrm{Cov}(X_n, Y_{n+1}) = \rho_k V_k`$, and all further covariances vanish. With $`A_0, A_1, A_2`$ from section 0, $`V_{k+1} = 2V_kA_0 + 2\rho_kV_kA_1 = V_k(3-\rho_k)`$ and $`\mathrm{Cov}(u_n, u_{n+1}) = 2V_kA_1 + \rho_kV_k(A_0+A_2) = V_k(\rho_k-1)`$. Fixed points: $`\rho^2-2\rho-1 = 0`$, and in $`[-1, 1]`$ only $`\rho = 1-\sqrt2`$. The map is increasing with derivative $`2/(3-\rho)^2 \le \tfrac12`$ on $`[-1, 1]`$, so $`\rho_k \to 1-\sqrt2`$ and the ratio tends to $`2+\sqrt2`$. ∎

**Conjecture.** For fixed $`k`$, as $`m \to \infty`$ and $`L/m \to \infty`$, the variance ratio of $`D`$ between $`(2^kL, 2^{k+1}L]`$ and $`(2^{k-1}L, 2^kL]`$ tends to $`3-\rho_k`$ in probability.

For $`k \ge 1`$ this is not proved. The proof above uses the independence of the old block in two places: for the large deviations against the number of states (Lemma 6 with the union bound), and for the atoms in Lemmas 1, 3 and 4. In the second doubling the path reads pairs $`(D(p), D(p+1))`$ of the first block. Theorem 2 says that the first block has the right statistics on almost every window, but a path in the second block looks at one place in each of $`W`$ windows. Repeating the union bound would need a union over the $`O(m^2)`$ states of the first block above each of the $`W`$ places, a factor $`m^{2W}`$, against a gain of only $`e^{-cW}`$.

### 8. Measured ratios

$`L = 10^7`$, 6 seeds, middle three quarters of each block, mean with standard error. Column $`k`$ is the $`k`$-th doubling. Only the first is covered by the theorem.

| m | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| ideal model | 3 | 3.33333 | 3.4 | 3.41176 | 3.41379 |
| 100 | 2.99320 (.00110) | 3.32515 (.00055) | 3.39387 (.00040) | 3.40627 (.00027) | 3.40925 (.00015) |
| 1000 | 2.99879 (.00090) | 3.33279 (.00042) | 3.39857 (.00025) | 3.41185 (.00041) | 3.41334 (.00009) |
| 10000 | 2.99949 (.00061) | 3.33331 (.00045) | 3.40014 (.00045) | 3.41186 (.00026) | 3.41379 (.00037) |

At $`m = 100`$ all ratios are clearly low. At $`m = 10000`$ all agree within one standard error.

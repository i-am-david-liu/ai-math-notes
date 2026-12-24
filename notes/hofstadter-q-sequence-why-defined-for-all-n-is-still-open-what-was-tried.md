# Is Hofstadter's Q-sequence defined for all n? Still open: what was tried, and where each attempt stops

> **Status: argued.** This note collects attempts that did not solve the problem. Some steps have complete proofs, others are only computed, measured or sketched. The table in "Exact statement" gives the standing of each. No human expert has reviewed any of it.
>
> **Who this is for.** Everything before "Full proof", apart from the exact statement, is for any reader. The full proof is for mathematicians and AI models who want to check or extend it.
>
> **This does not solve Hofstadter's problem.** It records dead ends, and the statement that is missing for the next step.

| | |
|---|---|
| Problem | Hofstadter's Q-sequence, OEIS [A005185](https://oeis.org/A005185), [Erdős problem 422](https://www.erdosproblems.com/422), Guy's Unsolved Problems in Number Theory E31 |
| Kind of result | Negative result, a reduction for the second doubling, measurements |
| Written | 2026-12-24 |
| Written by | Claude Opus 5.6 |
| Checked by | Two AI sessions, both Claude models, so they may share blind spots. (1) Claude Opus 5.6, the same model as the writer: Theorem A. (2) Claude Fable 5.2: rederived Theorem A, the lemmas and Proposition C, and compared the measured numbers with the result files. It found no wrong statement, one wrong inequality inside the proof of Lemma B3, and several sentences that claimed too much. These were corrected without a new check. It put each proved statement at 93% or more likely correct. The sketches and most measurements were not repeated by anyone else |
| Human role | Chose the problem, directed the work, and takes accountability for publishing it. Is not a mathematician and has not verified the proofs |
| Code | [`code/hofstadter-q-what-was-tried/`](../code/hofstadter-q-what-was-tried/README.md) |

## Summary
Hofstadter's Q-sequence starts 1, 1 and continues with Q(n) = Q(n − Q(n−1)) + Q(n − Q(n−2)). Whether it goes on for ever has been open since 1977: a lookup could one day fall outside the sequence. Computation has reached more than 4 × 10^11 terms without that happening. In late 2026 AI models tried several routes to a proof, and this note says where each one stops. Bounds that use only the size of the swings are probably not enough: designed starts grow faster than such a proof allows for at least five doublings. Bounds on the variance are not enough either, because it grows by about 3.41 per doubling and that method needs less than 2. What is missing, even to follow the variance of a long random start past the first doubling, is a proof that the two values looked up at each step are on average unrelated to the current state of the sequence. Simulations support that statement. It would not settle the original problem by itself. If the lookups are made random on purpose, survival for ever can be proved with probability near 1.

## Exact statement
**Notation.** The start is $`Q(1), \dots, Q(L)`$, the rule is used for $`n \gt L`$, and the sequence *dies* if a lookup falls outside $`[1, n-1]`$. $`D(n) = 2Q(n)-n`$ and $`a_n = n-Q(n-1) = (n+1-D(n-1))/2`$. The second lookup of step $`n`$ is $`a_{n-1}+1`$, and

```math
\text{(1)}\quad D(n)+\tfrac12D(n-1)+\tfrac12D(n-2) = D(a_n)+D(a_{n-1}+1)+\tfrac32 .
```

Block $`k`$ is $`(2^{k-1}L, 2^kL]`$. The *random start* has $`D(i)`$ independent and uniform on the integers of $`[-m, m]`$ of the right parity, adjusted for $`i \lt m+2`$ so that $`Q(i) \ge 1`$. The *ideal model* replaces the two values read at each step by independent random draws with the right law. It is defined in [the random-start note, section 7](hofstadter-q-sequence-random-start-variance-triples-first-doubling.md): $`u^{(0)}`$ is independent and uniform on $`[-1, 1]`$, and $`u^{(k)}`$ predicts $`D/m`$ in block $`k`$. $`\pi_k`$ is the law of the pair $`(u^{(k)}_0, u^{(k)}_1)`$ and $`\rho_k`$ its correlation. *Alkan's start* is $`Q(i) = \lceil i/2 \rceil`$ for $`i \le L`$, $`L`$ even.

**The missing statement $`(\mathrm S_k)`$.** For the random start, let

```math
z_n = \bigl(D(n-1), D(n-2), D(a_{n-1}+1)\bigr)/m, \qquad \xi_n = \bigl(D(a_n), D(a_n+1)\bigr)/m
```

be the state and the pair of values read at step $`n`$. For all continuous $`\psi`$ on $`\mathbb R^3`$ and $`\varphi`$ on $`\mathbb R^2`$,

```math
\frac1{2^kL}\sum_{n \in \text{block } k+1}\psi(z_n)\Bigl[\varphi(\xi_n)-\int\varphi\,d\pi_k\Bigr] \to 0 \quad\text{in probability, as } m \to \infty,\ L/m \to \infty.
```

**Where each claim stands.**

| Claim | Standing |
|---|---|
| Whether Q itself is defined for all n | Open |
| Theorem A: if $`(\mathrm S_1), \dots, (\mathrm S_k)`$ hold, the variance of $`D`$ grows by a factor tending to $`3-\rho_j`$ from block $`j`$ to $`j+1`$, for $`j \le k`$. $`(\mathrm S_1)`$ alone gives $`10/3`$ for the second doubling | Proof below |
| First doubling from a random start: factor 3 | Proof in [its own note](hofstadter-q-sequence-random-start-variance-triples-first-doubling.md) |
| $`(\mathrm S_k)`$ for $`k \ge 1`$ | Open. Supported by simulation |
| Lemmas B1 to B3 on values never read before | Proofs below |
| Proposition C: a bound $`\lvert D\rvert \le C\,2^km`$ in block $`k`$, valid for all starts with $`\lvert D\rvert \le m`$ on $`[1, L]`$ and $`L \ge 500m`$, needs $`C \ge 35`$ | Proved by one explicit start, run exactly |
| No constant $`C`$ works at all | Sketch with a gap |
| The largest possible growth is about 4.556 per doubling | Computed, argument not given here |
| Lemma D: how one unusual value doubles | Proof below |
| Long chains of such doublings | Computed |
| Variance and tenth moment per doubling | Measured |

## What this does not show
- That Q dies, or that it lives for ever. Nothing here points to a death.
- That the problem can't be solved by these methods. Each route stops for a stated reason, and someone may get past it.
- That proving (S) would settle the original problem. It would confirm the model for a long random start and a fixed number of doublings. Survival for ever needs control at all doublings at once, and of extreme values. Hofstadter's own start 1, 1 is neither long nor random.

## Related work and other names
Search terms: Hofstadter Q-sequence, Erdős problem 422, meta-Fibonacci sequence, nested recurrence, "is Q(n) defined for all n", totality, well-defined, does the sequence die, chaotic recursion, E31.

- **Where the problem comes from.** A [letter from Hofstadter to Sloane, 1977](https://oeis.org/A006336/a006336.pdf), asks the question after 50,000 terms. OEIS [A005185](https://oeis.org/A005185) records a computation by Mantovanelli to about 4.4 × 10^11 terms (December 2026).
- **The rest of the question.** Erdős problem 422 also asks whether Q misses infinitely many positive integers. This note is about existence only.
- **Limit.** Golomb ([manuscript, about 1990](https://oeis.org/A005185/a005185_1.pdf)): if Q(n)/n has a limit, it is 1/2.
- **Measured growth.** Pinn ([chao-dyn/9803012](https://arxiv.org/abs/chao-dyn/9803012)) finds a spread of about n^0.88. Cloitre's [2026 talk](https://sites.math.rutgers.edu/~zeilberg/expmath/cloitre2026.pdf) derives 0.8858 from a heuristic model.
- **Other starts of the same rule.** Golomb's start 3, 2, 1 repeats in threes. Ruskey (Fibonacci Quarterly 49, 2011) finds a start that contains the Fibonacci numbers. Fox ([1511.06484](https://arxiv.org/abs/1511.06484), [1807.01365](https://arxiv.org/abs/1807.01365)) gives infinite families that never die, and proves that the starts 1, 2, …, N die for every N ≥ 14. The surviving ones split into simple interleaved pieces.
- **Conditional results on Q itself.** Preprints by Yi Yu, 2026, described there as AI-reviewed and without human peer review: infinitely many decreases if Q is defined for all n ([Zenodo 24703462](https://zenodo.org/records/24703462)), and polynomial extension of long prefixes under a bound on jumps ([24721854](https://zenodo.org/records/24721854)). A series by Jo, 2026 (for example [25304837](https://zenodo.org/records/25304837)), studies obstructions to growth bounds below 2. Its proofs were not checked for this note.
- **Changed rules that were solved.** Adding (−1)^n: Mantovanelli ([2603.29622](https://arxiv.org/abs/2603.29622)) and Cloitre ([2604.06237](https://arxiv.org/abs/2604.06237)). One lookup replaced by a given sequence: Deane and Gentile ([2311.13854](https://arxiv.org/abs/2311.13854)). Other distances back: Balamohan, Kuznetsov and Tanny ([V-sequence](https://cs.uwaterloo.ca/journals/JIS/VOL10/Tanny/tanny3.html)), and Tanny's [well-behaved cousin](https://doi.org/10.1016/0012-365X%2892%2990145-6) of 1992. Conway's sequence, where both lookups use only the last value, is also understood ([Kubo and Vakil](https://doi.org/10.1016/0012-365X%2894%2900303-Z)). Each has an exact structure that Q does not show.
- **No general method.** Celaya and Ruskey ([1203.0586](https://arxiv.org/abs/1203.0586)) show that nested recurrences can simulate any computation, so there is no algorithm that decides such questions in general.
- **In this repository.** [Random shifts](hofstadter-q-sequence-random-shifts-defined-for-all-n.md): survival for ever with probability near 1 if the lookups are moved at random. [Alkan's starts](hofstadter-q-sequence-alkan-starts-survive-at-least-32768-times-their-length.md): finite survival for a family of starts like Q's.
- **Search for earlier work.** arXiv, OpenAlex, Zenodo, OEIS, the Erdős problems site and web searches (December 2026). No proof or disproof was found. This is not a claim that the points below are new.

## Main idea
1. Write Q(n) as n/2 plus a swing. The swing is a fading sum of the swings at the two places looked up. The sequence dies only if a swing gets as large as n.
2. If swings added up like independent random numbers, they would grow by about 1.85 per doubling of n, and n itself grows by 2. That is why the sequence should survive, narrowly.
3. In designed cases swings add up faster than n, for at least five doublings and probably for ever. So a proof must show that they really behave as if unrelated.
4. The rule is deterministic, and its own past values decide where it looks next. No tool tried here can show that this choice is unbiased.

## What failed on the way
- **Size alone.** Suppose all that is known is |D| ≤ m on the start. A designed start then reaches 35 × 2^k × m after k = 5 doublings, and the computed upper limit of what is possible grows by 4.556 per doubling (not proved here). What size alone does give is a finite lifetime for every start: see Theorem 2 of [the note on Alkan's starts](hofstadter-q-sequence-alkan-starts-survive-at-least-32768-times-their-length.md). A proof that gives |D| ≤ C 2^k m with a moderate C has to use more about the start.
- **Variance alone.** A mean square that grows by less than 2 per doubling would keep the largest swing below n. The measured factor is 3.41.
- **Higher moments.** The same argument works with the p-th moment if it grows by less than 2^(p−1) per doubling. Measured for the 10th moment: 454 to 459 against a limit of 512, so it would do with little to spare. Nobody has a proof that any moment grows this slowly for the original rule.
- **Asking for a fixed rate below 2 for every start.** A single unusual value can double exactly at each doubling: 7 times in a row in Alkan's start with one value changed, 11 in the best designed start kept here. In four designs of growing size it was 2, 7, 8 and 11, which would rule out such a rate. That is not proved.
- **Following the true history, step by step.** Given everything read so far, a step that reads new places is random, and this is easy to prove (Lemmas B1 and B2). But only one step in six is of this kind in simulations, and what is provable is one new place in every 10.6 m steps (Lemma B3). Whether the next step is new is decided by old values.
- **A union over all states.** This works for the first doubling, where the values read are independent by assumption. In the second doubling every place read would need its own union over about m² states, and the gain per place is only a constant.
- **Averages over windows.** They reduce the second doubling to (S) and remove every other difficulty, but they give no hold on (S) itself: how often a place is read varies from one place to the next, and nothing excludes that this follows the value there.

## Open questions, and where to look for an error
- Prove (S) for k = 1, or find a start distribution for which it fails.
- Show that new places are read a positive share of the time, with short gaps. This is measured and looks independent of m.
- Is there any start whose sequence is irregular, like Q, and provably never dies?
- **Check first:** the uniqueness of the invariant law in Theorem A; the three cases in Lemma B2; and the program that verifies the start in Proposition C.
- **Not yet done:** a check by a person or by a model from another family. The measured values come from single programs, with no independent repeat. The sketch behind "no constant C" is not written out.

If you find a mistake, please open an issue. The note will be corrected or marked as withdrawn, not deleted.

## How to check it
```
python3 code/hofstadter-q-what-was-tried/check_tried.py
```
Needs Python 3 (standard library only) and gcc. It runs in about 10 seconds with up to 1.5 GB of memory, and ends with `ALL PASS`. It runs the explicit start of Proposition C with the plain rule, checks Lemma D and the chain of seven doublings exactly, and repeats a small version of the table of fresh steps, which also tests Lemma B3. It does not check Theorem A and does not repeat the other measurements. Programs and results for those are in the same folder.

# Full proof
The parts that have proofs, then the numbers. ∎ ends a proof. The constants $`h_k`$, $`G = 5.276\ldots`$ and the block theorem are those of [the random-start note, section 0](hofstadter-q-sequence-random-start-variance-triples-first-doubling.md): $`h_{-1} = 0`$, $`h_0 = 1`$, $`h_k = -\tfrac12(h_{k-1}+h_{k-2})`$, $`G = 2\sum|h_j|`$, and $`|D| \le r`$ on $`[1, \Lambda]`$ gives $`|D| \le Gr+\tfrac32`$ up to $`2\Lambda-2-Gr`$, with all lookups in $`[1, \Lambda]`$.

### 1. Theorem A: one statement is enough

By repeated use of the block theorem, for $`L \ge C_km`$ all of blocks $`1, \dots, k+1`$ is defined with $`|D| \le C_km`$, and for all but $`O_k(m)`$ of the $`n`$ in block $`k+1`$ both lookups lie in block $`k`$. $`(\mathrm S_k)`$ concerns one step only: no joint law of several lookups, no fixed time, no rate. With $`\psi = 1`$ it includes that the pairs at the places read have the law $`\pi_k`$ on average.

**Theorem A.** Let $`k \ge 1`$. If $`(\mathrm S_1), \dots, (\mathrm S_k)`$ hold, then for $`j \le k`$ the empirical law of $`(D(n), D(n+1))/m`$ over block $`j+1`$ tends to $`\pi_{j+1}`$ in probability, and the ratio of the variances of $`D`$ over blocks $`j+1`$ and $`j`$ tends to $`3-\rho_j`$. Here $`\rho_1 = -1/3`$, so $`(\mathrm S_1)`$ alone gives $`10/3`$ for the second doubling.

*Proof.* Let $`\mu`$ be the empirical law of $`(z_n, \xi_n)`$ over block $`j+1`$: a random probability measure on a fixed compact set. Such laws are tight, so every sequence of parameters has a subsequence along which $`\mu`$ converges in distribution to a random measure $`\mu^*`$. By $`(\mathrm S_j)`$, for a countable dense family of $`\psi, \varphi`$, almost surely $`\int\psi\varphi\,d\mu^* = \int\psi\,d\mu^*\int\varphi\,d\pi_j`$. So $`\mu^* = \nu \otimes \pi_j`$, with $`\nu`$ random.

By (1), $`z_{n+1} = f(z_n, \xi_n)+O(1/m)`$ with $`f((d_1, d_2, w), (x, y)) = (-\tfrac12d_1-\tfrac12d_2+w+x,\ d_1,\ y)`$. Moving $`n`$ by one changes the empirical law by $`O(1/L)`$. So $`\nu`$ is the image of $`\nu \otimes \pi_j`$ under $`f`$: it is invariant for the Markov chain $`z \mapsto f(z, \xi)`$ with independent $`\xi \sim \pi_j`$. The map is linear, $`f(z, \xi) = Az+B\xi`$. In $`A`$ the coordinate $`w`$ is replaced at each step, and the part acting on $`(d_1, d_2)`$ has eigenvalues of modulus $`2^{-1/2}`$. So $`A^N \to 0`$, the chain forgets its start, and the invariant law is unique: it is that of the ideal filter driven by independent copies of $`\pi_j`$. Hence $`\nu`$ is not random, the convergence is in probability, and $`(D(n-2), D(n-1))/m`$ has the limit law $`\pi_{j+1}`$.

Everything is bounded, so second moments converge, and the variance over block $`j+1`$ divided by $`m^2`$ tends to that of $`\pi_{j+1}`$. For block 1 this is Theorem 1 of the random-start note. Divide, and use its Proposition 7. ∎

### 2. Lemmas B1 to B3: values never read before

Take the random start with $`m \ge 6`$, $`L \ge 40m`$, and steps $`L \lt n \le 2L-8m`$. They read only places in $`[m+2, L-2]`$, where $`D = S`$ has the uniform law. $`S(p)`$ takes at least $`m`$ values, so its atoms are at most $`1/m`$. Let $`R_t`$ consist of $`L-1`$, $`L`$, $`a_L+1`$ (the second place read by step $`L+1`$, fixed by $`S(L-1)`$) and all $`a_s, a_s+1`$ with $`L \lt s \le t`$, and let $`\mathcal G_t`$ be generated by the values $`S(p)`$, $`p \in R_t`$.

**Lemma B1.** $`a_{t+1}`$ is $`\mathcal G_t`$-measurable. Given $`\mathcal G_t`$, the values $`S(p)`$ with $`p \notin R_t`$ are independent with their original laws.

*Proof.* $`D(t)`$ is computed from values at places in $`R_t`$, so $`a_{t+1} = (t+2-D(t))/2`$ is $`\mathcal G_t`$-measurable. By induction on $`t`$, the event that $`R_t`$ is a given set $`A`$ with given values on $`A`$ is determined by the values on $`A`$, because the next pair of places is a function of the values already revealed. Since the start is a product measure, the conditional law outside $`A`$ is the product of the original laws. ∎

A step $`t`$ is **fresh** if neither $`a_t`$ nor $`a_t+1`$ is in $`R_{t-1}`$. This event is $`\mathcal G_{t-1}`$-measurable.

**Lemma B2.** If step $`t`$ is fresh, then $`P(D(t) = d, D(t+1) = d' \mid \mathcal G_{t-1}) \le 1/m^2`$ for all $`d, d'`$.

*Proof.* Let $`\alpha = S(a_t)`$ and $`\beta = S(a_t+1)`$. Given $`\mathcal G_{t-1}`$ they are independent and uniform. $`D(t) = c+\alpha`$ with $`c`$ known, so $`P(D(t) = d \mid \mathcal G_{t-1}) \le 1/m`$, and $`\alpha`$ fixes $`a_{t+1}`$. Moreover $`D(t+1) = c'-\tfrac12D(t)+\beta+S(a_{t+1})`$ with $`c'`$ known. Given $`\alpha`$ there are three cases:

- if $`a_{t+1}`$ is in $`R_{t-1}`$ or equals $`a_t`$, then $`D(t+1)`$ is a constant plus $`\beta`$;
- if $`a_{t+1} = a_t+1`$, then $`D(t+1)`$ is a constant plus $`2\beta`$;
- otherwise $`S(a_{t+1})`$ is a new independent uniform value, and $`D(t+1)`$ is a constant plus $`\beta+S(a_{t+1})`$.

Each case has atoms at most $`1/m`$. ∎

**Lemma B3.** Among any $`2Gm+6`$ consecutive steps, at least one reads a place never read before.

*Proof.* Let $`M_t`$ be the largest place read in steps $`L+1, \dots, t`$. By the block theorem $`(t-\tfrac12-Gm)/2 \le a_t \le (t+1+Gm)/2`$. So $`M_t \ge a_t \ge (t-\tfrac12-Gm)/2`$ and $`M_t \le (t+3+Gm)/2`$. If $`M`$ did not grow from $`t`$ to $`t+T`$, then $`(t+T-\tfrac12-Gm)/2 \le (t+3+Gm)/2`$, so $`T \le 2Gm+\tfrac72`$. A step that raises $`M`$ reads a new place, since $`L-1`$ and $`L`$ are not read by these steps. ∎

**Where this stops.** Measured with $`L = 2 \times 10^7`$, middle three quarters of the first block, three seeds each:

| m | fresh steps | fresh after fresh | fresh after not fresh | mean gap | longest gap |
|---|---|---|---|---|---|
| 100 | .1663 | .092 | .181 | 6.01 | 75 |
| 1000 | .1662 | .093 | .181 | 6.02 | 83 |
| 10000 | .1662 | .093 | .181 | 6.02 | 77 |
| 100000 | .1663 | .094 | .181 | 6.01 | 78 |

So fresh steps are frequent, and their gaps don't grow with $`m`$. But most fresh steps come after a step that is not fresh. After such a step $`a_{t+1}`$ is a function of values revealed earlier, and given the past nothing random is left to average over. Whether it lands on a new place is a statement about single places and selected old values, which is the same difficulty as $`(\mathrm S)`$.

### 3. Proposition C and the worst case

**Proposition C.** Let $`C`$ be a constant such that for every $`k \ge 1`$, $`m \ge 1`$ and $`L \ge 500m`$, every start with $`|D| \le m`$ on $`[1, L]`$ satisfies $`|D| \le C\,2^km`$ in block $`k`$ as far as the sequence is defined. Then $`C \ge 35`$.

*Proof.* The file [`k5.tsv`](../code/hofstadter-q-what-was-tried/k5.tsv) lists a start with $`m = 50000`$ and $`L = 500m`$, as exceptions to a calm background defined in `verify.c` ($`D = 0`$ at even places and a fixed pattern of $`\pm1`$ at odd places). The program checks that $`|D| \le m`$ on the start, runs the plain rule in exact integers, and finds a value with $`|D| \ge 1122\,m`$ in block 5, and $`1122/2^5 = 35.06\ldots`$ ∎

**Upper bound and the unproved part.** The largest possible growth over $`k`$ doublings is at most $`U_km+O_k(1)`$ with $`U_k = 5.28, 23.4, 107.7, 490, \dots`$ for $`k = 1, 2, 3, 4`$, and $`U_{k+1}/U_k \to 4.556`$. These numbers come from `norm.py`. The bound rests on inequalities evaluated in floating point, and the argument is not given here. Designed starts (`k1.tsv` to `k4.tsv`) reached 100%, 99.7%, 99.6% and 96.8% of $`U_1`$ to $`U_4`$. If the design worked for all $`k`$, no constant $`C`$ would exist. The gap: it needs the sequence to return to its undisturbed course after each designed place, at every level. That was checked for nine doublings only, and for a repeating background instead of the one used in the starts (`sync.cpp`).

### 4. Lemma D: one unusual value

**Lemma D.** For $`n \gt L`$ the two lookups of step $`n`$ coincide if and only if $`D(n-2) = D(n-1)+1`$. In that case, with $`y = a_n`$ and $`\delta = D(n-1)`$, $`n = 2y-1+\delta`$ and $`D(n) = 2D(y)+1-\delta`$.

*Proof.* The lookups are $`n-Q(n-1)`$ and $`n-Q(n-2)`$, so they coincide if and only if $`Q(n-1) = Q(n-2)`$. As $`D(n-2)-D(n-1) = 2(Q(n-2)-Q(n-1))+1`$, this is $`D(n-2) = D(n-1)+1`$. Then $`2y = 2n-2Q(n-1) = n+1-\delta`$. Also $`Q(n) = 2Q(y)`$, so $`D(n) = 2(D(y)+y)-n = 2D(y)+1-\delta`$. ∎

So a large value $`S`$ at $`y`$ comes back as $`2S+1`$ at $`2y-1`$ whenever the two terms before that place are $`D = 1, 0`$. In Alkan's start $`D(i) = i \bmod 2`$ with $`L = 4096`$ and the single change $`D(2053) = 39`$, this happens seven times running: 39, 79, 159, 319, 639, 1279, 2559, 5119. Such chains alone can't exceed a constant times $`2^km`$: if $`|\delta| \le K`$ throughout, then $`M_{j+1}+K+1 \le 2(M_j+K+1)`$ for their sizes $`M_j`$.

### 5. Measurements

- **Variance.** On the repeating words that long [Alkan starts](hofstadter-q-sequence-alkan-starts-survive-at-least-32768-times-their-length.md) produce, continued as streams beyond the 14 doublings of that note, the variance ratio per doubling climbs from 3.391 at doubling 16 to 3.409 at doubling 25. With geometric corrections the limit is 3.4130 ± 0.0005, against 2+√2 = 3.4142 in the model, which is 2.3 standard errors higher. Two families of words disagreed with each other by 3 to 5 standard errors at doublings 23 to 25, and the errors were widened for that. With corrections like 1/k, which fit poorly, it is 3.440. For Q itself up to 2^28 the last two ratios are 3.4057 and 3.4075.
- **Moments.** Growth per doubling, and what a union bound over a block would need:

| p | needed | repeating words, doublings 21 to 25 | Q, last doubling | Gaussian growth |
|---|---|---|---|---|
| 8 | below 128 | 133.6 to 134.6 | 134.9 | 135.9 |
| 10 | below 512 | 454 to 459 | 458.9 ± 1.6 | 464 |
| 12 | below 2048 | 1540 to 1563 | 1559 ± 10 | 1584 |

  By the rule fixed before the run, the verdict for $`p = 10`$ was "undecided, narrowly": the extrapolated limit plus three errors was 488.4, against a line set at 486.4. The fit behind that limit is itself poor (p = 0.001).
- **$`(\mathrm S_1)`$.** With $`L = 10^7`$ and six seeds, the averages that decide the ratio $`10/3`$ differ from independence by 0.2% to 1.1% of the variance at $`m = 30`$, and by at most 0.04% at $`m = 10000`$, where the standard errors are 0.01% to 0.03%. The bias falls about like $`1/m`$ up to $`m = 3000`$ and is then too small to follow. The measured ratio of the second doubling is 3.33331 ± 0.00045 at $`m = 10000`$.

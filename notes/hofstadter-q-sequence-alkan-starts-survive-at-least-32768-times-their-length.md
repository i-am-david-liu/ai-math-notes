# Alkan's chaotic starts of Hofstadter's Q-recursion all survive to at least 32,768 times their length

> **Status: unreviewed proof, AI-checked.** An AI wrote this proof, part of which is a computer calculation, and other AI sessions checked it. No human expert has reviewed it. Treat it as a lead, not as an established theorem.
>
> **Who this is for.** Everything before "Full proof", apart from the exact statement, is for any reader. The full proof is for mathematicians and AI models who want to check or extend it.
>
> **This proves a finite lifetime, not survival for ever.** Alkan's conjecture that these sequences never end is still open, and so is Hofstadter's original problem.

| | |
|---|---|
| Problem | Alkan's Conjecture 4.1 ([Open Mathematics 16, 2018](https://doi.org/10.1515/math-2018-0124)), a relative of Hofstadter's Q-sequence, OEIS [A005185](https://oeis.org/A005185), [Erdős problem 422](https://www.erdosproblems.com/422) |
| Kind of result | Computer-assisted theorem, partial progress on a conjecture |
| Written | 2026-12-24 (proof 2026-12-23) |
| Written by | Claude Opus 5.6 |
| Checked by | Two AI sessions, both Claude models, so they may share blind spots. (1) Claude Opus 5.6, the same model as the writer: the transfer theorem, with its own certificate checker. (2) Claude Fable 5.2: rederived every theorem, constant and tail bound, no error found, and wrote another certificate checker that passed on 17 lengths. It put Theorem 1 at about 93% and the others at 96% to 97% likely correct. Its main doubt was that the table had been computed only once. The writer then recomputed all rows the proof uses, with the same result. Changes of wording were made without a new check |
| Human role | Chose the problem, directed the work, and takes accountability for publishing it. Is not a mathematician and has not verified the proof |
| Code | [`code/hofstadter-q-alkan-starts/`](../code/hofstadter-q-alkan-starts/README.md) |

## Summary
Hofstadter's rule Q(n) = Q(n − Q(n−1)) + Q(n − Q(n−2)) ends ("dies") if it ever looks up a place before the start. Alkan (2018) starts it with Q(i) = i/2 rounded up for the first L = 2d terms. The result looks as irregular as Hofstadter's own sequence, and he conjectured that it goes on for ever for every d > 2. This note proves a finite version for every d ≥ 1 at once: every such sequence lives to at least 32,768 L, and for L ≥ 4898 to at least 500 L^1.756. Early on the sequence is made of repeating blocks. Making the start longer only inserts more repeats, so checking finitely many lengths by computer settles all of them. A second result applies to any start: if the first L values are each within m/2 of i/2, the sequence lives to at least (1/13)(L/m)^0.756 × L. Neither result shows that any of these sequences goes on for ever.

## Exact statement
**The rule.** Let $`Q(1), \dots, Q(L)`$ be positive integers, $`L \ge 2`$. For $`n \gt L`$,

```math
Q(n) = Q\bigl(n - Q(n-1)\bigr) + Q\bigl(n - Q(n-2)\bigr).
```

The two positions looked up are the *reads* of $`n`$. The sequence *lives to* $`N`$ if for every $`n \le N`$ with $`n \gt L`$ both reads are at least 1. $`D(n) = 2Q(n) - n`$ measures twice the distance from $`n/2`$.

**Alkan's starts.** $`L = 2d`$ with $`d \ge 1`$, and $`Q(i) = \lceil i/2 \rceil`$ for $`i \le L`$. Then $`D(i)`$ is 0 for even $`i`$ and 1 for odd $`i`$. The case $`d = 1`$ is Hofstadter's sequence.

**Theorem 1 (computer-assisted).** Every one of Alkan's starts lives to at least $`32768\,L`$. For $`L \ge 4898`$ it lives to at least $`500\,L^{1.756}`$, which is more than $`300000\,L`$.

**Theorem 2 (any start).** Let $`\gamma = \ln 2/\ln(5/2) = 0.75647\ldots`$ If $`m \ge 1`$ and $`|D| \le m`$ on $`[1, L]`$, the sequence lives to at least

```math
\tfrac1{13}\,(L/m)^{\gamma}\,L .
```

**Theorem 3 (transfer).** Suppose the start of even length $`L`$ has a certificate of depth $`K`$, a finite list of conditions on that one sequence given in section 1. Then there is an explicit $`M`$ such that the starts of length $`L + M, L + 2M, L + 3M, \dots`$ all live to at least $`2^K`$ times their length.

## What this does not show
- That any of these sequences lives for ever. Alkan's conjecture is not settled for a single d.
- Anything new about Hofstadter's own sequence. For d = 1, direct computation by others reaches far beyond this bound (more than 4 × 10^11 terms).
- That the sequences stay regular. The repeating blocks grow longer with each doubling, and the proof uses them for 14 doublings only.
- A bound of this quality for other values of Alkan's second parameter. Only his family with two lookups is treated here.

## Related work and other names
Search terms: Hofstadter Q-sequence, generalized Q-recurrence, Alkan conjecture, initial conditions ceil(n/2), meta-Fibonacci sequence, nested recurrence, well-defined, "sequence dies", mortality, survival.

- **The conjecture.** Alkan, On a conjecture about generalized Q-recurrence ([Open Mathematics 16, 2018, 1490](https://doi.org/10.1515/math-2018-0124)), defines the starts and conjectures that they never end for d > 2. Its companion ([Complexity 2018, 8517125](https://doi.org/10.1155/2018/8517125)) measures that the swings grow at the same rate as for Q. Both are experimental on this point.
- **Starts that do live for ever.** Golomb's start 3, 2, 1 repeats in threes ([manuscript, about 1990](https://oeis.org/A005185/a005185_1.pdf)). Fox gives infinite families ([1807.01365](https://arxiv.org/abs/1807.01365), [1511.06484](https://arxiv.org/abs/1511.06484)). Those sequences split into simple interleaved pieces; Alkan's do not. Fox also proves that the starts 1, 2, …, N die for every N ≥ 14.
- **General survival bounds.** Unreviewed preprints under the name Yu ([Zenodo 24721854](https://zenodo.org/records/24721854), 2026) prove that a prefix with |D| ≤ m and 80m ≤ L extends to 1.5L, and polynomial extension if the jumps in one direction are bounded. Theorem 2 needs no assumption on jumps.
- **Changed rules.** With (−1)^n added, the rule is proved to run for ever by Mantovanelli ([2603.29622](https://arxiv.org/abs/2603.29622)), also with a finite certificate of repeating words, and by Cloitre ([2604.06237](https://arxiv.org/abs/2604.06237)).
- **In this repository.** [Random starts](hofstadter-q-sequence-random-start-variance-triples-first-doubling.md), [random shifts](hofstadter-q-sequence-random-shifts-defined-for-all-n.md), and [what was tried on the original problem](hofstadter-q-sequence-why-defined-for-all-n-is-still-open-what-was-tried.md).
- **Search for earlier work.** One web search for progress on Alkan's conjecture and the papers collected for the project (December 2026) showed none. This is not a claim of novelty.

## Main idea
1. The start is as regular as possible: D is 1, 0, 1, 0, and so on. Away from the ends of a stretch, the rule then produces repeating blocks: period 8 in the first doubling, then 16, 32 and so on.
2. Lengthen the start by M. If M fits the periods, the new sequence is the old one cut at a few places, with extra repeats inserted. Every lookup of the new sequence lands on the same value as before.
3. Whether this works for a given L is a finite check on one sequence, called a certificate here. One certificate covers L, L + M, L + 2M and so on.
4. All M that occur divide 4608. So certificates for one full set of 2,304 consecutive even lengths cover every longer length, and shorter lengths are run directly.
5. After the certified stretch, a general bound takes over: over one doubling, the largest |D| grows by a factor of about 5 at most, and the sequence survives until |D| is comparable with n. This step lifts the certified 16,384 L to more than 300,000 L.

## What failed on the way
- **A bound by size alone.** The simplest estimate lets |D| grow by 5.277 per doubling. That is sharp for one doubling, but it can't happen twice running, because it needs neighbouring values that differ by almost 2m. Following the size and the jump together gives the factor 5 used here.
- **Going on for ever this way.** It would need a factor below 2 per doubling. Knowing only |D| ≤ m, no bound of the form C × 2^k × m can hold for all starts with C below 35 (Proposition C in [the note on what was tried](hofstadter-q-sequence-why-defined-for-all-n-is-still-open-what-was-tried.md)).
- **Certificates of unlimited depth.** From the 12th doubling on, the repeating block depends on L, some periods are no longer powers of 2, and no rule for the next period was found.

## Open questions, and where to look for an error
- Is there a pattern in the repeating blocks that would allow an induction over all doublings?
- How far does the same argument go for other repeating starts close to n/2?
- **Check first:** steps (iii) and (iv) in section 1, above all which part each lookup falls in; the claim in section 3 that the values of M all divide 4608 and that the lengths checked cover every even remainder; and the constants in section 2.
- **Not yet done:** a check by a person or by a model from another family. Every check so far used Claude models. The full certificate table takes most of an hour on 4 cores to recompute, and the quick check redoes a sample only.

If you find a mistake, please open an issue. The note will be corrected or marked as withdrawn, not deleted.

## How to check it
```
python3 code/hofstadter-q-alkan-starts/check_alkan.py
```
Needs Python 3 (standard library only) and gcc. It runs in about 20 seconds with up to 1.4 GB of memory, and ends with `ALL PASS`. It audits the certificate table (coverage, values of M, largest |D|), recomputes a sample of its rows, checks Theorem 3 directly on longer starts, and checks the constants of section 2 in exact arithmetic. The full table is recomputed by `certify.c`; the command is in the folder's README.

# Full proof
∎ ends a proof.

### 0. The rule for D

With $`a(n) = n - Q(n-1) = (n+1-D(n-1))/2`$ and $`b(n) = n - Q(n-2) = (n+2-D(n-2))/2`$, the rule is equivalent to

```math
\text{(R)}\quad D(n) = D(a(n)) + D(b(n)) + \tfrac32 - \tfrac12\bigl(D(n-1) + D(n-2)\bigr).
```

Indeed $`2Q(n) = D(a)+D(b)+a+b`$ and $`a+b = n+\tfrac32-\tfrac12(D(n-1)+D(n-2))`$. Also $`b(n+1) = a(n)+1`$.

### 1. Certificates and the transfer theorem

Let $`L`$ be even and take Alkan's start of length $`L`$. A **certificate of depth** $`K`$ is a cut $`c_0`$ with $`L/2 \le c_0 \le L`$, even periods $`p_0 = 2, p_1, \dots, p_K`$ and stretches $`[s_k, e_k]`$, with $`c_k = 2^kc_0`$ and $`s_0 = 1`$, such that the sequence lives to $`c_{K+1}`$ and:

- **(A)** $`2p_{k-1}`$ divides $`p_k`$ for $`k \ge 1`$.
- **(B)** $`s_k \gt c_{k-1}`$ for $`k \ge 1`$, $`e_k \le c_{k+1}`$, and $`D(i) = D(i+p_k)`$ whenever $`i`$ and $`i+p_k`$ both lie in $`[s_k, e_k]`$. For $`k \ge 1`$, $`s_k \gt L`$.
- **(C)** $`c_k \le e_k`$, and $`c_k-s_k \ge p_k+1`$ for $`k \ge 1`$.
- **(D1)** For $`n`$ in $`(c_k-p_k, c_k]`$, $`k \ge 1`$, both reads lie in $`[s_{k-1}, e_{k-1}]`$.
- **(D2)** For $`n`$ in $`(c_k, c_{k+1}]`$ with $`n \gt L`$, $`0 \le k \le K`$, both reads lie in $`[s_{k-1}, e_k]`$, where $`s_{-1} = 1`$.

All of this is a finite check on one sequence.

**Theorem 3, precise form.** Suppose $`L`$ has a certificate of depth $`K`$. Let $`M`$ be any positive multiple of 4 such that $`p_k`$ divides $`2^{k-1}M`$ for $`1 \le k \le K`$. Then the sequence for $`L+M`$ lives to $`c_{K+1}+2^KM \ge 2^K(L+M)`$. Every value of $`|D|`$ it takes up to there is taken by the sequence for $`L`$ up to $`c_{K+1}`$.

The hypothesis on $`M`$ is kept by multiples, so one certificate covers $`L, L+M, L+2M`$, and so on.

*Proof.* Put $`\sigma_k = 2^kM`$ for $`k \ge -1`$. So $`\sigma_{-1} = M/2`$ is even, and $`\sigma_k-\sigma_{k-1} = \sigma_{k-1}`$ for $`k \ge 0`$. By assumption $`p_k`$ divides $`\sigma_{k-1}`$ for $`k \ge 1`$, and $`p_0 = 2`$ divides $`\sigma_{-1}`$.

*Definition of the new sequence.* Cut the old one into $`S_{-1} = [1, c_0]`$ and $`S_k = (c_k, c_{k+1}]`$ for $`0 \le k \le K`$. Move $`S_k`$ right by $`\sigma_k`$. This leaves the gaps $`G_k = (c_k+\sigma_{k-1}, c_k+\sigma_k]`$ for $`0 \le k \le K`$, and the positions $`1, \dots, \sigma_{-1}`$. Define $`D'`$ by

- $`D'(n+\sigma_k) = D(n)`$ for $`n`$ in $`S_k`$;
- on $`G_k`$, $`D'`$ continues the period $`p_k`$: $`D'(x) = D(y)`$ for the $`y`$ in $`(c_k-p_k, c_k]`$ with $`y \equiv x-\sigma_{k-1} \pmod{p_k}`$ (for $`k = 0`$, $`D'(x) = x \bmod 2`$);
- $`D'(x) = x \bmod 2`$ for $`x \le \sigma_{-1}`$.

**(i) New stretches.** Let $`s'_k = s_k+\sigma_{k-1}`$ and $`e'_k = e_k+\sigma_k`$ (and $`s'_0 = 1`$). On $`[s'_k, e'_k]`$, $`D'`$ has period $`p_k`$; and $`D'(x+\sigma_{k-1}) = D(x) = D'(x+\sigma_k)`$ for every $`x`$ in $`[s_k, e_k]`$. This holds because the part up to $`c_k`$ was moved by $`\sigma_{k-1}`$, the part after $`c_k`$ by $`\sigma_k`$, the two moves differ by a multiple of $`p_k`$, and the gap between is filled with the same period. The bounds on $`s_k`$ and $`e_k`$ in (B) make $`[s_k, c_k]`$ and $`(c_k, e_k]`$ parts of $`S_{k-1}`$ and $`S_k`$, so each really is moved as one piece.

**(ii) The start.** For $`x \le L+M`$, $`D'(x) = x \bmod 2`$. On $`S_{-1}`$, $`G_0`$ and the first $`\sigma_{-1}`$ positions this is the definition with even moves. On the part of $`S_0`$ up to $`L`$ it holds because $`M`$ is even.

**(iii) Moved positions obey (R).** Let $`n`$ be in $`S_k`$, $`n \gt L`$, $`n' = n+\sigma_k`$. The values $`D(n-1), D(n-2)`$ are unchanged at $`n'-1, n'-2`$: this is clear if they lie in $`S_k`$, and otherwise $`n-1`$ or $`n-2`$ is $`c_k`$ or $`c_k-1`$, which lie in $`[s_k, e_k]`$, so (i) applies. (For $`k = 0`$ use (ii).) Hence the reads of $`n'`$ are $`a(n)+\sigma_k/2 = a(n)+\sigma_{k-1}`$, and likewise for $`b`$. By (D2) a read $`r`$ of $`n`$ lies in $`[s_{k-1}, e_k]`$.

- If $`r \le c_{k-1}`$ or $`r \gt c_k`$, then $`r`$ is in a stretch and $`D'(r+\sigma_{k-1}) = D(r)`$ by (i), applied to level $`k-1`$ in the first case and level $`k`$ in the second.
- If $`c_{k-1} \lt r \le c_k`$, then $`r`$ is in $`S_{k-1}`$ and $`D'(r+\sigma_{k-1}) = D(r)`$ by definition.
- For $`k = 0`$, positions $`r \le c_0`$ move by $`\sigma_{-1}`$. Their values are $`r \bmod 2`$, and $`\sigma_{-1}`$ is even, so the same holds by (ii).

So all four quantities in (R) agree with those at $`n`$, and (R) holds at $`n'`$.

**(iv) Gap positions obey (R).** For $`k = 0`$ the gap is part of the start. Let $`k \ge 1`$ and $`n'`$ in $`G_k`$. Let $`n`$ be in $`(c_k-p_k, c_k]`$ with $`n' = n+\sigma_{k-1}+jp_k`$. Then $`jp_k \gt 0`$ because $`n'-\sigma_{k-1} \gt c_k \ge n`$, and $`jp_k \lt \sigma_{k-1}+p_k`$ because $`n \gt c_k-p_k`$. Both $`jp_k`$ and $`\sigma_{k-1}`$ are multiples of $`p_k`$, so $`jp_k \le \sigma_{k-1}`$. By (C) $`n-1`$ and $`n-2`$ are at least $`s_k`$, so by (i) $`D'`$ at $`n'-1, n'-2`$ equals $`D`$ at $`n-1, n-2`$. The reads of $`n'`$ are therefore $`r' = r+\sigma_{k-2}+jp_k/2`$ with $`r`$ the reads of $`n`$. By (D1) $`r`$ is in $`[s_{k-1}, e_{k-1}]`$, and $`jp_k/2`$ is a multiple of $`p_{k-1}`$ by (A), with $`jp_k/2 \le \sigma_{k-2}`$. So $`s_{k-1}+\sigma_{k-2} \le r' \le e_{k-1}+\sigma_{k-1}`$: $`r'`$ is in the new stretch of level $`k-1`$, at a multiple of $`p_{k-1}`$ from $`r+\sigma_{k-2}`$. By (i) $`D'(r') = D(r)`$, and (R) holds at $`n'`$ because it holds at $`n`$ ($`n \gt L`$ since $`n \gt s_k`$). For $`k = 1`$ the lower end is 1 and nothing else changes.

*Conclusion.* $`D'`$ satisfies the start and (R) up to $`c_{K+1}+\sigma_K`$, with every read $`r'`$ of $`n'`$ in $`[1, n'-1]`$. Old reads satisfy $`1 \le r \lt n`$ since $`Q \ge 1`$; in (iii) the read moves by $`\sigma_{k-1} \le \sigma_k`$, and in (iv) it moves by $`\sigma_{k-2}+jp_k/2 \lt \sigma_{k-1}+jp_k`$. (R) determines the sequence from the start, so $`D'`$ is the sequence for $`L+M`$, and it lives to $`c_{K+1}+\sigma_K`$. The bound $`c_{K+1} \ge 2^KL`$ is $`c_0 \ge L/2`$. The statement on values is the definition of $`D'`$ on $`G_k`$ and $`S_k`$. ∎

### 2. Any start: proof of Theorem 2

**Filter.** $`h_{-1} = 0`$, $`h_0 = 1`$, $`h_k = -\tfrac12(h_{k-1}+h_{k-2})`$. Then $`h_k^2+\tfrac12h_kh_{k-1}+\tfrac12h_{k-1}^2 = 2^{-k}`$, since this form halves at each step. It is at least $`\tfrac78h_k^2`$, so $`|h_k| \le \sqrt{8/7} \times 2^{-k/2}`$ and $`\sum_{j \ge K}|h_j| \le 3.7 \times 2^{-K/2}`$. The partial sums $`\Sigma_k = h_0+\dots+h_k`$ satisfy $`\Sigma_k+\tfrac12\Sigma_{k-1}+\tfrac12\Sigma_{k-2} = 1`$, so $`x_k = \Sigma_k-\tfrac12`$ satisfies $`x_k = -\tfrac12(x_{k-1}+x_{k-2})`$ with $`x_{-1} = -\tfrac12`$, $`x_0 = \tfrac12`$. By induction $`|x_k| \le \tfrac12`$, that is $`0 \le \Sigma_k \le 1`$.

If $`D = c+E`$ with $`c`$ constant, $`E`$ satisfies (R) as well, since both sides of $`D(n)+\tfrac12D(n-1)+\tfrac12D(n-2) = D(a)+D(b)+\tfrac32`$ change by $`2c`$. With $`f(n) = E(a(n))+E(b(n))+\tfrac32`$ and $`k \ge 1`$,

```math
\text{(2.1)}\quad E(L+k) = \sum_{j=0}^{k-1}h_jf(L+k-j) + h_kE(L) - \tfrac12h_{k-1}E(L-1).
```

(Set $`E = 0`$ on $`n \le L`$. The recursion then has the extra inputs $`-\tfrac12(E(L)+E(L-1))`$ at $`L+1`$ and $`-\tfrac12E(L)`$ at $`L+2`$, and $`-\tfrac12(h_{k-1}+h_{k-2}) = h_k`$.)

**Joint size of two neighbours.** For $`v \in (0, 2]`$ let $`\phi_v(\alpha, \beta)`$ be the maximum of $`\alpha u+\beta w`$ over $`|u|, |w| \le 1`$ with $`|u-w| \le v`$. If $`\alpha\beta \ge 0`$ this is $`|\alpha|+|\beta|`$. Otherwise it is $`\bigl||\alpha|-|\beta|\bigr| + v\min(|\alpha|, |\beta|)`$.

**Theorem 4 (one doubling).** Suppose on $`[1, L]`$, for some $`c`$ and $`t \ge 0`$,

```math
|D-c| \le 7t, \qquad |D(i+1)-D(i)| \le 12t, \qquad c+35t+\tfrac32 \le L.
```

Then on $`[1, N]`$, $`N = \lfloor 2L-2+c-35t \rfloor`$, $`Q`$ is defined and

```math
|D-(c+\tfrac34)| \le 7t', \qquad |D(i+1)-D(i)| \le 12t', \qquad t' = 5t+\tfrac18 .
```

*Proof.* Let $`E = D-c`$. We show by induction on $`n = L+k \le N`$ that both reads of $`n`$ lie in $`[1, L]`$ and that $`-35t \le E(n) \le 35t+\tfrac32`$. If this holds for smaller indices above $`L`$ (and $`|E| \le 7t`$ up to $`L`$), both reads are at most $`(n+2-c+35t)/2 \le L`$ and at least $`(L+\tfrac12-c-35t)/2 \ge 1`$. So $`Q(n)`$ is defined.

Let $`u_i = E(a(L+i))`$, $`w_i = E(a(L+i)+1)`$ and $`w_0 = E(b(L+1))`$. Since $`b(L+i) = a(L+i-1)+1`$, (2.1) reads

```math
E(L+k) = \tfrac32\Sigma_{k-1} + h_0u_k + \sum_{i=1}^{k-1}\bigl(h_{k-i}u_i+h_{k-i-1}w_i\bigr) + h_{k-1}w_0 + \bigl[h_kE(L)-\tfrac12h_{k-1}E(L-1)\bigr].
```

For $`i \lt k`$ both $`a(L+i)`$ and $`a(L+i)+1 = b(L+i+1)`$ are in $`[1, L]`$, so $`|u_i-w_i| \le 12t`$. With $`v = 12/7`$, everything except the $`\tfrac32`$ term is at most $`7t \times M_k`$, where

```math
M_k = 1+\sum_{j=1}^{k-1}\phi_v(h_j, h_{j-1}) + |h_{k-1}| + \phi_v(h_k, -\tfrac12h_{k-1}).
```

Subtract the formula for $`k-1`$ (for $`k = 1`$, subtract $`E(L)`$). $`E(L+k)-E(L+k-1)`$ has the same form with $`g_j = h_j-h_{j-1}`$ ($`g_0 = 1`$, $`g_1 = -\tfrac32`$) in place of $`h_j`$, and constant term $`\tfrac32h_{k-1}`$. So it is at most $`\tfrac32+7t \times J_k`$ in size, with $`J_k`$ the same expression in $`g`$.

**Lemma.** $`M_k \le 5`$ and $`J_k \le 5v = 60/7`$ for all $`k \ge 1`$. For $`k \le 60`$ this is a finite check in exact rational arithmetic (`check_block_growth.py`). For $`k \gt 60`$, $`M_k`$ is at most $`1+\sum_{j \le 60}\phi_v(h_j, h_{j-1})`$ plus a tail below $`4 \times 3.7 \times 2^{-30}`$, and likewise $`J_k`$ with a tail below $`16 \times 3.7 \times 2^{-30}`$. (Each $`\phi`$ is at most the sum of the absolute values of its arguments, $`\sum_{j \ge 60}|h_j| \le 3.7 \times 2^{-30}`$, and $`|g_j| \le |h_j|+|h_{j-1}|`$.) The suprema are $`4.99087\ldots`$ and $`8.53491\ldots`$, the second against $`60/7 = 8.57142\ldots`$

Hence $`E \in [-35t, 35t+\tfrac32]`$, which completes the induction and gives $`|D-c-\tfrac34| \le 35t+\tfrac34 \le 7t'`$. Jumps are at most $`60t+\tfrac32 = 12t'`$. The old values also satisfy both bounds. ∎

*Proof of Theorem 2.* If $`L/m \le 29.6`$ then $`(L/m)^\gamma \le 13`$ and the claim is at most $`L`$. Let $`L/m \gt 29.6`$. Start Theorem 4 with centre $`\kappa_0 = 0`$ in place of $`c`$, and $`t_0 = m/6`$ (jumps are at most $`2m = 12t_0`$). Iterating, $`t_{j+1} = 5t_j+\tfrac18`$ and $`\kappa_j = \tfrac34j`$, so $`t_j+\tfrac1{32} = 5^jT`$ with $`T = m/6+\tfrac1{32} \le 19m/96`$. The lengths satisfy $`L_0 = L`$, $`L_{j+1} \ge 2L_j-3-35t_j`$, and $`35t_j = 7 \times 5^{j+1}T-\tfrac{35}{32}`$. Dividing by $`2^{j+1}`$ and summing,

```math
L_k \ge 2^k\bigl(L-\tfrac{35}3T(2.5^k-1)-1.91\bigr) \ge 2^k\bigl(L-2.31\,m \times 2.5^k\bigr),
```

since $`\tfrac{35}3T \ge 2.3`$. Take the largest $`k`$ with $`2.5^k \le L/(5m)`$; it is at least 1. The hypothesis of Theorem 4, $`\kappa_j+35t_j+\tfrac32 \le L_j`$, holds at each $`j \lt k`$: $`7 \times 5^{j+1}T \le 14T \times 2^j2.5^k \le 0.555 \times 2^jL`$, while $`L_j \ge 2^j \times 0.815L`$, and the difference $`0.26 \times 2^jL`$ exceeds $`\tfrac34j+0.41`$. So $`L_k \ge 0.538 \times 2^kL`$. As $`2.5^{k+1} \gt L/(5m)`$, $`2^k \gt \tfrac12(L/5m)^\gamma \ge 0.147(L/m)^\gamma`$, and $`0.538 \times 0.147 \gt 1/13`$. ∎

### 3. Proof of Theorem 1

`certify 14` was run on every even $`L`$ from 2 to 10,800. The results are in [`certificates-14.tsv`](../code/hofstadter-q-alkan-starts/certificates-14.tsv).

- All 5,400 sequences live to $`2^{15}L`$. This settles $`L \le 4896`$.
- Every even $`L`$ from 4898 to 10,800 has a certificate of depth 14. The least values of $`M`$ that occur there are 256, 512, 768, 1152 and 1536. All divide 4608, and the 2,304 even lengths from 4898 to 9504 cover every even remainder modulo 4608. By Theorem 3 every even $`L \ge 4898`$ lives to at least $`N = 2^{14}L`$, with $`|D| \le 45410`$ up to there, the largest value in the window.
- Apply Theorem 2 to the first $`N`$ terms with $`m = 45410`$. The sequence lives to $`\tfrac1{13}(N/m)^\gamma N`$, which is at least $`580\,L^{1+\gamma} \gt 500\,L^{1.756}`$. For $`L \ge 4898`$ this exceeds $`300000\,L`$. ∎

**What the certificates look like.** For long starts, doubling $`k`$ is one periodic word away from the places where stretches meet, with period 8, 16, 32, …, 1024, 4096, 16384, 131072 for $`k = 1`$ to 11. From $`k = 12`$ on several words occur, depending on $`L`$, and some periods are no longer powers of 2.

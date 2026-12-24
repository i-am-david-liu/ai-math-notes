# A Hofstadter Q-recursion with random index shifts is defined for all n, with probability near 1

> **Status: proved, AI-checked only.** An AI wrote this proof and a second AI session checked it step by step. No human expert has reviewed it. Treat it as a lead, not as an established theorem.
>
> **Who this is for.** Everything before "Full proof", apart from the exact statement, is for any reader. The full proof is for mathematicians and AI models who want to check or extend it.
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
**The rule.** Let $`Q(1), \dots, Q(L)`$ be given positive integers. For $`n \gt L`$,

```math
Q(n) = Q\bigl(n - Q(n-1) + \xi_n\bigr) + Q\bigl(n - Q(n-2) + \xi_{n-1}\bigr).
```

- The $`\xi_n`$ are independent. $`\xi_n`$ is uniform on all integers from $`-R(n)`$ to $`R(n)`$, with $`R(n) = \lfloor n^{\varepsilon} \rfloor`$. $`\xi_L`$ is any fixed integer in its range.
- Each shift is used twice: in the first lookup of step $`n`$ and in the second lookup of step $`n+1`$. In the original rule these two places are always neighbours, and sharing the shift keeps them so.
- The process *dies* if a lookup falls outside $`[1, n-1]`$. With all shifts 0 this is Hofstadter's rule.
- $`D(n) = 2Q(n) - n`$ measures twice the distance from $`n/2`$. $`\lambda = 2+\sqrt2`$ and $`\beta^* = \tfrac12 \log_2 \lambda = 0.88577\ldots`$.

**Theorem A (survival, any start close to n/2).** Let $`\tfrac12 \lt \varepsilon \lt \beta^*`$ and $`0 \lt \kappa \le 0.1`$. There are $`L_0`$, $`C`$ and $`c \gt 0`$, depending on $`\varepsilon`$ and $`\kappa`$ only, such that the following holds for every $`L \ge L_0`$ and every fixed start of positive integers $`Q(1..L)`$ with $`|D| \le m`$ on $`[1, L]`$ and $`1 \le m \le L^{1-\kappa}`$. With probability at least $`1 - L^{-c}`$, $`Q(n)`$ is defined for all $`n`$, and for all $`n \gt L`$

```math
|D(n)| \le C \times \max(m, L^{\varepsilon}) \times (n/L)^{\beta^*} \times n^{\kappa/4} \le n^{1-\kappa/2}.
```

**Corollary.** On the event of Theorem A, almost surely $`\limsup \log|D(n)|/\log n \le \beta^*`$.

**Theorem B (growth from a random start).** Let in addition $`D(i)`$ be independent and uniform on the integers of $`[-m, m]`$ with the parity of $`i`$ (adjusted for $`i \lt m+2`$ so that $`Q(i) \ge 1`$), with $`L^{\varepsilon+\kappa} \le m \le L^{1-\kappa}`$ (so $`\varepsilon+2\kappa \le 1`$). Let $`W_0`$ be the variance of $`D`$ over $`[1, L]`$ and $`W_k`$ the variance over $`(2^{k-1}L, 2^kL]`$. Then with probability at least $`1 - CL^{-c}`$, for **all** $`k \ge 0`$ at once,

```math
|W_{k+1}/W_k - (3 - \rho_k)| \le C L^{-c}, \quad\text{with } \rho_0 = 0 \text{ and } \rho_{k+1} = (\rho_k-1)/(3-\rho_k) \to 1-\sqrt2.
```

So the variance grows per doubling by factors close to 3, 10/3, 17/5, …, within $`CL^{-c}`$ of $`2+\sqrt2`$ for large $`k`$. Also $`c_1\lambda^k m^2 \le W_k \le c_2\lambda^k m^2`$ with absolute constants: the spread of $`D`$ grows like $`n^{\beta^*}`$.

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
Matrix inequalities are in the Loewner order. $`C`$ denotes constants that may change from line to line. "Draw" means the pair of values read through one shift, and "big draw" an unusually large one.

### 1. Setting

$`a_n = n - Q(n-1) = (n+1-D(n-1))/2`$ and $`p_n = a_n + \xi_n`$. The second read is $`a_{n-1}+1+\xi_{n-1} = p_{n-1}+1`$. Adding up $`2Q = D + \text{position}`$ gives exactly

```math
\text{(1.1)}\quad D(n) + \tfrac12 D(n-1) + \tfrac12 D(n-2) = X_n + Y_n + 3/2,
```

with $`X_n = D(p_n) + \xi_n`$ and $`Y_n = D(p_{n-1}+1) + \xi_{n-1}`$.

**Draws.** Put $`Z_i = (X_i, Y_{i+1}) = (D(p_i)+\xi_i, D(p_i+1)+\xi_i)`$, and let $`\mathcal F_i`$ be generated by $`\xi_{L+1..i}`$. Let $`I_i = [a_i-R(i), a_i+R(i)]`$. If $`I_i \cup (I_i+1) \subset [1, i-1]`$, then given $`\mathcal F_{i-1}`$ the draw $`Z_i`$ is uniform over $`p \in I_i`$ of $`(D(p)+p-a_i, D(p+1)+p-a_i)`$. **This is the only use of the jitter.**

**Pairs.** $`V_n = (D(n), D(n+1))`$. With $`h_{-1} = 0`$, $`h_0 = 1`$, $`h_k = -\tfrac12(h_{k-1}+h_{k-2})`$, $`|h_k| \le 1.07 \times 2^{-k/2}`$ and

```math
T_j = \begin{pmatrix} h_j & h_{j-1} \\ h_{j+1} & h_j \end{pmatrix} \quad (j \ge -1),
```

the solution formula is, for $`n \ge L`$,

```math
\text{(1.2)}\quad V_n = B_n + \sum_{i=L+1}^{n+1} T_{n-i} Z_i, \quad\text{where } |B_n| \le C + C(m+R(L))2^{-(n-L)/2}.
```

**Norm.** Put

```math
\Sigma^* = \tfrac12 \begin{pmatrix} 1 & 1-\sqrt2 \\ 1-\sqrt2 & 1 \end{pmatrix} \quad\text{and}\quad N(z)^2 = z^{\mathsf T}(\Sigma^*)^{-1}z = (1+\sqrt2)(x^2+y^2) + 2xy \quad\text{for } z = (x, y).
```

Facts used (matrix inequalities are in the Loewner order):

- (N1) $`\mathcal L(\Sigma) := \sum_j T_j\Sigma T_j^{\mathsf T}`$ is monotone, and $`\mathcal L(\Sigma^*) = \lambda\Sigma^*`$. Monotone, because $`\Sigma \le \Sigma'`$ gives $`T\Sigma T^{\mathsf T} \le T\Sigma'T^{\mathsf T}`$. To compute it, note that $`\mathcal L(\Sigma)`$ is the covariance of $`(u_n, u_{n+1})`$ for the stationary filter $`u_n = -\tfrac12 u_{n-1} - \tfrac12 u_{n-2} + X_n + Y_n`$ driven by independent pairs $`(X_n, Y_{n+1})`$ with covariance $`\Sigma`$. Let $`v`$ be the mean of the two variances in $`\Sigma`$ and $`w`$ the covariance. The input $`X_n + Y_n`$ has variance $`2v`$ and lag-one covariance $`w`$, and no other covariances. The sums $`A_j = \sum_i h_i h_{i+j}`$ are $`A_0 = 3/2`$ and $`A_1 = A_2 = -\tfrac12`$. So $`\mathrm{Var}\, u_n = 2vA_0 + 2wA_1 = 3v - w`$ and $`\mathrm{Cov}(u_n, u_{n+1}) = 2vA_1 + w(A_0+A_2) = w - v`$. Hence $`\mathcal L: (v, w) \to (3v-w, w-v)`$, with equal diagonal entries. The eigenvalues are $`2\pm\sqrt2`$ (and 0), and the top eigenvector is $`v = 1`$, $`w = 1-\sqrt2`$.
- (N2) $`zz^{\mathsf T} \le N(z)^2\Sigma^*`$ (Cauchy–Schwarz).
- (N3) $`\|T_j\|_N \le g := 1.3202`$ for all $`j`$, and $`\|T_j\|_N \le C2^{-j/2}`$. Note $`g \lt \sqrt\lambda = 1.8478`$.
- (N4) $`g_p := \sum_j\|T_j\|_N^p`$ satisfies $`g_p \le 0.68 \times \lambda^{p/2}`$ for $`p \ge 4`$, since $`g_4/\lambda^2 = 0.679`$ and each $`\|T_j\|_N/\sqrt\lambda \lt 1`$.

**Constants.** $`\nu = (\varepsilon-\tfrac12)/4`$. Fix $`p \ge \max(40, 4/\kappa)`$ and $`\theta = (\tfrac12+\nu)/p`$. Then $`\theta \le \kappa/4`$ and $`\theta \le 0.015`$, and

```math
\text{(1.3)}\quad 2p\theta = 1+2\nu \gt 1, \quad\text{and}\quad p\theta = \tfrac12+\nu = \varepsilon - 3\nu \lt \varepsilon.
```

This double inequality is the heart of the proof and the reason for $`\varepsilon \gt \tfrac12`$. Let $`c \gt 0`$ be small depending on $`\varepsilon, \kappa`$, in particular $`c \le (\beta^*-\varepsilon)/2`$. $`C`$ denotes constants depending on $`\varepsilon, \kappa, p`$. $`J = J(n) = \lceil 8\log_2 n\rceil`$.

### 2. The bounds that propagate

$`M = C \times \max(m, L^{\varepsilon})`$, with $`C`$ such that $`N(V_n) \le M`$ for $`n \le L`$ ($`|D(L+1)| \le 3m+2R(L+1)+2`$). Note $`M \le CL^{1-\kappa}`$. Define $`s(x) = A(x) = S(x) = M`$ for $`x \le L`$, and for $`x \gt L`$

- $`s(x) = \Gamma M \times h(x) \times (x/L)^{\beta^*}`$, with $`h(x) = \exp(K_0(1-(x/L)^{-c})) \in [1, e^{K_0}]`$,
- $`A(x) = A_0M \times (x/L)^{\beta^*-c}`$,
- $`S(x) = \Lambda_0 \times x^{\theta} \times s(x)`$.

The constants are chosen in the order $`A_0`$, $`\Gamma \ge A_0`$, $`A_p`$, $`\Lambda_0`$, $`K_0`$, then $`L_0`$. An interval $`K = [x_0, y]`$ of integers is **admissible** if $`|K| \ge R(y)`$. The bounds are:

- (E1) $`|\mathrm{mean}_K D| \le A(y)`$,
- (E2) $`\mathrm{mean}_K V_nV_n^{\mathsf T} \le s(y)^2\Sigma^*`$,
- (E3) $`\mathrm{mean}_K N(V_n)^p \le A_p s(y)^p`$,
- (E4) $`N(V_y) \le S(y)`$.

It suffices to prove (E1)–(E3) for $`|K| \le 2R(y)+2`$: a longer interval splits into admissible ones of such lengths, the bounds are averages, and $`A`$ and $`s`$ are nondecreasing.

Here $`s`$ is only an upper bound for the local spread, so the start need not be random. For $`x \le L`$ all four bounds hold trivially, by (N2).

**Stopping.** Let $`\tau`$ be the first $`n`$ at which one of the bounds, for data in $`[1, n]`$, fails. Below, the draws after $`\tau`$ are replaced by 0, so all bounds may be used at every draw. $`\{\tau \ge i\}`$ is $`\mathcal F_{i-1}`$-measurable.

**Reads.** By (E4), $`|D(n-1)| \le S(n)`$ for $`n \le \tau`$. So all reads of step $`n`$, and the intervals $`I_n`$ and $`I_n+1`$, lie in $`n/2 \times [1-\omega, 1+\omega]`$ with

```math
\omega(n) = C(S(n)+R(n))/n \le C e^{K_0} L^{\theta-\kappa}(n/L)^{-(1-\beta^*-\theta)} + Cn^{\varepsilon-1} \le L^{-c}(n/L)^{-c}.
```

They are inside $`[1, n-3]`$, so the process does not die before $`\tau`$. The intervals $`I_n`$ and $`I_n+1`$ are admissible, having $`2R(n)+1`$ points at positions below $`n`$. Let $`z = z(x) = \lfloor(1+\omega)x/2\rfloor`$, a fixed number, with $`\omega`$ increased by $`O(J/x)`$ if needed. No step in $`x-J..x+1`$ reads beyond $`z`$, and the bounds at all these reads are at most their values at $`z`$. Two cases:

- **Case** $`z \le L`$. Everything read is bounded by $`M`$, and $`R \le CM`$. The new bounds follow if $`A_0, \Gamma, \Lambda_0`$ are large.
- **Case** $`z \gt L`$. Then (2.1) $`s(x)/s(z) \ge \sqrt\lambda \times \exp(c'K_0(x/L)^{-c})`$ with $`c' \gt 0`$. The factor $`(1+\omega)^{-\beta^*}`$ is absorbed. Also $`A(x)/A(z) \ge 2^{\beta^*-c}(1-o(1)) \gt 1.7`$, and $`A(z)/s(z) + R(x)/s(z) \le C(x/L)^{-c}`$, since $`M \ge L^{\varepsilon}`$ and $`c \lt \beta^*-\varepsilon`$.

An interval containing $`L`$ is treated by adding the sums over its two parts. The old part is bounded pointwise by $`M`$, and the concentration errors below are relative to $`R(y) \le |K|`$, whatever the length of the new part.

### 3. (E1): only a gain-1 channel

Sum (1.1) over $`K`$. The left side is $`2\sum_K D + O(S)`$. On the right, $`\sum_K(X_n+Y_n) = \sum_K(X_n+Y_{n+1}) + O(S+R)`$. Since $`\mathbb E\xi_n = 0`$ and $`\xi_n`$ runs over consecutive integers,

```math
\mathbb E[X_n+Y_{n+1} \mid \mathcal F_{n-1}] = \mathrm{mean}_{I_n}D + \mathrm{mean}_{I_n+1}D, \quad\text{of size } \le 2A(z).
```

**No alternating component can enter.** Both coordinates of the draw are averages over full intervals containing both parities. For $`D = (-1)^p \alpha`$, each is at most $`\alpha/(2R+1)`$, wherever $`a_n`$ lies. The parity of $`p`$ is equally mixed in the pair, so the pair structure does not reintroduce it. Therefore

```math
|\mathrm{mean}_K D| \le A(z) + 3/4 + (\text{martingale average}) + C(S+R)/R(y).
```

By Azuma, with increments $`\le C(S(z)+R)`$, the martingale average is $`\le C(S+R) \times y^{\nu/2}/\sqrt{R(y)} \le y^{-0.15}s(z)`$, except with probability $`e^{-y^{\nu/2}}`$. With (2.1) for $`A`$, and since $`y^{-0.15}s(z) \le L^{-c}A(z)`$, this is $`\le A(y)`$. ∎(E1)

For a deterministic start the mean may be as large as $`m`$, but it does not grow, while $`s`$ grows by 1.848 per doubling. That is why any hugging start is allowed.

### 4. (E2) and (E3): second and p-th moments over windows

Write $`\mu_i = \mathbb E[Z_i \mid \mathcal F_{i-1}]`$, so $`|\mu_i| \le 2A(z)`$. Then $`V_n = M_n + r_n`$, where $`M_n = \sum_{n-J \lt i\le n+1} T_{n-i}(Z_i-\mu_i)`$. The rest $`r_n`$ collects $`B_n`$, the predictable part and the draws before $`n-J`$. For $`z \gt L`$, $`N(r_n) \le C A(z) + C \le C(x/L)^{-c}s(z)`$.

**Conditional second moment.** Given $`\mathcal F_{i-1}`$, $`\mathbb E\, Z_iZ_i^{\mathsf T} \le (1+CR/s(z))^2s(z)^2\Sigma^*`$ by (E2) on $`I_i`$. By orthogonality of the martingale differences and (N1),

```math
\text{(4.1)}\quad \mathbb E[M_nM_n^{\mathsf T} \mid \mathcal F_{n-J}] \le \lambda(1+CR/s(z))^2 s(z)^2\Sigma^*.
```

**Conditional p-th moment.** In a Euclidean norm, for every $`\delta \gt 0`$ there is $`C_\delta`$ with

```math
\text{(4.2)}\quad |x+y|^p \le |x|^p + p|x|^{p-2}\langle x,y\rangle + C_\delta|x|^{p-2}|y|^2 + (1+\delta)|y|^p.
```

(If $`|x| \le \eta|y|`$ with $`\eta`$ small, the last term suffices. Otherwise use Taylor's formula.) Apply this to the partial sums of $`M_n`$ in order of $`i`$. The linear term has conditional mean 0. With $`j = n-i`$, $`\mathbb E[N(T_j(Z_i-\mu_i))^2 \mid \mathcal F_{i-1}] \le C2^{-j}s(z)^2`$. By Young's inequality with weights $`\delta 2^{-j/4}`$, the third term is at most $`C\delta 2^{-j/4}|x|^p + C'_\delta 2^{-j/4}s(z)^p`$. The fourth has mean at most $`(1+\delta)\|T_j\|_N^p(1+\delta)A_p s(z)^p`$, for $`A_p`$ large enough to absorb $`\mu_i`$ and $`\xi_i`$. Multiplying up,

```math
\text{(4.3)}\quad \mathbb E[N(M_n)^p \mid \mathcal F_{n-J}] \le [(1+C\delta)g_pA_p + C_\delta]\, s(z)^p.
```

**Concentration.** Use the one value $`J = J(y)`$ for all of $`K`$. Split $`K`$ into $`J+2`$ residue classes. Inside a class, the $`M_n`$ use disjoint, ordered blocks of draws, so $`f(M_n)`$ minus its conditional mean is a martingale difference sequence. By (E4), $`N(M_n) \le C(S(z)+R) \le Cy^{\theta}s(z)`$. Freedman's inequality uses (range $`b`$) and (conditional variance $`\le b \times \mathbb E|f|`$).

- For $`f`$ = the entries of $`M_nM_n^{\mathsf T}`$: $`b = Cy^{2\theta}s^2`$, and the error $`y^{-\nu}s^2`$ relative to $`R(y)`$ terms fails with probability $`\le \exp(-c y^{\varepsilon-2\nu-2\theta}/J^2)`$.
- For $`f = N(M_n)^p`$: $`b = Cy^{p\theta}s^p`$, and a unit error $`s^p`$ fails with probability $`\le \exp(-c y^{\varepsilon-p\theta}/J^2) = \exp(-c y^{3\nu}/J^2)`$, by (1.3).

**(E2).** With $`\rho = C(x/L)^{-c}`$ bounding the ratio $`N(r_n)/s(z)`$, $`(a+b)(a+b)^{\mathsf T} \le (1+\rho)aa^{\mathsf T} + (1+1/\rho)bb^{\mathsf T}`$ gives

```math
\mathrm{mean}_K V_nV_n^{\mathsf T} \le \lambda \times \exp(C(y/L)^{-c}) \times s(z)^2\Sigma^*.
```

By (2.1) this is $`\le s(y)^2\Sigma^*`$ if $`K_0`$ is large. The errors $`y^{-\nu}`$ are smaller than $`(y/L)^{-c}`$ once $`c \le \nu`$.

**(E3).** By Minkowski's inequality in $`L^p`$, $`(\mathrm{mean}_K N(V_n)^p)^{1/p} \le ([(1+C\delta)g_pA_p + C_\delta + 1]^{1/p} + C) \times s(z)`$. By (N4), $`g_p^{1/p} \lt \sqrt\lambda \times 0.68^{1/p}`$. So for $`\delta`$ small and then $`A_p`$ large, the bracket is $`\lt \sqrt\lambda \times A_p^{1/p}`$. ∎

### 5. (E4): never two big draws

Call the draw $`Z_i`$ **big for n** if $`n-J \lt i \le n+1`$ and $`N(Z_i) \gt n^{\theta}s(z)`$. By (E3) on $`I_i`$, $`P(\text{big} \mid \mathcal F_{i-1}) \le Cn^{-p\theta}`$. Conditioning successively,

```math
P(\text{two or more draws are big for } n) \le CJ^2n^{-2p\theta} = CJ^2n^{-1-2\nu}.
```

**This is summable over** $`n \gt L`$, with sum $`\le CL^{-2\nu}\log^2L`$. Outside this event, (1.2) gives

```math
\begin{aligned} N(V_n) &\le g \times (S(z)+CR) + \sum_j\|T_j\|_N \times n^{\theta}s(z) + (\text{draws before } n-J\text{: } \le n^{-3}S) + |B_n| \\ &\le g \times S(z) + C n^{\theta}s(z). \end{aligned}
```

The first term is the single big draw, whose pair is multiplied by one $`T_j`$. This bounds the pair, not only the coordinate. Since $`S(n)/S(z) \ge \sqrt\lambda(1-o(1)) \gt 1.84 \gt g = 1.3202`$, the right side is $`\le S(n) = \Lambda_0n^{\theta}s(n)`$ for $`\Lambda_0`$ large. ∎(E4)

No count of big values is propagated. (E3) says that values above $`n^{\theta}s`$ have density at most $`Cn^{-p\theta}`$ in every window, and (E4) keeps the $`p`$-th powers below $`n^{p\theta} \ll R`$, which is what (E3) needs for concentration. The two bounds support each other exactly when $`\tfrac12 \lt p\theta \lt \varepsilon`$.

**End of proof of Theorem A.** Before $`\tau`$ all bounds hold. The probability that a bound fails at some $`n \gt L`$ is at most $`CL^{-2\nu}\log^2L + \sum_{y \gt L}Cy^{\varepsilon+1}\exp(-y^{c}) \le L^{-c}`$. So $`\tau = \infty`$ with probability $`\ge 1-L^{-c}`$, and $`|D(n)| \le S(n) \le C \max(m,L^{\varepsilon})n^{\theta}(n/L)^{\beta^*}`$, with $`\theta \le \kappa/4`$. Since $`\max(m,L^{\varepsilon}) \le L^{1-\kappa}`$ and $`\beta^* \le 1-\kappa`$, this is $`\le Cn^{1-3\kappa/4} \le n^{1-\kappa/2}`$. ∎

**Proof of the corollary.** Given $`\varepsilon`$ and $`\kappa' \lt \kappa`$, restart at $`N = 2^k`$. The whole past $`[1, N]`$ is then a fixed start with $`|D| \le CN^{1-\kappa/2}`$, where $`C`$ absorbs the first start, and $`\xi_N`$ is given. This satisfies the hypothesis for $`N^{\kappa'}`$ for every small $`\kappa' \le \kappa/3`$. Theorem A then gives $`|D(n)| \le C_N n^{\beta^*+\kappa'/4}`$ for all $`n \gt N`$, except with probability $`N^{-c(\kappa')}`$. These are summable over $`k`$, so almost surely the bound holds from some $`N`$ on. Let $`\kappa' \to 0`$. ∎

### 6. Theorem B

Now $`M`$ is of order $`m`$, all start window means at positions $`\ge L/3`$ are $`\le mL^{-c}`$ (Hoeffding; nothing lower is read), and $`R(L)/m \le L^{-\kappa}`$. Repeat §3 with $`A(x) = CL^{-c}M(x/L)^{\beta^*-c}`$. All relative errors in §4 become $`\le e(x) := CL^{-c}(x/L)^{-c}`$, and they now hold in both directions, because (4.1) becomes an identity up to such errors.

**Stopping, for lower bounds.** With draws set to 0 after $`\tau`$, the conditional covariance could fall below its target when $`\tau`$ lies inside the memory window. So for Theorem B let $`\tau`$ also include the first failure of the Claim below, and after $`\tau`$ replace each draw by an independent, bounded, mean-zero pair with covariance $`U_k`$, $`k`$ being the level read. All estimates then hold in both directions up to and beyond $`\tau`$, and as before $`\tau = \infty`$ with probability $`\ge 1-CL^{-c}`$. With this,

```math
\begin{aligned} \text{(6.1)}\quad \mathbb E[M_nM_n^{\mathsf T} \mid \mathcal F_{n-J}] = {}&\mathbb E\Bigl[\sum_iT_{n-i} \times (\mathrm{mean}_{I_i}VV^{\mathsf T}) \times T_{n-i}^{\mathsf T} \Bigm| \mathcal F_{n-J}\Bigr] \\ &+ O(e(n)s(z)^2)\Sigma^*. \end{aligned}
```

Let $`U_0 = (m^2/3) \times \mathrm{Id}`$ and $`U_{k+1} = \mathcal L(U_k)`$. On matrices with equal diagonal $`v`$ and off-diagonal $`w`$, $`\mathcal L`$ is $`(v, w) \to (3v-w, w-v)`$, so $`(U_{k+1})_{11}/(U_k)_{11} = 3-\rho_k`$, and $`U_k`$ is between constant multiples of $`\lambda^km^2\Sigma^*`$.

**Regular positions.** Let $`w_0 = 0`$ and $`w_{k+1} = w_k + C \sup_{n\ge2^kL}\omega(n) + CL^{-c}`$. Here the last term is replaced by a geometric sequence with sum $`CL^{-c}`$, so $`\sup w_k \le CL^{-c}`$. Call $`x`$ $`k`$-regular if $`2^{k-1}L(1+w_k) \le x \le 2^kL(1-w_k)`$, and for $`k = 0`$ if $`L/3 \le x \lt L`$. If $`n`$ is $`(k+1)`$-regular, all intervals read in steps $`n-J..n+1`$ are $`k`$-regular.

**Claim.** For every admissible $`K`$ of $`k`$-regular positions, $`-\eta_k\lambda^km^2\Sigma^* \le \mathrm{mean}_K VV^{\mathsf T} - U_k \le \eta_k\lambda^km^2\Sigma^*`$, with $`\eta_k \le CL^{-c}`$.

For $`k = 0`$ this is Hoeffding's inequality (the products $`D(p)D(p+1)`$ are 1-dependent). For the step, the conditional covariances of a $`(k+1)`$-regular window are $`\mathcal L`$ applied, term by term, to matrices within $`\pm\eta_k\lambda^km^2\Sigma^*`$ of $`U_k`$. By (N1) the result is within $`\pm\eta_k\lambda^{k+1}m^2\Sigma^*`$ of $`U_{k+1}`$, whichever windows the path visits. Concentration and the remaining errors add $`e(2^kL)`$. So $`\eta_{k+1} \le \eta_k + Ce(2^kL)`$, and the sum converges to $`CL^{-c}`$.

Cut the $`k`$-regular part of block $`k`$ into admissible intervals. The irregular part is a fraction $`\le CL^{-c}`$ of the block and has mean square $`\le C\lambda^km^2`$ by (E2). The block mean is $`\le CL^{-c}\lambda^{k/2}m`$ by (E1). Hence $`W_k = (U_k)_{11}(1+O(L^{-c}))`$ for all $`k`$. ∎

### 7. Limits of the method

- **Why** $`\varepsilon \gt \tfrac12`$. With $`J_0`$ big draws allowed per memory, the requirement is $`(J_0+1)p\theta \gt 1`$ and $`p\theta \lt \varepsilon`$, that is $`\varepsilon \gt 1/(J_0+1)`$. But two big draws can raise the maximum by 2.2248 per doubling in any norm (`check_b.py`), above 1.8478 and even above 2. Going below ½ needs a proof that the path seldom returns to windows holding the largest values.
- **Polylog threshold.** With second moments only ($`p = 2`$), (1.3) would need $`\theta \gt \tfrac14`$, and the bound $`n^{\beta^*+\frac14}`$ is useless. With a count of values above $`K \times s \times \sqrt{\log n}`$, one big value produces up to order $`\log n`$ affected values, so the count bound multiplies by $`\log n`$ per doubling unless levels are graded. The $`p`$-th moment is that grading.
- **Why** $`\varepsilon \lt \beta^*`$. This is used in $`R/s \to 0`$. For larger $`\varepsilon`$ the jitter itself drives $`D`$.
- **Why** $`m \le L^{1-\kappa}`$ rather than $`m \le cL`$. The factor $`n^{\theta}`$ in $`S`$ costs this. The tail bound is polynomial, not $`\sqrt{\log n}`$.
- **True rule.** (1.1) without $`\xi`$, (1.2) and (N1)–(N4) hold. The conditional law of a draw, hence §§3–6, does not.
- $`L_0`$ is not computed and is astronomically large ($`p \ge 40`$). The simulation illustrates the statements, and does not test the constants.

### 8. Simulation

$`R`$ is refreshed every 64 steps. Random start, $`L = 32768`$, $`m = 2000`$, 5 seeds, 12 doublings, $`n \le 1.3 \times 10^8`$. "window mean" and "alternating" are the largest $`|\mathrm{mean}\, D|`$ and $`|\mathrm{mean}\, (-1)^nD|`$ over disjoint windows of $`2R+1`$, in units of $`\sigma`$. sup is $`\max N(V_n)/\sigma`$.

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

No run died. The first ratios are far from 3 because $`R`$ is not small against $`m`$ here, and $`m`$ is not small against $`L`$. The excess in the first ratio is $`2 \times \mathrm{mean}(R^2)/m^2 + a \times m/L`$. The first term is the exact contribution of $`\xi`$. The second comes from the block edges. Four runs with different $`(L, m)`$ give the same $`a`$ = 5.35–5.90 (`check_b.py`). In the regime of Theorem B ($`L = 2^{20}`$, $`m = 30000`$, $`\varepsilon = 0.55`$) the ratios are 3.177, 3.354, 3.409, 3.423, 3.423, 3.419, 3.421, 3.419.

Deterministic starts (constant $`D = m`$, runs of $`\pm m`$, Alkan's start; one seed each) also survive all 12 doublings, with last ratios 3.4200, 3.4175 and 3.4196. For $`D = m`$ the mean stays near $`m`$ while $`\sigma`$ grows, so mean/σ falls from 6.4 to 0.005, as §3 says.

#!/usr/bin/env python3
"""Checks for section 2 of the note. Usage: python3 check_block_growth.py  (exit 0 = all pass; one process, stdlib only).
Names in the output: T4 is Theorem 4 of the note, T5 its Theorem 2, T1 to T3 are weaker or sharper relatives not used there.
Sequences: exact integers. Constants: exact Fractions with a proved tail bound.
Floats appear only in the powers x^gamma, padded by 1e-9 relative against us."""
import math, random, sys, itertools, time
from fractions import Fraction as F
random.seed(20261223); T0 = time.time(); count = {}

def check(ok, name, info=None):
    if not ok:
        print("FAIL", name, info); sys.exit(1)
    count[name] = count.get(name, 0) + 1

# ---------- constants ----------
N0 = 60
h = [F(1), F(-1, 2)]
while len(h) < N0 + 3: h.append(-(h[-1] + h[-2]) / 2)
g = [F(1)] + [h[i] - h[i-1] for i in range(1, len(h))]
for k in range(1, len(h)):                       # invariant form
    check(h[k]**2 + h[k]*h[k-1]/2 + h[k-1]**2/2 == F(1, 2**k), "q-form")
TAIL = F(37, 10) / 2**(N0//2)                    # >= sum_{j>=N0}|h_j|  (3.7 > sqrt(8/7)/(1-1/sqrt2))
check((3.7*(1 - 2**-.5))**2 > 8/7, "tail const")
H_lo = sum(map(abs, h[:N0])); H_hi = H_lo + TAIL
check(F(263829, 10**5) < H_lo and H_hi < F(263830, 10**5), "H enclosure")
G = 2*H_hi

def phi(a, b, v):
    a_, b_ = abs(a), abs(b)
    return a_ + b_ if a*b >= 0 else abs(a_ - b_) + min(v, 2)*min(a_, b_)
def blk(x, k, v):
    return 1 + sum(phi(x[j], x[j-1], v) for j in range(1, k)) + abs(x[k-1]) + phi(x[k], -x[k-1]/2, v)
def sup_blk(x, v, slack):
    head = max(blk(x, k, v) for k in range(1, N0+1))
    far = 1 + sum(phi(x[j], x[j-1], v) for j in range(1, N0+1)) + slack
    return max(head, far)
v0 = F(12, 7)
M0 = sup_blk(h, v0, 4*TAIL); J0 = sup_blk(g, v0, 16*TAIL)
check(M0 <= 5 and J0 <= 5*v0, "pair constants <= 5", (float(M0), float(J0/v0)))
M2 = sup_blk(h, F(2), 4*TAIL); J2 = sup_blk(g, F(2), 16*TAIL); Mz = sup_blk(h, F(0), 4*TAIL)
Jz = sup_blk(g, F(0), 16*TAIL)
check(M2 <= G + F(1, 10**6), "v=2 gives G")
for v in (F(0), F(2)):                   # M_k(v) <= Gamma(v) + 1e-6, affine in v so endpoints suffice
    low = 1 + sum(phi(h[j], h[j-1], v) for j in range(1, N0+1))
    check(sup_blk(h, v, 4*TAIL) <= low + F(1, 10**6), "M_k <= Gamma", float(v))
two = M2*sup_blk(h, J2/M2, 4*TAIL)      # after one block: |D|<=M2 m, |dD|<=J2 m
check(two < F(264, 10) < (2*H_lo)**2, "two-block < 26.4 < G^2", float(two))
lam = max(abs(r) for r in [ (float(Mz+(J2-Jz)/2)+s*math.sqrt(float((Mz-(J2-Jz)/2)**2+4*(M2-Mz)/2*Jz)))/2 for s in (1,-1)])
print("H in [%.8f, %.8f]  G'=%.6f slope %.6f  A=%.6f slope %.6f  lambda=%.5f" % (H_lo, H_hi, Mz, (M2-Mz)/2, Jz, (J2-Jz)/2, lam))
print("pair constants at v=12/7: %.5f, %.5f; two blocks %.4f vs G^2 %.4f" % (M0, J0/v0, two, G*G))

# ---------- running the rule ----------
def run(start, N, reads=None):
    """start: list D(1..L).  Returns Q (1-based) up to N or to death."""
    q = [0]
    for i, d in enumerate(start, 1):
        assert (i + d) % 2 == 0 and i + d >= 2, (i, d)
        q.append((i + d)//2)
    for n in range(len(start)+1, N+1):
        x, y = q[n-1], q[n-2]
        if x >= n or y >= n: break
        if reads is not None: reads.append((n-x, n-y))
        q.append(q[n-x] + q[n-y])
    return q

def check_block(D, c, r, name):
    """Theorem 1 for the start D in [c-r, c+r]."""
    L = len(D)
    if c + G*r + F(3, 2) > L: return False
    N = math.floor(2*L - 2 + c - G*r)
    rd = []; q = run(D, N, rd)
    check(len(q) - 1 >= N, name + " survival", (L, c, r))
    new = [2*q[n] - n for n in range(L+1, N+1)]
    if new:
        check(c - G*r <= min(new) and max(new) <= c + G*r + F(3, 2), name + " range", (L, c, r))
        check(max(map(max, rd)) <= L and min(map(min, rd)) >= (L + F(1, 2) - c - G*r)/2, name + " reads", (L, c, r))
    return True

def check_pair(D, name):
    """Theorem 4 for the start D: smallest t with |D-c|<=7t, |dD|<=12t."""
    L = len(D); c = F(max(D) + min(D), 2)
    t = max(F(max(D) - min(D), 14), F(max(abs(D[i+1]-D[i]) for i in range(L-1)), 12))
    if c + 35*t + F(3, 2) > L: return False
    N = math.floor(2*L - 2 + c - 35*t); q = run(D, N)
    check(len(q) - 1 >= N, name + " survival", L)
    E = [2*q[n] - n for n in range(1, N+1)]
    t1 = 5*t + F(1, 8); c1 = c + F(3, 4)
    check(c1 - 7*t1 <= min(E) and max(E) <= c1 + 7*t1, name + " range", (L, t))
    check(max(abs(E[i+1]-E[i]) for i in range(N-1)) <= 12*t1, name + " jumps", (L, t))
    return True

# ---------- starts ----------
def par(i, x, m):                     # integer of the parity of i near x, inside [-m,m] and with Q>=1
    x = max(-m, min(m, x)); 
    if (x - i) % 2: x += -1 if x > 0 else 1
    return max(x, 2 - i)
def rnd(L, m, kind):
    if kind == 0: return [par(i, random.randint(-m, m), m) for i in range(1, L+1)]
    if kind == 1: return [par(i, random.choice((-m, m)), m) for i in range(1, L+1)]
    if kind == 2:
        w = random.randint(1, L); s = random.randint(0, L)
        return [par(i, m if ((i+s)//w) % 2 else -m, m) for i in range(1, L+1)]
    x, out = 0, []                    # slow walk: small jumps
    for i in range(1, L+1):
        x = max(-m, min(m, x + random.choice((-1, 1)))); out.append(par(i, x, m))
    return out

# Theorem 1/4: exhaustive for m=1
for L in range(7, 21):
    odd = [i for i in range(L) if i % 2 == 0][1:]        # D(1)=1 forced by Q(1)>=1
    for s in itertools.product((-1, 1), repeat=len(odd)):
        D = [0]*L; D[0] = 1
        for i, e in zip(odd, s): D[i] = e
        check_block(D, F(0), F(1), "T1 exhaustive m=1")
# random and structured
for _ in range(2500):
    m = random.choice((1, 2, 3, 5, 9, 20, 40)); L = random.randint(7*m, 7*m + random.choice((5, 100, 600)))
    D = rnd(L, m, random.randrange(4)); mm = max(map(abs, D))
    check_block(D, F(0), F(mm), "T1 random"); 
    check_block(D, F(max(D)+min(D), 2), F(max(D)-min(D), 2), "T1 centred"); check_pair(D, "T4 random")

# ---------- Theorem 3: the construction, for jump bound v*m ----------
def sharp(m, L, K, v, functional="D"):
    X = h if functional == "D" else g
    W = math.ceil(2/v); S = 2*W + 2; V = v*m
    fix = {}                                             # prescribed D
    def rp(i, x):                                        # parity rounding toward 0
        x = math.floor(abs(x))*(1 if x >= 0 else -1)
        return x if (x - i) % 2 == 0 else x - (1 if x > 0 else -1)
    def place(p, U, w):
        fix[p], fix[p+1] = U, w
        for i in range(1, W+1):
            for pos, val in ((p-i, U), (p+1+i, w)):
                assert pos not in fix, "collision"
                fix[pos] = rp(pos, F(val*(W-i), W)) if i < W else pos % 2
    fix[L] = L % 2; fix[L-1] = 2*S + (L-1) % 2
    D = {L: fix[L], L-1: fix[L-1]}
    P = [(L + 3 - D[L-1])//2 - 1]
    s = 1 if X[K-1] >= 0 else -1
    place(P[0], rp(P[0], s*m), rp(P[0]+1, s*m))
    for k in range(1, K+1):
        n = L + k; p = (n + 1 - D[n-1])//2; b = (n + 2 - D[n-2])//2
        check(b == P[-1] + 1 and p not in fix, "T3 fresh reads")
        P.append(p)
        al, be = X[K-k], (X[K-k-1] if k < K else F(0))
        su, sw = (1 if al >= 0 else -1), (1 if be >= 0 else -1)
        if k == K or al*be >= 0: u, w = su*m, (sw if be else su)*m
        elif abs(al) >= abs(be): u, w = su*m, su*m - su*V
        else: w = sw*m; u = w - sw*V
        w = rp(p+1, w); lo, hi = max(-m, w - V), min(m, w + V)
        cand = sorted((x for x in range(math.ceil(lo), math.floor(hi)+1) if (x - p) % 2 == 0), key=lambda x: abs(x-u)) \
            if m <= 5000 else None
        if cand is None:
            c0 = rp(p, max(lo, min(hi, u))); R = 4*S*(K+2)
            cand = sorted((x for x in range(c0-2*R, c0+2*R+1, 2) if lo <= x <= hi), key=lambda x: abs(x-u))
        for U in cand:
            q = (p + U)//2 + (b + fix[b])//2; d = 2*q - n; nxt = (n + 2 - d)//2
            if k == K or all(abs(nxt - z) >= S for z in P): break
        else: check(False, "T3 candidate")
        check(abs(U - u) <= 4*S*(K+1) + 4, "T3 loss", (U, u))
        place(p, U, w); D[n] = d
    start = [fix.get(i, i % 2) for i in range(1, L+1)]
    check(max(map(abs, start)) <= m, "T3 |D|<=m")
    check(max(abs(start[i+1]-start[i]) for i in range(L-1)) <= V, "T3 jumps")
    rd = []; q = run(start, L+K, rd); check(len(q) == L+K+1, "T3 run")
    check(all(2*q[n]-n == D[n] for n in range(L+1, L+K+1)), "T3 replay")
    flat = [x for pr in rd for x in pr]
    check(len(set(flat)) == 2*K, "T3 reads distinct")
    val = D[L+K] if functional == "D" else D[L+K] - D[L+K-1]
    GK = 1 + sum(phi(X[j], X[j-1], v) for j in range(1, K)) + abs(X[K-1])
    eta = 4*S*(K+1) + 4; norm = 2*H_hi if functional == "D" else 4*H_hi
    lossb = norm*eta + 2*(2*S+1) + 3
    check(val >= GK*m - lossb, "T3 lower bound", (m, K, float(v), val/m, float(GK)))
    if functional == "D": check(check_block(start, F(0), F(m), "T3 start in T1"), "T3 in range")
    check_pair(start, "T3 start in T4")
    return val/m, float(GK)
for m, K, extra in ((300, 6, 0), (2000, 12, 0), (2000, 12, 777), (20000, 16, 1), (100000, 20, 0)):
    for v in ((F(2), F(1), F(1, 4)) if m == 2000 else (F(2),)):
        L = 8*m + K + 2*math.ceil(2/v) + 7 + extra
        r = sharp(m, L, K, v); print("T3 m=%d K=%d v=%.2f: D(L+K)/m = %.4f  (limit m->inf %.4f)" % (m, K, v, *r))
r = sharp(20000, 160050, 16, F(2), "jump"); print("T3 jump functional: %.4f (limit %.4f)" % r)

# ---------- Theorems 2 and 5: hand constants, by running the proved recursions ----------
g1 = math.log(2)/math.log(float(H_lo)); g2 = math.log(2)/math.log(2.5)
def target(c, x, gam, L): return c * x**gam * L * (1 + 1e-9)
def guaranteed(L, c, par_, step):        # best length the block theorem certifies
    best = L
    while True:
        need, loss, par2 = step(par_)
        if c + need + F(3, 2) > L: return best
        L = max(L, math.floor(2*L - 2 + c - loss)); c += F(3, 4); par_ = par2
        if L <= best: return best
        best = L
s1 = lambda r: (G*r, G*r, G*r + F(3, 4)); s2 = lambda t: (35*t, 35*t, 5*t + F(1, 8))
gG = lambda L, m: guaranteed(L, F(0), F(m), s1)
gP = lambda L, m: guaranteed(L, F(0), F(m)/6, s2)
for m in (1, 2, 3, 7, 50, 1000):
    xs = {int(1.13**i) for i in range(1, 220)} | set(range(1, 400))
    for x in xs:
        L = max(2, x*m); 
        check(gG(L, m) >= target(1/11, L/m, g1, L) or target(1/11, L/m, g1, L) <= L, "T2 constant 1/11", (L, m))
        check(gP(L, m) >= target(1/13, L/m, g2, L) or target(1/13, L/m, g2, L) <= L, "T5 constant 1/13", (L, m))
for L in list(range(2, 4000)) + [int(1.2**i) for i in range(46, 140)]:
    check(guaranteed(L, F(1, 2), F(1, 2), s1) >= target(1/8, L, g1, L) or target(1/8, L, g1, L) <= L, "Alkan 1/8 certified", L)
    check(guaranteed(L, F(1, 2), F(1, 12), s2) >= target(1/9, L, g2, L) or target(1/9, L, g2, L) <= L, "Alkan 1/9 certified", L)
# actual sequences
for _ in range(400):
    m = random.choice((1, 1, 2, 3, 6, 15)); L = random.randint(2, 60*m + 200)
    D = rnd(L, m, random.randrange(4)); mm = max(map(abs, D))
    X = math.ceil(max(target(1/11, L/mm, g1, L), target(1/13, L/mm, g2, L)))
    check(len(run(D, X)) - 1 >= X, "T2/T5 actual survival", (L, mm))
for d in list(range(1, 60)) + [100, 250, 500, 1000, 2000]:
    L = 2*d; X = math.ceil(max(target(1/8, L, g1, L), target(1/9, L, g2, L)))
    check(len(run([i % 2 for i in range(1, L+1)], X)) - 1 >= X, "Alkan actual survival", L)
# iterated pair class along real orbits
for d in (20, 200, 2000):
    L = 2*d; c, t = F(1, 2), F(1, 12); q = run([i % 2 for i in range(1, L+1)], 200*L)
    while c + 35*t + F(3, 2) <= L:
        L = math.floor(2*L - 2 + c - 35*t); t = 5*t + F(1, 8); c += F(3, 4)
        check(len(q) > L, "T4 iterated survival", (d, L, len(q)))
        E = [2*q[n]-n for n in range(1, L+1)]
        check(c-7*t <= min(E) and max(E) <= c+7*t and max(abs(E[i+1]-E[i]) for i in range(L-1)) <= 12*t, "T4 iterated on Alkan")
for k, n in count.items(): print("  ok %-28s %d" % (k, n))
print("ALL PASS in %.1fs" % (time.time() - T0))

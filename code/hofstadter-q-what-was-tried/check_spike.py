#!/usr/bin/env python3
"""Chains of doublings from one unusual value. Usage: python3 check_spike.py [part]; exit 0 = all pass.
Without a part it runs the parts 1a 1b 2 3a 3b 4a 4b side by side.
Exact integer runs of Q(n)=Q(n-Q(n-1))+Q(n-Q(n-2)); up to about 150 MB per part."""
import sys, time, subprocess
from array import array
T0 = time.time(); count = {}
PARTS = ("1a", "1b", "2", "3a", "3b", "4a", "4b")
if len(sys.argv) < 2:
    ps = [(k, subprocess.Popen([sys.executable, __file__, k], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)) for k in PARTS]
    bad = 0
    for k, pr in ps:
        out = pr.communicate()[0]; bad += pr.returncode != 0; print("[%s] exit %d\n%s" % (k, pr.returncode, out.rstrip()))
    print("ALL PARTS PASS" if not bad else "%d PARTS FAILED" % bad, "in %.1fs" % (time.time()-T0)); sys.exit(bad != 0)
part = sys.argv[1]
assert part in PARTS, part
def check(ok, name, info=None):
    if not ok: print("FAIL", name, info); sys.exit(1)
    count[name] = count.get(name, 0) + 1

def start(L, x, S, R=0):
    """Alkan start D(i) = i mod 2, flat run D(x-k) = k-1 (k <= R), spike D(x) = S (parity-fixed down)."""
    D = [i % 2 for i in range(1, L+1)]
    for k in range(1, R+1): D[x-k-1] = k-1
    if (S - x) % 2: S -= 1
    D[x-1] = S
    return D
def run(D, N):
    L = len(D); q = array('i', [0])*(N+1)
    for i, d in enumerate(D, 1):
        assert (i+d) % 2 == 0 and i+d >= 2; q[i] = (i+d)//2
    n = L+1
    while n <= N:
        a = q[n-1]; b = q[n-2]
        if a >= n or b >= n: break
        q[n] = q[n-a]+q[n-b]; n += 1
    return q, n-1                      # q valid on [1, n-1]
Dv = lambda q, n: 2*q[n]-n
def chain(q, top, x, S0):
    """number of exact doublings D(z')=2D(z)+1, z'=2z-1, starting at z=x."""
    z, M, j = x, Dv(q, x), 0
    while 2*z-1 <= top and Dv(q, 2*z-1) == 2*M+1: z, M, j = 2*z-1, 2*M+1, j+1
    return j
def runlen(q, y):                      # largest r with Q constant (y-1)/2 on [y-r, y-1]
    r = 0
    while y-1-r >= 1 and 2*q[y-1-r] == y-1: r += 1
    return r
def entry(q, y, r):
    """Lemma 2: some k in [2, r+1] whose step n = 2y-1-k reads a, b in [y-r, y-2]."""
    z = 2*y-1
    for k in range(2, r+2):
        n = z-k; a = n-q[n-1]; b = n-q[n-2]
        if y-r <= a <= y-2 and y-r <= b <= y-2: return k
    return None

# 1. the reviewer's numbers ------------------------------------------------------
for L, x, S, G, want in ((4096, 2053, 39, 9, [39, 79, 159, 319, 639, 1279, 2559, 5119, 7635, 8575]),
                          (65536, 32777, 599, 9, [599, 1199, 2399, 4799, 9599, 19199, 38399, 76799, 77081, 97688])):
    if part != {4096: "1a", 65536: "1b"}[L]: continue
    q, top = run(start(L, x, S), L << G)
    check(top == L << G, "reviewer run survives", L)
    sups = [max(abs(Dv(q, n)) for n in range(1, L+1))] + \
           [max(abs(Dv(q, n)) for n in range((L << g)+1, (L << (g+1))+1)) for g in range(G)]
    check(sups == want, "reviewer block sups", (L, sups))
    J = chain(q, top, x, S); check(J == 7, "seven doublings", (L, J))
    zs = [((x-1) << j)+1 for j in range(J+2)]
    for j in range(J+1):
        y, z = zs[j], zs[j+1]; r = runlen(q, y); k = entry(q, y, r)
        ok = Dv(q, z) == 2*Dv(q, y)+1
        pair = (Dv(q, z-2), Dv(q, z-1)) == (1, 0)
        check(ok == (j < J) and pair == ok and (k is not None) == ok, "Lemma 2 iff doubling", (L, j, r, k))
        if ok: check(q[z-q[z-1]] == q[y] and z-q[z-1] == y and z-q[z-2] == y, "both reads hit the spike")
    # the failing step: first n in (z_7, z_8) reading at or past z_7
    y, z = zs[J], zs[J+1]
    bad = next(n for n in range(y+1, z) if max(n-q[n-1], n-q[n-2]) >= y)
    print("L=%d: sups %s; break at stage %d: step z-%d reads %s (spike or its wake), D(n-1),D(n-2)=%d,%d" %
          (L, sups, J+1, z-bad, (bad-q[bad-1]-y, bad-q[bad-2]-y), Dv(q, bad-1), Dv(q, bad-2)))
    if L == 4096:
        check(z-bad == 12 and bad-q[bad-2] == y and Dv(q, bad-2) == -11, "run 1 break step")
        # Alkan's own sequence (S=1) carries the same chain; at the J doublings the left pairs do not see S
        # (at the break they do: step z_8 - 12 reads the spike)
        for S2 in (1, 3, 41, 301):
            q2, t2 = run(start(L, x, S2), zs[J+1])
            check(chain(q2, t2, x, S2) == J, "same J for S", S2)
            check(all(q2[z-1] == q[z-1] and q2[z-2] == q[z-2] for z in zs[1:J+1]), "left pairs independent of S", S2)
    del q

# 2. Lemma 1 on every step of a run (algebra, checked) ----------------------------
if part == "2":
    q, top = run(start(1024, 517, 39), 1024 << 6); locks = 0
    for n in range(1025, top+1):
        if q[n-1] == q[n-2]:
            y = n-q[n-1]; locks += 1
            check(n == 2*y-1+Dv(q, n-1) and Dv(q, n) == 2*Dv(q, y)+1-Dv(q, n-1), "Lemma 1")
    check(locks > 1000, "Lemma 1 exercised", locks)

# 3. scale freedom: J depends on c = x - L/2 and S, not on L ------------------------
tab = {}                              # (L = 65536 gives the same rows: checked separately)
for S in {"3a": (39,), "3b": (599,)}.get(part, ()):
    row = []
    for c in range(1, 16, 2):
        x = 2048+c; q, top = run(start(4096, x, S), ((x-1) << 9)+3); row.append(chain(q, top, x, S))
    tab[S] = row
want = {39: [5, 0, 7, 0, 4, 0, 4, 0], 599: [1, 0, 2, 0, 7, 0, 6, 0]}
for S in tab: print("J by c=1,3,..,15 at L=4096:", tab); check(tab[S] == want[S], "J table", tab)
W = 40; ref = None                    # frame windows F_j(i) = D(z_j + i), -W <= i <= 0, identical across L
for L in (512, 1024, 4096) if part == "3a" else ():
    x = L//2+5; q, top = run(start(L, x, 39), ((x-1) << 9)+3)
    fr = [tuple(Dv(q, ((x-1) << j)+1+i) for i in range(-W, 1)) for j in range(1, 10)]
    if ref is None: ref = fr
    check(fr == ref, "frames identical across L", L)

# 4. flat runs buy doublings -----------------------------------------------------------
best = {}
for R, xs, G in ((16, (97, 101, 105), 8), (64, (241, 245, 249, 281), 10), (256, (817, 821, 825, 857), 11)) if part == "4a" else ():
    L = 4*R+64; best[R] = max(chain(*run(start(L, x, R+3, R), ((x-1) << G)+3), x, R+3) for x in xs)
if part == "4b":
    L, x, R = 4096, 3501, 1024; q, top = run(start(L, x, R+3, R), ((x-1) << 12)+3)
    best[R] = chain(q, top, x, R+3)
    check([runlen(q, ((x-1) << j)+1) for j in range(1, 11)] == [R+1]*10, "flat run copied exactly")
    check(all(entry(q, ((x-1) << j)+1, R+1) for j in range(1, 11)), "flat run renewed by Lemma 2")
want = {16: 2, 64: 7, 256: 8, 1024: 11}
for R in best: print("max doublings with flat run %d, spike R+3: %d" % (R, best[R])); check(best[R] == want[R], "flat-run table", best)

for k, v in count.items(): print("  ok %-32s %d" % (k, v))
print("PASS in %.1fs" % (time.time()-T0))

"""Checks for the note on a random start. usage: python3 check_start.py   (standard library and gcc; ends with ALL PASS)
Constants in exact fractions, Lemma 3's label patterns for short paths, the block theorem on random starts, simulated ratios."""
import math, os, pathlib, random, subprocess, sys, tempfile
from fractions import Fraction as F
HERE = pathlib.Path(__file__).resolve().parent
def check(ok, name):
    print("ok  " if ok else "FAIL", name)
    if not ok: sys.exit(1)

# filter constants (section 0)
h = [F(1), F(-1, 2)]
while len(h) < 121: h.append(-(h[-1] + h[-2])/2)
check(all(h[k]**2 + h[k]*h[k-1]/2 + h[k-1]**2/2 == F(1, 2**k) for k in range(1, 121)), "quadratic form halves")
check(all(h[k]**2 * 7 <= 8*F(1, 2**k) for k in range(121)) and 8/7 < 1.07**2, "|h_k| <= 1.07 x 2^(-k/2)")
s = [sum(h[:k+1]) for k in range(121)]
check(all(0 <= x <= 1 for x in s), "partial sums in [0, 1] (0.2)")
H = float(sum(map(abs, h))); G = 2*H
check(2.638 < H < 2.639 and 5.276 < G < 5.277, "H = 2.638..., G = 5.276...")
A = [sum(h[i]*h[i+j] for i in range(121-j)) for j in range(3)]
check(all(abs(a-b) < F(1, 2**50) for a, b in zip(A, (F(3, 2), F(-1, 2), F(-1, 2)))), "A_0 = 3/2, A_1 = A_2 = -1/2")
rho, seen = F(0), []
for _ in range(5): seen.append(3-rho); rho = (rho-1)/(3-rho)
check(seen == [F(3), F(10, 3), F(17, 5), F(58, 17), F(99, 29)], "model ratios of Proposition 7")
for _ in range(40): rho = (rho-1)/(3-rho)
check(abs(float(3-rho) - (2+math.sqrt(2))) < 1e-12, "model ratio tends to 2 + sqrt 2")

# block theorem on random starts
random.seed(1)
for trial in range(60):
    m = random.choice((6, 7, 10, 25)); L = 40*m + random.randrange(50)
    D = [None]*(2*L+1); Q = [0]*(2*L+1)
    for i in range(1, L+1):
        D[i] = random.choice([d for d in range(-m, m+1) if (d-i) % 2 == 0 and i+d >= 2]); Q[i] = (i+D[i])//2
    good = True
    for n in range(L+1, 2*L+1):
        a, b = n-Q[n-1], n-Q[n-2]
        if min(a, b) < 1: good = False; break
        Q[n] = Q[a]+Q[b]; D[n] = 2*Q[n]-n
        if n <= 2*L-6*m and not (m+2 <= min(a, b) and max(a, b) <= L and -G*m <= D[n] <= G*m+1.5): good = False; break
    if not good: check(False, f"block theorem, m = {m}, L = {L}")
check(True, "block theorem on 60 random starts, all defined up to 2L")

# Lemma 3
out = subprocess.run([sys.executable, str(HERE/"rankcheck.py"), "5"], capture_output=True, text=True).stdout
check("bad: 0" in out and "BAD" not in out, "Lemma 3: label patterns for paths of at most 5 steps, no exception")

# simulation, compared with section 8
with tempfile.TemporaryDirectory() as t:
    exe = os.path.join(t, "ratios")
    subprocess.run(["gcc", "-O2", "-o", exe, str(HERE/"ratios.c")], check=True)
    for m, want in ((100, (2.99320, 3.32515)), (1000, (2.99879, 3.33279)), (10000, (2.99949, 3.33331))):
        rows = [[float(x) for x in subprocess.run([exe, "10000000", "2", str(m), str(seed)], capture_output=True, text=True, check=True).stdout.split()[2:]]
                for seed in (101, 102, 103)]
        got = [sum(c)/3 for c in zip(*rows)]
        check(all(abs(a-b) < 0.006 for a, b in zip(got, want)), f"m = {m}: ratios {got[0]:.4f}, {got[1]:.4f}, table {want[0]:.4f}, {want[1]:.4f} (new seeds)")
print("ALL PASS")

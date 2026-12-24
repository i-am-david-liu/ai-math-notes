"""Checks for the note on what was tried. usage: python3 check_tried.py   (standard library and gcc; up to 1.5 GB; ends with ALL PASS)
Runs the start of Proposition C with the plain rule, checks Lemma D and the seven doublings, and Lemma B3 with the fresh-step shares."""
import os, pathlib, re, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
def check(ok, name):
    print("ok  " if ok else "FAIL", name)
    if not ok: sys.exit(1)

# Lemma D and the chain
L, N = 4096, 4096 << 9
q = [0]+[(i+1)//2 for i in range(1, L+1)]; q[2053] = (2053+39)//2
for n in range(L+1, N+1): q.append(q[n-q[n-1]]+q[n-q[n-2]])
D = lambda i: 2*q[i]-i
z, chain = 2053, [39]
while 2*z-1 <= N and D(2*z-1) == 2*D(z)+1: z = 2*z-1; chain.append(D(z))
check(chain == [39, 79, 159, 319, 639, 1279, 2559, 5119], "seven doublings from one changed value: "+", ".join(map(str, chain)))
locks = 0
for n in range(L+1, N+1):
    same = q[n-1] == q[n-2]
    if same != (D(n-2) == D(n-1)+1): check(False, "Lemma D, first part")
    if same:
        y, d = n-q[n-1], D(n-1); locks += 1
        if n != 2*y-1+d or D(n) != 2*D(y)+1-d: check(False, "Lemma D, second part")
check(locks > 1000, f"Lemma D on all {locks} coinciding lookups up to n = {N}")

with tempfile.TemporaryDirectory() as t:
    def build(name):
        exe = os.path.join(t, name); subprocess.run(["gcc", "-O2", "-o", exe, str(HERE/(name+".c"))], check=True); return exe
    out = subprocess.run([build("verify"), str(HERE/"k5.tsv")], capture_output=True, text=True).stdout
    r = float(re.search(r"block 5.*ratio/2\^k ([\d.]+)", out)[1])
    check("MATCH" in out and "L/m=500.0" in out and r >= 35, f"Proposition C: |D| reaches {r} x 2^5 m in block 5")
    fresh = build("fresh")
    for m in (100, 1000, 10000):
        w = subprocess.run([fresh, "4000000", str(m), "7"], capture_output=True, text=True, check=True).stdout.split()
        share, after, afternot, longest = float(w[2]), float(w[4]), float(w[5]), int(w[-1])
        check(abs(share-.1662) < .002 and abs(after-.093) < .004 and abs(afternot-.181) < .003 and longest <= 10.55*m+6,
              f"m = {m}: fresh {share}, after fresh {after}, after not fresh {afternot}, longest gap {longest}")
print("ALL PASS")

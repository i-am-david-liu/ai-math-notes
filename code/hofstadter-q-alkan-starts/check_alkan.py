"""Checks for the note on Alkan's starts. usage: python3 check_alkan.py   (standard library and gcc; up to 1.4 GB; ends with ALL PASS)
Audits the certificate table, recomputes a sample of it, tests Theorem 3 on longer starts, runs the checks for section 2."""
import csv, math, os, pathlib, re, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
def check(ok, name):
    print("ok  " if ok else "FAIL", name)
    if not ok: sys.exit(1)

rows = {int(r["L"]): r for r in csv.DictReader(open(HERE/"certificates-14.tsv"), delimiter="\t")}
check(sorted(rows) == list(range(2, 10801, 2)), "table has every even length from 2 to 10800")
late = {L: r for L, r in rows.items() if L >= 4898}
check(all(r["status"] == "certified" for r in late.values()), "every length from 4898 on is certified")
check(all(L//2 <= int(r["c0"]) <= L for L, r in late.items()), "cuts lie in [L/2, L]")
Ms = sorted({int(r["M"]) for r in late.values()})
check(Ms == [256, 512, 768, 1152, 1536] and all(4608 % M == 0 for M in Ms), f"values of M {Ms} all divide 4608")
check({L % 4608 for L in range(4898, 9505, 2)} == set(range(0, 4608, 2)), "4898 to 9504 cover every even remainder modulo 4608")
top = max(int(r["max|D|"]) for r in late.values())
check(top == 45410, "largest |D| is 45410")
g = math.log(2)/math.log(2.5)
check((2**14/top)**g * 2**14/13 > 580 and 500*4898**0.756 > 300000 and 1+g > 1.756, "constants 580, 500, 1.756 and 300000")

def alkan(L, N):
    q = [0]*(N+1)
    for i in range(1, L+1): q[i] = (i+1)//2
    for n in range(L+1, N+1):
        if q[n-1] >= n or q[n-2] >= n: return None
        q[n] = q[n-q[n-1]]+q[n-q[n-2]]
    return q
with tempfile.TemporaryDirectory() as t:
    exe = os.path.join(t, "certify")
    subprocess.run(["gcc", "-O2", "-o", exe, str(HERE/"certify.c")], check=True)
    def certify(K, L):
        out = subprocess.run([exe, str(K), str(L), str(L+2)], capture_output=True, text=True).stdout
        m = re.match(r"L=\d+ ok c0=(\d+) M=(\d+) p:((?: \d+)+) max:((?: \d+)+)", out)
        return m and (int(m[1]), int(m[2]), [int(x) for x in m[3].split()], [int(x) for x in m[4].split()])
    for L in (4898, 5052, 5642, 6204, 7110, 7834, 8508, 9504):
        c0, M, p, mx = certify(14, L); r = rows[L]
        check([str(c0), str(M), " ".join(map(str, p[-3:])), str(max(mx))] == [r["c0"], r["M"], r["p12 p13 p14"], r["max|D|"]], f"L = {L}: depth 14 certificate recomputed, same as the table")
    n = 0
    for L in range(600, 700, 10):                                # Theorem 3 against the plain rule, depth 7
        c = certify(7, L)
        if not c: continue
        c0, M, p, _ = c; old = alkan(L, c0 << 8); size = max(abs(2*old[i]-i) for i in range(1, (c0 << 8)+1))
        for j in (1, 2):
            N = (c0 << 8) + (j*M << 7); new = alkan(L+j*M, N)
            if new is None or max(abs(2*new[i]-i) for i in range(1, N+1)) > size: check(False, f"Theorem 3 at L = {L} + {j*M}")
            n += 1
    check(n >= 10, f"Theorem 3 holds on {n} longer starts run directly")
out = subprocess.run([sys.executable, str(HERE/"check_block_growth.py")], capture_output=True, text=True)
check(out.returncode == 0 and "ALL PASS" in out.stdout, "section 2: constants 5 and 60/7, 1/13, and Theorem 4 on many starts")
print("ALL PASS")

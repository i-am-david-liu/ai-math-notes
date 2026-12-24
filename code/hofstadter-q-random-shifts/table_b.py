"""Rule B: 3 jitter exponents x 5 seeds, 12 doublings, one process at a time (0.54 GB). usage: python3 table_b.py > table_b.txt (about 60 s)"""
import subprocess,re,statistics as st
cols=["R","ratio","rho","tmean","talt","t2","sup","supn"]
def run(*a): return subprocess.run(["./sim_b",*map(str,a)],capture_output=True,text=True,timeout=110).stdout
def parse(o): return [{k:float(v) for k,v in re.findall(r"(\w+)=([-\d.]+)",l)} for l in o.splitlines() if l.startswith("g=")]
dead=0
for eps in (.55,.65,.75):
    runs=[]
    for seed in range(1,6):
        o=run(32768,12,2000,eps,seed,0); dead+="dies" in o; runs.append(parse(o))
    print(f"\n## eps={eps} L=32768 m=2000 iid start, 5 seeds: mean (sd of ratio)\n| g | model | "+" | ".join(cols)+" |\n"+"|---"*(len(cols)+2)+"|")
    for g in range(12):
        xs=[r[g] for r in runs if len(r)>g]
        print(f"| {g+1} | {xs[0]['model']:.4f} | "+" | ".join(f"{st.mean(x[c] for x in xs):.4f}"+(f" ({st.stdev(x[c] for x in xs):.4f})" if c=="ratio" else "") for c in cols)+" |")
print("\nruns that died:",dead)
print("\n## Theorem B regime: L=2^20 m=30000 eps=0.55, seed 1\n"+run(1<<20,8,30000,.55,1,0))
for s,n in ((1,"constant D=m"),(2,"runs of +-m"),(3,"Alkan")): print(f"## hugging start: {n}, L=32768 m=2000 eps=0.55\n"+run(32768,12,2000,.55,1,s))

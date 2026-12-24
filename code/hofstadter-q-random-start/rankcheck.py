"""Brute-force check of Lemma 3 (first episode of re-reads): for all short label patterns the system
E0..E3 is inconsistent or has rank >= 3.  usage: python3 rankcheck.py [maxsteps]"""
import sys
from fractions import Fraction as F
from itertools import product
# affine forms: dict var->coef, key 1 = constant. t0=0; steps 0..T-1 are separated. d1=D(-1), d2=D(-2) are unknown
# constants of the state, kept as parameters 'd1','d2': a relation needing d1,d2 special is reported separately.
def add(*ts):
    r={}
    for c,f in ts:
        for k,v in f.items():
            r[k]=r.get(k,0)+F(c)*v
            if r[k]==0: del r[k]
    return r
K=lambda c:{1:F(c)} if c else {}
PAR=(1,'d1','d2')
def reduce_(rows):
    piv=[];left=[]
    for f in rows:
        for p,g in piv:
            if p in f: f=add((1,f),(-f[p]/g[p],g))
        vs=[k for k in f if k not in PAR]
        if vs: piv.append((vs[0],f))
        elif f: left.append(f)
    return len(piv),left
mx=int(sys.argv[1]) if len(sys.argv)>1 else 6
cnt={};bad=0;deg=set()
for T in range(1,mx+1):
    D={-1:{'d1':F(1)},-2:{'d2':F(1)}};a={-1:add((F(1,2),K(0)),(F(-1,2),D[-2]))}
    a[-1]=add((1,K(F(0+0,2))),(F(-1,2),D[-2]))   # a_{-1}=(0-D(-2))/2
    def S(s,dl): return {('g',s,dl) if dl not in(0,1) or (s==-1 and dl==0) else ('b' if dl else 'a',s):F(1)}
    for n in range(T):
        a[n]=add((1,K(F(n+1,2))),(F(-1,2),D[n-1]))
        D[n]=add((F(-1,2),D[n-1]),(F(-1,2),D[n-2]),(1,S(n,0)),(1,S(n-1,1)),(1,K(F(3,2))))
    lab=lambda r:[(s,d) for s in range(-1,T) for d in range(-r,r+1)]
    pos=lambda l:add((1,a[l[0]]),(1,K(l[1])))
    nxt=lambda l:S(l[0],l[1]+1)
    for l0,l1 in product(lab(1),lab(2)):
        E0=add((1,D[T-1]),(2,pos(l0)),(1,K(-T-1)))
        DT=add((F(-1,2),D[T-1]),(F(-1,2),D[T-2]),(1,S(T-1,1)),(1,S(*l0)),(1,K(F(3,2))))
        E1=add((1,DT),(2,pos(l1)),(1,K(-T-2)))
        for l2 in lab(3):
            E2=add((1,nxt(l0)),(1,S(*l1)),(2,pos(l2)),(1,pos(l0)),(1,pos(l1)),(1,K(-2*T-3)))
            r,lf=reduce_([E0,E1,E2])
            if r>=3: cnt['rank3 at E2']=cnt.get('rank3 at E2',0)+1; continue
            if lf and all(set(f)=={1} for f in lf): cnt['inconsistent']=cnt.get('inconsistent',0)+1; continue
            if lf: cnt['needs special d1,d2']=cnt.get('needs special d1,d2',0)+1
            else: deg.add((tuple((s-T,d) for s,d in(l0,l1,l2))))
            for l3 in lab(4):
                E3=add((1,nxt(l1)),(1,S(*l2)),(2,pos(l3)),(1,pos(l1)),(1,pos(l2)),(1,K(-2*T-5)))
                r,lf3=reduce_([E0,E1,E2,E3])
                if r<3 and not any(set(f)=={1} for f in lf3): bad+=1; print('BAD',T,l0,l1,l2,l3,lf3)
print(cnt,'rank-2 consistent (s-T,delta):',sorted(deg),'bad:',bad)

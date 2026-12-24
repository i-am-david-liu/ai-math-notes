# usage: fit.py outdir   : ratios, autocorrelations, preregistered fits (jackknife over 64 chunks per chain)
import sys,glob,numpy as np
import math
def sf(q,d): # chi-square upper tail by the lower-gamma series
    a,x=d/2,q/2; term=tot=1/a; n=a
    while term>1e-17*tot: n+=1; term*=x/n; tot+=term
    return 1-tot*math.exp(-x+a*math.log(x)-math.lgamma(a))
KS=range(15,26)
def load(c):
    a=np.vstack([np.loadtxt(f) for f in sorted(glob.glob(f'{sys.argv[1]}/{c}_*.txt'))]); d={}
    for k in KS:
        s=a[a[:,0]==k]; s=s[np.argsort(s[:,1])]; assert len(s)==64 and len(set(s[:,1]))==64; d[k]=s[:,2:]
    return d
def st(s):
    m=s[...,1]/s[...,0]; V=s[...,2]/s[...,0]-m*m; return V,(s[...,3:]/s[...,0,None]-(m*m)[...,None])/V[...,None]
def quant(s): # sums over chunks (…,k,7) -> per k: R, rho1..4, c
    V,r=st(s); R=V[...,1:]/V[...,:-1]; r=r[...,1:,:]; c=R*(1.5+1.5*r[...,0]+r[...,1])/2-1
    return np.concatenate([R[...,None],r,c[...,None]],-1)
full={};jk={};Vs={}
for c in 'ab':
    d=load(c); x=np.stack([d[k] for k in KS],1); t=x.sum(0); full[c]=quant(t); jk[c]=quant(t-x); Vs[c]=st(t)[0]
se={c:np.sqrt(63/64*((jk[c]-jk[c].mean(0))**2).sum(0)) for c in 'ab'}
w={c:1/se[c]**2 for c in 'ab'}; W=w['a']+w['b']
comb=lambda x,y:(x*w['a']+y*w['b'])/W
F=comb(full['a'],full['b']); SE=W**-.5
k=np.arange(16,26)
z=(full['a']-full['b'])[:,0]/np.hypot(se['a'],se['b'])[:,0]
print('chain differences in combined SE (R):',np.round(z,1)); bad=(abs(z)>3).sum()
print('V a',Vs['a']);print('V b',Vs['b'])
sR=SE[:,0].copy()
if bad>1: sR=np.maximum(sR,abs(full['a']-full['b'])[:,0]/2); print('SE replaced per prereg')
print(' k   R_a       R_b       R (SE)            rho1      rho2      rho3      rho4     c (SE)')
for i,q in enumerate(k): print(q,'%.5f %.5f  %.5f (%.5f)  '%(full['a'][i,0],full['b'][i,0],F[i,0],sR[i]),' '.join('%.5f'%v for v in F[i,1:5]),' %.5f (%.5f)'%(F[i,5],SE[i,5]))
print('SE rho:',SE[-1,1:5],SE[0,1:5])
jack=[comb(jk['a'][i],full['b'])[:,0] for i in range(64)]+[comb(full['a'],jk['b'][i])[:,0] for i in range(64)]
def fitA(k,R,s):
    def g(l):
        X=np.c_[np.ones(len(k)),-l**(k-k[0]+0.)]/s[:,None]; b=np.linalg.lstsq(X,R/s,rcond=None)[0]; return ((X@b-R/s)**2).sum(),b
    ls=np.concatenate([np.linspace(.01,.98,98),1-np.geomspace(.019,1e-4,40)]); i=int(np.argmin([g(l)[0] for l in ls]))
    lo,hi=ls[max(i-1,0)],ls[min(i+1,len(ls)-1)]
    for _ in range(40): # golden section on the profiled chi2
        a,b=hi-(hi-lo)*.618034,lo+(hi-lo)*.618034
        if g(a)[0]<g(b)[0]: hi=b
        else: lo=a
    l=(lo+hi)/2; q,b=g(l); return np.array([b[0],b[1],l]),q
def fitB(k,R,s):
    X=np.c_[np.ones(len(k)),-1/k]/s[:,None]; b=np.linalg.lstsq(X,R/s,rcond=None)[0]; return b,((X@b-R/s)**2).sum()
ex={14:(9427713.095/2792007.495,9428436.5/2794231.5),15:(None,31917198/9428436.5)}
for start in (16,14,18):
    if start==14: # exact words 14,15 with the attractor-to-attractor spread as SE
        kk=np.r_[14,15,k]; pre=np.array([np.mean(ex[14]),ex[15][1]]); ps=np.array([.0025,.0025]); f=lambda R:np.r_[pre,R]; s=np.r_[ps,sR]
    else: m=k>=start; kk=k[m]; f=lambda R,m=m:R[m]; s=sR[m]
    for nm,fit in (('A',fitA),('B',fitB)):
        p,q=fit(kk,f(F[:,0]),s); dof=len(kk)-len(p); js=np.array([fit(kk,f(R),s)[0] for R in jack]); 
        e=np.sqrt(sum(63/64*((h-h.mean(0))**2).sum(0) for h in (js[:64],js[64:])))*max(1,np.sqrt(q/dof))
        print(f'from {start} model {nm}: R={p[0]:.5f} SE {e[0]:.5f}  params {np.round(p[1:],4)} SE {np.round(e[1:],4)} chi2 {q:.1f}/{dof} p={sf(q,dof):.3f}  z(3.41421)={(p[0]-2-2**.5)/e[0]:.1f} z(3.39)={(p[0]-3.39)/e[0]:.1f}')

# c_k formula test (PREREG2.md). usage: ck.py tails_dir variance_dir
import sys,io,contextlib,numpy as np
T,D=sys.argv[1:3]; sys.argv=['fit.py',D+'/out']
with contextlib.redirect_stdout(io.StringIO()): exec(open(D+'/fit.py').read())
def vr(nm):
    w=np.fromfile(f'{D}/{nm}.bin',np.int32).astype(float); w-=w.mean(); V=(w*w).mean(); return V,[(w*np.roll(w,l)).mean()/V for l in (1,2)]
par={'w12.0':'w11.0','w12.1':'w11.0','w13.0':'w12.0','w13.1':'w12.0','w13b.0':'w12.1','w13b.1':'w12.1','w14.0':'w13.0','w14b.0':'w13.1','w14b.1':'w13.1','w14c.0':'w13b.0','w14d.0':'w13b.1','w14d.1':'w13b.1','w15b.0':'w14b.0'}
val={n:vr(n) for n in set(par)|{'w11.0'}}; cs={}
for n,p in par.items():
    V,r=val[n]; cs.setdefault(int(n[1:3]),[]).append((V/val[p][0]*(1.5+1.5*r[0]+r[1])/2-1,V))
sd=np.sqrt(sum(((np.array(v)[:,0]-np.mean(v,0)[0])**2).sum() for v in cs.values())/sum(len(v)-1 for v in cs.values()))
K=[];cc=[];e=[];s=[]
for q in (12,13,14,15): a=np.array(cs[q]); K.append(q);cc.append(a[:,0].mean());e.append(sd/len(a)**.5);s.append(a[:,1].mean()**.5)
E5=np.maximum(SE[:,5],abs(full['a']-full['b'])[:,5]/2); Vm=(np.array(Vs['a'])+np.array(Vs['b']))/2
for i,q in enumerate(k): K.append(q);cc.append(F[i,5]);e.append(E5[i]);s.append(Vm[i+1]**.5)
K,cc,e,s=map(np.array,(K,cc,e,s)); print('scatter of c between words',sd)
for i in range(len(K)): print(K[i],'c=%.6f SE %.6f sigma=%.6g'%(cc[i],e[i],s[i]))
for nm,x in (('I (sigma/2^k)^2',(s/2.**K)**2),('II 1/sigma',1/s)):
    f=K<=16; w=1/e[f]**2; den=(w*x[f]**2).sum(); A=(w*x[f]*cc[f]).sum()/den; q=(w*(cc[f]-A*x[f])**2).sum(); g=K>=20; d=cc[g]-A*x[g]; Cov=np.diag(e[g]**2)+np.outer(x[g],x[g])/den
    c2=d @ np.linalg.solve(Cov,d); print(nm,'A=%.4g SE %.2g, fit chi2 %.2f/4 p=%.3f; predicted'%(A,den**-.5,q,sf(q,4)),np.round(A*x[g],6),'measured',np.round(cc[g],6),'rel.err',np.round(A*x[g]/cc[g]-1,3),'chi2 %.1f/6 p=%.2g'%(c2,sf(c2,6)),'HIT' if sf(c2,6)>.01 else 'MISS')

# usage: tails.py dir   : all preregistered tail statistics (PREREG2.md)
import sys,glob,math,re,numpy as np
from math import comb as C
D=sys.argv[1]; np.set_printoptions(linewidth=200,suppress=True)
src=open(D+'/../variance/fit.py').read(); ns={}; # reuse sf, fitA, fitB unchanged from the first study
for nm in ('sf','fitA','fitB'):
    m=re.search(r'^def '+nm+r'\(.*?(?=^\S)',src,re.S|re.M); exec('import math,numpy as np\n'+m.group(0),ns)
sf,fitA,fitB=ns['sf'],ns['fitA'],ns['fitB']
def load(c):
    rec=3+9*17+2048; r=np.concatenate([np.fromfile(f).reshape(-1,rec) for f in sorted(glob.glob(f'{D}/out/{c}_*.bin'))]); S={};H={};g={}
    for k in sorted(set(r[:,0])):
        a=r[r[:,0]==k]; a=a[np.argsort(a[:,1])]; assert len(a)==64; S[int(k)]=a[:,3:3+153].reshape(64,9,17); H[int(k)]=a[:,156:].sum(0); g[int(k)]=a[0,2]
    return S,H,g
def cen(s): # power sums (...,17) -> central moments (...,13), scaled units
    raw=np.concatenate([np.ones(s.shape[:-1]+(1,)),s[...,1:13]/s[...,:1]],-1); m=raw[...,1]
    return np.stack([sum(C(p,i)*(-m)**(p-i)*raw[...,i] for i in range(p+1)) for p in range(13)],-1)
def std(mu): return mu/mu[...,2:3]**(np.arange(13)/2)
def ess(s): return {p:s[p]**2/s[{4:8,6:12,8:13,10:14,12:15}[p]] for p in (4,6,8,10,12)}
jse=lambda j:np.sqrt((len(j)-1)/len(j)*((j-j.mean(0))**2).sum(0))
E_=[4,6,8,10,12]; G={4:3,6:15,8:105,10:945,12:10395}
def series(S,g,ks): # full and jackknife central moments in true units ratio form
    x=np.stack([S[k].reshape(-1,S[k].shape[-2] if S[k].ndim==3 else 1,17).sum(1) for k in ks],1); t=x.sum(0); sg=np.array([g[k] for k in ks])[:,None]**np.arange(13)
    return cen(t)*1.,cen(t-x)*1.,t,sg
def lam(mu,sg,p): lr=np.log(mu[...,:,p]); return np.exp(lr[...,1:]-lr[...,:-1])*(sg[1:,p]/sg[:-1,p])
def F(sub): # sub: groups x subs of mean D^2
    n=sub.shape[1]; return n*sub.mean(1).var(ddof=1)/sub.var(1,ddof=1).mean()
W=np.load(D+'/words.npz'); print('== exact words: name, sup/sigma, m4 m6 m8 m10 m12')
for nm,s in zip(W['names'],W['S']): mu=cen(s); m=std(mu); print(nm,'%.2f'%(s[16]/mu[2]**.5),np.round(m[E_],3),'skew %.4f'%m[3])
ks=list(range(15,26)); ch={}
for c in 'ab':
    S,H,g=load(c); mu,mj,t,sg=series(S,g,ks); ch[c]=dict(S=S,H=H,g=g,t=t,sg=sg,m=std(mu),mj=std(mj),l={p:lam(mu,sg,p) for p in E_+[2]},lj={p:lam(mj,sg,p) for p in E_+[2]},mu=mu)
    print('== chain',c,' k, sup/sigma, skew, m4 m6 m8 m10 m12 (relative to Gaussian), ESS of p=4,8,10,12')
    for i,k in enumerate(ks): e=ess(t[i]); sup=S[k][...,16].max()/mu[i,2]**.5; print(k,'%.2f %.5f'%(sup,ch[c]['m'][i,3]),' '.join('%.5f'%(ch[c]['m'][i,p]/G[p]) for p in E_),' ',' '.join('%.2g'%e[p] for p in (4,8,10,12)))
def combine(fa,ja,fb,jb):
    sa,sb=jse(ja),jse(jb); w=1/sa**2,1/sb**2; W_=w[0]+w[1]; cb=lambda x,y:(x*w[0]+y*w[1])/W_
    s=np.maximum(W_**-.5,abs(fa-fb)/2); return cb(fa,fb),s,[cb(j,fb) for j in ja]+[cb(fa,j) for j in jb]
def lim(k,y,s,jack,fit):
    p,q=fit(k,y,s); js=np.array([fit(k,j,s)[0] for j in jack]); h=js[:64],js[64:]; e=np.sqrt(sum(63/64*((x-x.mean(0))**2).sum(0) for x in h)); d=len(k)-len(p); return p,e*max(1,(q/d)**.5),q,d
k=np.arange(16,26)
print('== lambda_p combined (SE), k=16..25'); 
for p in [4,6,8,10,12]:
    y,s,J=combine(ch['a']['l'][p],ch['a']['lj'][p],ch['b']['l'][p],ch['b']['lj'][p])
    print(f'p={p} bound {2**(p-1)} gauss {(2+2**.5)**(p/2):.1f}:',' '.join('%.4g(%.2g)'%z for z in zip(y,s)))
    for nm,f in (('A',fitA),('B',fitB)): r=lim(k,y,s,J,f); print('   limit',nm,'%.5g SE %.2g'%(r[0][0],r[1][0]),'par',np.round(r[0][1:],4),'chi2 %.1f/%d p=%.3f'%(r[2],r[3],sf(r[2],r[3])))
print('== standardised moments combined, relative to Gaussian')
for p in E_:
    y,s,J=combine(*[z/G[p] for z in (ch['a']['m'][1:,p],ch['a']['mj'][:,1:,p],ch['b']['m'][1:,p],ch['b']['mj'][:,1:,p])])
    print(f'p={p}',' '.join('%.4f(%.2g)'%z for z in zip(y,s)))
    r=lim(k,y,s,J,fitA); sl=lambda y:np.polyfit(k[4:],y[4:],1,w=1/s[4:])[0]; js=np.array([sl(j) for j in J]); se=np.sqrt(sum(63/64*((x-x.mean())**2).sum() for x in (js[:64],js[64:])))
    print('   A: limit %.5f SE %.2g lam %.4f chi2 %.1f/%d ; slope 20..25 %.2g SE %.2g'%(r[0][0],r[1][0],r[0][2],r[2],r[3],sl(y),se))
    for c in 'ab': 
        jj=ch[c]['mj'][:,1:,p]/G[p]; yy=ch[c]['m'][1:,p]/G[p]; q,_=fitA(k,yy,jse(jj)); e=jse(np.array([fitA(k,j,jse(jj))[0] for j in jj])); print('     chain',c,'limit %.5f SE %.2g lam %.3f'%(q[0],e[0],q[2]))
t_=np.arange(1,9); tail=lambda H,sg,sd,t:(H[1024+np.ceil(t*sd/sg*64).astype(int):].sum()+H[:1024-np.ceil(t*sd/sg*64).astype(int)].sum())
gau=np.array([math.erfc(t/2**.5) for t in t_])
def tl(H,sg,sd): n=np.array([tail(H,sg,sd,t) for t in t_]); return n,n/H.sum()/gau
print('== tail P(|D|>t sigma)/Gaussian, t=1..8 (threshold rounded up to sigma/64), counts at t=6,7,8')
for c in 'ab':
    for q in (16,20,25): n,r=tl(ch[c]['H'][q],1,ch[c]['mu'][ks.index(q),2]**.5); print(c,q,np.round(r,3),n[5:].astype(int))
print('== F for position dependence, bulk; and variance-profile CV over 576 stretches, 3<v2>/<v>2, mean kurtosis inside stretches')
for c in 'ab':
    for q in (16,20,23,24,25):
        S=ch[c]['S'][q]; v=S[...,2]/S[...,0]; mk=std(cen(S))[...,4]; print(c,q,'F=%.1f CV=%.4f mix=%.4f inside=%.4f total=%.4f'%(F(v),v.std()/v.mean(),3*(v**2).mean()/v.mean()**2,mk.mean(),ch[c]['m'][ks.index(q),4]))
    lv=[np.log(ch[c]['S'][q][...,2]).ravel() for q in (20,24,25)]; print('  profile corr 24-25 %.4f, 20-25 %.4f'%(np.corrcoef(lv[1],lv[2])[0,1],np.corrcoef(lv[0],lv[2])[0,1]))
R=np.fromfile(D+'/q.bin').reshape(-1,2+512*17+2048); js_=R[:,0].astype(int); QS={j:r[2:2+8704].reshape(512,17) for j,r in zip(js_,R)}; QG={j:r[1] for j,r in zip(js_,R)}; QH={j:r[8706:] for j,r in zip(js_,R)}
x=np.stack([QS[j].reshape(32,16,17).sum(1) for j in js_],1); t=x.sum(0); sg=np.array([QG[j] for j in js_])[:,None]**np.arange(13); mu=cen(t);mj=cen(t-x); m=std(mu); se=jse(std(mj))
print('== Q octaves (2^j,2^(j+1)]: sup/sigma, m4..m12 rel. Gaussian (SE), ESS10, F, CV, mix, inside')
for i,j in enumerate(js_):
    if j<16: continue
    s=QS[j]; v=s[:,2]/s[:,0]; print(j,'%.2f'%(s[:,16].max()/mu[i,2]**.5),' '.join('%.3f(%.2g)'%(m[i,p]/G[p],se[i,p]/G[p]) for p in E_),'%.2g'%ess(t[i])[10],'F=%.0f CV=%.3f mix=%.3f inside=%.3f'%(F(v.reshape(32,16)),v.std()/v.mean(),3*(v**2).mean()/v.mean()**2,std(cen(s))[:,4].mean()))
print('Q lambda_p'); 
for p in E_: l=lam(mu,sg,p); e=jse(lam(mj,sg,p)); print(p,' '.join('%.4g(%.2g)'%z for z in zip(l[-6:],e[-6:])))
for j in (20,24,28): n,r=tl(QH[j],1,mu[list(js_).index(j),2]**.5); print('Q tail/Gauss',j,np.round(r,3),n[5:].astype(int))
j=28; v=QS[j][:,2]/QS[j][:,0]; print('Q octave 28 variance/mean in 16 parts:',np.round(v.reshape(16,32).mean(1)/v.mean(),3)); print('first slices',np.round(v[:6]/v.mean(),3),'last',np.round(v[-6:]/v.mean(),3),'max/min',v.max()/v.mean(),v.min()/v.mean(), 'corr with 27: %.4f'%np.corrcoef(np.log(v),np.log(QS[27][:,2]))[0,1])

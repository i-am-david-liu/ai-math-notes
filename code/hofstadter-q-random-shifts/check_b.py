"""Checks the computed claims of notes/hofstadter-q-sequence-random-shifts-defined-for-all-n.md. usage: python3 code/hofstadter-q-random-shifts/check_b.py (seconds; needs numpy, gcc)"""
import numpy as np,random,subprocess,re,os,tempfile
TMP=tempfile.TemporaryDirectory(); SIM=TMP.name+"/sim_b"
subprocess.run(["gcc","-O2","-o",SIM,os.path.dirname(os.path.abspath(__file__))+"/sim_b.c","-lm"],check=True)
ok=True
def chk(n,c,i=""):
    global ok; ok&=bool(c); print("PASS" if c else "FAIL",n,i)
h={-2:0.,-1:0.,0:1.}
for j in range(1,300):h[j]=-.5*(h[j-1]+h[j-2])
T={j:np.array([[h[j],h[j-1]],[h[j+1],h[j]]]) for j in range(-1,298)}
r=2**.5; S=np.array([[1,1-r],[1-r,1]])/2; C=np.linalg.cholesky(S); Ci=np.linalg.inv(C); lam=2+r
chk("L(S*)=(2+sqrt2)S*",np.allclose(sum(t@S@t.T for t in T.values()),lam*S))
chk("S*^-1=[[1+sqrt2,1],[1,1+sqrt2]]",np.allclose(np.linalg.inv(S),[[1+r,1],[1,1+r]]))
t=np.array([np.linalg.norm(Ci@x@C,2) for x in T.values()])
chk("max ||T_j|| < 1.3202 < sqrt(lam)=1.8478",t.max()<1.3202,f"{t.max():.5f}, sum {t.sum():.4f}")
g=[(t**p).sum()/lam**(p/2) for p in range(4,60)]
chk("g_p/lam^(p/2) < 0.68 for p>=4, decreasing",g[0]<.68 and all(np.diff(g)<0))
# growth with J big draws per memory (support-function iteration, any norm)
N=1800; v=np.stack([np.cos(np.pi*np.arange(N)/N),np.sin(np.pi*np.arange(N)/N)]); mp=[]
for j in range(-1,40):
    w=T[j].T@v; a=np.mod(np.arctan2(w[1],w[0]),np.pi)/np.pi*N; i=np.floor(a).astype(int); mp.append((np.hypot(*w),i%N,(i+1)%N,a-i))
rate={}
for J in (1,2):
    p=np.ones(N); gs=[]
    for k in range(60):
        M=np.sort(np.array([q*((1-f)*p[i]+f*p[l]) for q,i,l,f in mp]),axis=0)[::-1][:J].sum(0); gs.append(np.log(M.max())); p=M/M.max()
    rate[J]=np.exp(np.mean(gs[30:]))
chk("one big draw 1.23 < 1.848 < two big draws 2.22",rate[1]<1.24 and 2.2<rate[2]<2.25,str(rate))
# exact identities on a path of rule B
random.seed(3); L,R,m,E=3000,60,50,20000; Q=[0]*(E+2); xi={L:7}; X={};Y={}
for i in range(1,L+1):
    d=random.randint(-m,m); d+=(i+d)%2; Q[i]=(i+d)//2 if 2<=i+d and d<i else (i+1)//2
D=lambda i:2*Q[i]-i
for n in range(L+1,E+1):
    xi[n]=random.randint(-R,R); a=n-Q[n-1]+xi[n]; b=n-Q[n-2]+xi[n-1]; Q[n]=Q[a]+Q[b]; X[n]=D(a)+xi[n]; Y[n]=D(b)+xi[n-1]
    assert b==(n-1-Q[n-2])+xi[n-1]+1
chk("rule in D form",all(2*D(n)+D(n-1)+D(n-2)==2*X[n]+2*Y[n]+3 for n in range(L+3,E+1)))
def sol(n):
    z=1.5*sum(h[i] for i in range(min(n-L,290)))
    return z+sum(h[n-i]*X[i]+h[n-i-1]*Y[i+1] for i in range(max(L+1,n-200),n+1) if i<E)
chk("solution formula",max(abs(sol(n)-D(n)) for n in range(L+300,E-1,41))<1e-6)
n0,n1=9000,9499; I=range(n0,n1+1)
chk("mean identity with end terms",abs(2*sum(map(D,I))-sum(X[n]+Y[n+1] for n in I)-1.5*len(I))<=6*max(abs(D(n)) for n in range(1,E))+4*R)
# first ratio = 3 + 2 mean(R^2)/m^2 (the xi term, computed) + a m/L (block edges): a must be the same constant in all cases
cs=[]; alive=True
for L,m in ((1<<20,60000),(1<<20,30000),(1<<22,60000),(1<<22,30000)):
    o=subprocess.run([SIM,str(L),"3",str(m),"0.51","1","0"],capture_output=True,text=True,timeout=50).stdout
    alive&="dies" not in o; x=float(re.search(r"ratio=([\d.]+)",o)[1])-3
    cs.append((x-2*L**1.02*(2**2.02-1)/2.02/m**2)/(m/L))
chk("sim: alive; first-ratio excess = 2R^2/m^2 + a m/L with one a",alive and max(cs)/min(cs)<1.2,"a="+str(np.round(cs,2)))
print("ALL PASS" if ok else "SOME FAIL")

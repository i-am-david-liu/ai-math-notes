# exact words k=12..15 -> words.npz : name, k, N, power sums (scaled), hist.  usage: words.py variance_dir out.npz
import sys,numpy as np
names=['w12.0','w12.1','w13.0','w13.1','w13b.0','w13b.1','w14.0','w14b.0','w14b.1','w14c.0','w14d.0','w14d.1','w15b.0']
P=list(range(1,13))+[16,20,24]; S=[];H=[];G=[]
for nm in names:
    w=np.memmap(f'{sys.argv[1]}/{nm}.bin',np.int32,'r'); k=int(nm[1:3]); sg=910*1.85**(k-12); s=np.zeros(17); h=np.zeros(2048)
    for i in range(0,len(w),1<<21):
        x=w[i:i+(1<<21)]/sg; s[0]+=len(x); y=np.ones_like(x); p0=0
        for j,p in enumerate(P): y=y*x**(p-p0); p0=p; s[j+1]+=y.sum()
        s[16]=max(s[16],abs(x).max()); h+=np.bincount((x*64+1024).astype(int).clip(0,2047),minlength=2048)
    S.append(s);H.append(h);G.append(sg)
np.savez(sys.argv[2],names=names,S=S,H=H,sg=G)

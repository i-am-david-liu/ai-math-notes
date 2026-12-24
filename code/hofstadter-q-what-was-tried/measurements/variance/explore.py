# EXPLORATORY (after the result): c_k limit, chain a alone, regression-to-mean check on chain b, word overlap
import sys,io,contextlib,numpy as np
D=sys.argv[1]; sys.argv=['fit.py',D+'/out']
with contextlib.redirect_stdout(io.StringIO()): exec(open(D+'/fit.py').read())
for c in 'ab':
    R=full[c][:,0]; s=se[c][:,0]; p,q=fitA(k,R,s); js=np.array([fitA(k,jk[c][i][:,0],s)[0] for i in range(64)]); e=np.sqrt(63/64*((js-js.mean(0))**2).sum(0))
    print('chain',c,'only, model A: R=%.5f SE %.5f lam=%.4f chi2 %.1f/7'%(p[0],e[0],p[2],q))
    cc=full[c][:,5]; print('  c_k ratios',np.round(cc[1:]/cc[:-1],3)); print('  SE R',np.round(se[c][:,0],5))
    for st0 in (16,18,20,21):
        m=k>=st0; f=lambda y:fitA(k[m],y[m],se[c][m,5]); p,q=f(cc); js=np.array([f(jk[c][i][:,5])[0] for i in range(64)]); e=np.sqrt(63/64*((js-js.mean(0))**2).sum(0))
        print('  c from %d: limit %.6f SE %.6f lam %.4f chi2 %.1f/%d -> R=%.5f'%(st0,p[0],e[0],p[2],q,m.sum()-3,(2+2**.5)*(1+p[0])))
w=[np.fromfile(D+f'/w12.{i}.bin',np.int32) for i in (0,1)]; n=np.lcm(*[len(x) for x in w]); a,b=(np.resize(x,n) for x in w)
print('W_12 words: equal at %.3f of positions, correlation %.3f'%((a==b).mean(),np.corrcoef(a,b)[0,1]))
w=[np.fromfile(D+f'/w13.{i}.bin',np.int32) for i in (0,1)]; n=np.lcm(*[len(x) for x in w]); a,b=(np.resize(x,n) for x in w)
print('W_13 words: equal at %.3f, correlation %.3f'%((a==b).mean(),np.corrcoef(a,b)[0,1]))

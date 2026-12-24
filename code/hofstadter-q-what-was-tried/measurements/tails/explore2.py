# EXPLORATORY: Pinn's fit, and the locally-Gaussian mixture prediction. usage: explore2.py dir
import sys,math,numpy as np
D=sys.argv[1]; h=np.loadtxt(D+'/pinn.txt'); print(open(D+'/pinn.txt').readline().strip())
f=lambda x:np.interp(x,h[:,0],np.convolve(h[:,1],np.ones(9)/9,'same'))
for x in (.02,.05,.075,.1,.125,.15,.175,.2,.225,.25): print('x=%.3f density right %.4g left %.4g  erfc fit right %.4g left %.4g'%(x,f(x),f(-x),8.1*math.erfc(10.2*x),8.1*math.erfc(10.5*x)))
R=np.fromfile(D+'/q.bin').reshape(-1,2+512*17+2048); S={int(r[0]):r[2:8706].reshape(512,17) for r in R}; H={int(r[0]):r[8706:] for r in R}
for pj,j in ((22,28),(27,28)):
    v=S[pj][:,2]/S[pj][:,0]; v=v/v.mean(); print('octave',j,'from variance profile of',pj)
    print('  moments/Gauss predicted',[round((v**(p/2)).mean(),3) for p in (4,6,8,10,12)],'measured',[round(S[j][:,p].sum()/S[j][:,0].sum()/(S[j][:,2].sum()/S[j][:,0].sum())**(p/2)/g,3) for p,g in ((4,3),(6,15),(8,105),(10,945),(12,10395))])
    for t in range(1,8): print('  P(|D|>%d s) predicted %.3e measured %.3e'%(t,np.mean([math.erfc(t/math.sqrt(2*x)) for x in v]),(H[j][1024+64*t:].sum()+H[j][:1024-64*t].sum())/H[j].sum()))

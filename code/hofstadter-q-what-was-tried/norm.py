"""Free-tree norms N_k, the limit rate, and the checks used in the upper bound.  usage: python3 norm.py [grid=2000]
N_0(a,b)=|a|+|b|;  N_k(a,b) = N_{k-1}(b,0) + sum_{i>=0} N_{k-1}(T^i(a-b/2,b)),  T(x,y)=(-(x+y)/2,x);  U_k = N_k(1,0).
Tables use linear interpolation between directions on the l1 sphere; N_k is convex, so the tables are upper bounds."""
import sys, math
K=70
def orb(x,y):
    o=[]
    for _ in range(K): o.append((x,y)); x,y=-(x+y)/2,x
    return o
def pt(s): return (1-s,s) if s<=1 else (1-s,2-s)
def ev(N,x,y):
    M=len(N)-1; r=abs(x)+abs(y)
    if r<1e-300: return 0.
    if y<0 or (y==0 and x<0): x,y=-x,-y
    t=(y/r if x>=0 else 1-x/r)*M/2; i=int(t)
    return r*N[M] if i>=M else r*(N[i]*(i+1-t)+N[i+1]*(t-i))
def tables(M,kmax):
    P=[pt(2*i/M) for i in range(M+1)]; O=[orb(a-b/2,b) for a,b in P]; N=[1.0]*(M+1); T=[N]
    for k in range(kmax):
        N=[ev(N,b,0)+sum(ev(N,x,y) for x,y in o) for (a,b),o in zip(P,O)]; T.append(N)
    return P,T
def boundary(P,N):   # min over directions of  sum_i N(T^i(x,y)) / ( N(-y/2,x)+N(0,y) )   (stopping the expansion at a block edge costs nothing if >= 1)
    return min(sum(ev(N,*v) for v in orb(x,y))/(ev(N,-y/2,x)+ev(N,0,y)) for x,y in P)
if __name__=="__main__":
    M=int(sys.argv[1]) if len(sys.argv)>1 else 2000
    P,T=tables(M,12)
    print(" k        U_k     U_k/2^k  U_k^(1/k)  | N_k/N_{k-1}: min, max | block-edge ratio for N_{k-1}")
    for k in range(1,13):
        r=[b/a for a,b in zip(T[k-1],T[k])]
        print("%2d %14.4f %10.4f %8.4f   | %.5f %.5f | %.4f"%(k,T[k][0],T[k][0]/2**k,T[k][0]**(1/k),min(r),max(r),boundary(P,T[k-1])))

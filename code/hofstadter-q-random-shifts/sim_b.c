// Rule B: Q(n)=Q(n-Q(n-1)+xi_n)+Q(n-Q(n-2)+xi_{n-1}), xi_n uniform on ALL integers in [-R(n),R(n)], R(n)=floor(n^eps).
// usage: sim_b L G m eps seed start   start: 0 iid uniform |D|<=m, 1 D=m or m-1 (constant), 2 D=+-m in runs of 97, 3 Alkan D=i mod 2
// Tiles = disjoint intervals of 2R+1 consecutive n. N(z)^2 = (1+sqrt2)(x^2+y^2)+2xy for z=(D(n),D(n+1)); model mean of N^2 is 4V, so t2=1 in the model.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t s; static inline uint64_t rnd(){ s^=s<<13; s^=s>>7; s^=s<<17; return s; }
int main(int c,char**v){ if(c<7)return 2; int64_t L=atoll(v[1]);int G=atoi(v[2]),m=atoi(v[3]);double eps=atof(v[4]);s=atoll(v[5])*0x9E3779B97F4A7C15ull+12345;int st=atoi(v[6]);for(int i=0;i<10;i++)rnd();
  int64_t N=L<<G; int32_t*q=malloc((N+3)*4); if(!q)return 1;
  for(int64_t i=1;i<=L;i++){ int d= st==0?(int)((rnd()>>16)%(2*m+1))-m: st==1?m: st==2?((i/97)%2?m:-m): (int)(i%2);
    if((i+d)&1) d+=(d>0?-1:1); if(i+d<2||d>=i) d=i%2; q[i]=(i+d)/2; }
  int64_t n=L+1,xp=0; double Vp=0,S0=0; for(int64_t i=1;i<=L;i++){double D=2.0*q[i]-i;S0+=D*D;Vp+=D;} Vp=S0/L-(Vp/L)*(Vp/L);
  double rk=0; // model rho
  for(int g=1;g<=G;g++){ int64_t lo=n,hi=L<<g; 
    int64_t R=0,next=0;
    for(;n<=hi;n++){ if(n>=next){R=(int64_t)pow((double)n,eps); next=n+64;}   // R(n) refreshed every 64 steps
      int64_t x=(int64_t)((rnd()>>16)%(2*R+1))-R, a=n-q[n-1]+x,b=n-q[n-2]+xp; if(a<1||b<1||a>=n||b>=n){printf("dies at %ld\n",n);return 0;} q[n]=q[a]+q[b]; xp=x; }
    double s1=0,s2=0,p1=0,sup=0; int64_t cnt=hi-lo;
    for(int64_t t=lo;t<hi;t++){ double D=2.0*q[t]-t,E=2.0*q[t+1]-t-1; s1+=D;s2+=D*D;p1+=D*E; double z=(1+M_SQRT2)*(D*D+E*E)+2*D*E; if(z>sup)sup=z; }
    double mu=s1/cnt,V=s2/cnt-mu*mu,sg=sqrt(V); int64_t w=2*R+1; double mm=0,m2=0,m6=0,ma=0,b6=0; int64_t tiles=0;
    for(int64_t t=lo;t+w<=hi;t+=w){ double a=0,b=0,d=0,e=0; for(int64_t u=t;u<t+w;u++){ double D=2.0*q[u]-u,E=2.0*q[u+1]-u-1,z=((1+M_SQRT2)*(D*D+E*E)+2*D*E)/V; a+=D;b+=z;d+=z*z*z;e+=(u&1)?-D:D; }
      a=fabs(a)/w/sg;e=fabs(e)/w/sg;b/=4*w;d/=w;b6+=d;tiles++; if(a>mm)mm=a;if(e>ma)ma=e;if(b>m2)m2=b;if(d>m6)m6=d; }
    printf("g=%d R=%ld ratio=%.4f model=%.4f rho=%.4f mean=%.4f tmean=%.4f talt=%.4f t2=%.3f t6=%.1f b6=%.1f sup=%.2f supn=%.4f\n",g,R,V/Vp,3-rk,(p1/cnt-mu*mu)/V,mu/sg,mm,ma,m2,m6,b6/tiles,sqrt(sup)/sg,sqrt(sup)/hi);
    Vp=V; rk=(rk-1)/(3-rk); }
  return 0; }

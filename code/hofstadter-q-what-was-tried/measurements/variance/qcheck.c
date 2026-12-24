// Q rule from start Q(i)=ceil(i/2), i<=2d (d=1: Hofstadter's Q), to N=2^e (4N bytes). Generation k = (2d 2^(k-1), 2d 2^k].
// usage: qcheck d e    prints variance per generation: whole octave, and its middle half
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int c,char**v){ int64_t d=atoll(v[1]),N=1ll<<atoi(v[2]),Z=2*d; int32_t*q=malloc(4*(N+1)); if(!q)return 2;
  for(int64_t i=1;i<=Z;i++)q[i]=(i+1)/2; if(d==1)q[1]=q[2]=1;
  for(int64_t n=Z+1;n<=N;n++)q[n]=q[n-q[n-1]]+q[n-q[n-2]];
  double pv[2]={0,0}; for(int k=1;Z<<k<=N;k++){ int64_t lo=Z<<(k-1); printf("%2d ",k);
    for(int h=0;h<2;h++){ int64_t a=lo+(h?lo/4:0),b=2*lo-(h?lo/4:0); double s=0,t=0,r1=0,r2=0; if(a<2)a=2;
      for(int64_t n=a+1;n<=b;n++){double D=2.*q[n]-n,D1=2.*q[n-1]-(n-1),D2=2.*q[n-2]-(n-2);s+=D;t+=D*D;r1+=D*D1;r2+=D*D2;}
      double m=s/(b-a),V=t/(b-a)-m*m; printf("  V=%.6g R=%.4f rho %.4f %.4f |",V,pv[h]?V/pv[h]:0,(r1/(b-a)-m*m)/V,(r2/(b-a)-m*m)/V); pv[h]=V; }
    puts(""); } }

// Variance ratio of D(n)=2Q(n)-n per doubling, from an independent uniform start of amplitude m, length L.
// build: gcc -O2 -o ratios ratios.c -lm     usage: ratios L G m seed
// prints: m seed r_1 .. r_G   (variance over the middle 3/4 of each block / same for the previous block)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static uint64_t x; static uint64_t rnd(void){uint64_t z=(x+=0x9E3779B97F4A7C15ull);z=(z^z>>30)*0xBF58476D1CE4E5B9ull;z=(z^z>>27)*0x94D049BB133111EBull;return z^z>>31;}
int main(int c,char**v){
  if(c<5)return 1;
  int64_t L=atoll(v[1]);int G=atoi(v[2]);int64_t m=atoll(v[3]);x=atoll(v[4])*1000003ull;
  int64_t N=L<<G;int32_t*q=malloc((N+1)*sizeof *q);if(!q)return 2;
  double s=0,s2=0;int64_t k=0;
  for(int64_t i=1;i<=L;i++){int64_t mm=((m^i)&1)?m-1:m,d=-mm+2*(int64_t)(rnd()%(uint64_t)(mm+1));int64_t Q=(i+d)/2;if(Q<1)Q=1;
    if(Q>i)Q=i;
    q[i]=Q;if(i>L/8&&i<=L-L/8){d=2*Q-i;s+=d;s2+=(double)d*d;k++;}}
  double V=s2/k-(s/k)*(s/k);printf("%ld %s",(long)m,v[4]);
  for(int g=0;g<G;g++){int64_t lo=L<<g,hi=2*lo,A=lo+lo/8,B=hi-lo/8;s=s2=0;k=0;
    for(int64_t n=lo+1;n<=hi;n++){if(q[n-1]>=n||q[n-2]>=n){printf(" dies %ld\n",(long)n);return 0;}
      q[n]=q[n-q[n-1]]+q[n-q[n-2]];if(n>A&&n<=B){double d=2.0*q[n]-n;s+=d;s2+=d*d;k++;}}
    double W=s2/k-(s/k)*(s/k);printf(" %.5f",W/V);V=W;}
  puts("");}

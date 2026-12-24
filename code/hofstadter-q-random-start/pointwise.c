// Law of D(n)/m at single fixed n (not averaged over n): second and fourth moments over many starts.
// build: gcc -O2 -o pointwise pointwise.c     usage: pointwise m starts seed   (L=12m; limit E u^2=1)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t x; static uint64_t rnd(void){uint64_t z=(x+=0x9E3779B97F4A7C15ull);z=(z^z>>30)*0xBF58476D1CE4E5B9ull;z=(z^z>>27)*0x94D049BB133111EBull;return z^z>>31;}
int main(int c,char**v){int m=atoi(v[1]),R=atoi(v[2]);x=atoll(v[3])*1000003ull;int L=12*m,N=L+4*m;int*D=malloc((N+1)*sizeof*D);
 double S2[8]={0},Q2[8]={0},S1[8]={0};
 for(int r=0;r<R;r++){for(int i=2*m;i<=L;i++){int mm=((m^i)&1)?m-1:m;D[i]=-mm+2*(int)(rnd()%(mm+1));}
  for(int n=L+1;n<=N;n++){int a=(n+1-D[n-1])/2,b=(n+2-D[n-2])/2;int s=2*(D[a]+D[b])+3-D[n-1]-D[n-2];D[n]=s/2;}
  for(int j=0;j<8;j++){int n=L+(j+1)*m/2;double d=(double)D[n]/m;S1[j]+=d;S2[j]+=d*d;Q2[j]+=d*d*d*d;}}
 double V=0;for(int k=0;k<2;k++){int mm=m-k;V+=mm*(mm+2.)/3/m/m/2;}
 for(int j=0;j<8;j++){double e=S2[j]/R,w=Q2[j]/R;printf("m=%d n-L=%.1fm  var/startvar=%.4f (se %.4f)\n",m,(j+1)/2.,(e-S1[j]/R*S1[j]/R)/V,sqrt((w-e*e)/R)/V);}}

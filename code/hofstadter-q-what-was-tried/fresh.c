// Fresh reads in block 1 from the independent uniform start. build: gcc -O2 -o fresh fresh.c   usage: fresh L m seed
// A step n is "fresh" if a_n and a_n+1 were both never read before (by any earlier step). Middle 3/4 of block 1.
// prints: m seed share_fresh share_one_new P(fresh|prev fresh) P(fresh|prev not) mean_gap P(gap>10) P(gap>100) P(gap>m) max_gap
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static uint64_t x; static uint64_t rnd(void){uint64_t z=(x+=0x9E3779B97F4A7C15ull);z=(z^z>>30)*0xBF58476D1CE4E5B9ull;z=(z^z>>27)*0x94D049BB133111EBull;return z^z>>31;}
int main(int c,char**v){if(c<4)return 1;
  int64_t L=atoll(v[1]),m=atoll(v[2]);x=atoll(v[3])*1000003ull;
  int32_t*D=malloc((2*L+2)*4);uint8_t*R=calloc(L+2,1);
  for(int64_t i=1;i<=L;i++){int64_t mm=((m^i)&1)?m-1:m;D[i]=-mm+2*(int64_t)(rnd()%(uint64_t)(mm+1));if(D[i]<2-i)D[i]=2-i;if(D[i]>i)D[i]=i;}
  R[L]=R[L-1]=1; // the initial state counts as read
  int64_t lo=L+L/8,hi=2*L-L/8,k=0,f=0,one=0,ff=0,pf=0,fn=0,pn=0,last=-1,g=0,ng=0,g10=0,g100=0,gm=0,gmax=0;int prev=0;
  for(int64_t n=L+1;n<=2*L-8*m;n++){int64_t a=(n+1-D[n-1])/2,b=(n+2-D[n-2])/2;
    D[n]=(2*(D[a]+D[b])+3-D[n-1]-D[n-2])/2;
    int fr=R[a]==0&&R[a+1]==0,on=R[a]==0||R[a+1]==0; if(R[a]<255)R[a]++; if(R[a+1]<255)R[a+1]++;
    if(n>lo&&n<=hi){k++;f+=fr;one+=on;if(prev){pf++;ff+=fr;}else{pn++;fn+=fr;}
      if(fr){if(last>0){int64_t G=n-last;g+=G;ng++;g10+=G>10;g100+=G>100;gm+=G>m;if(G>gmax)gmax=G;}last=n;}}
    prev=fr;}
  printf("%ld %s %.4f %.4f %.4f %.4f %.3f %.2e %.2e %.2e %ld\n",(long)m,v[3],(double)f/k,(double)one/k,(double)ff/pf,(double)fn/pn,(double)g/ng,(double)g10/ng,(double)g100/ng,(double)gm/ng,(long)gmax);}

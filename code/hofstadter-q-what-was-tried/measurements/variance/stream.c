// Stream generations g0+1..K of the frozen dynamics from an exact periodic base word W_g0, O(max|D|) memory.
// usage: stream base.bin g0 sd0 K x0 x1 clen out.txt    base stretch [x0,x1), chunks of clen base indices (multiple of 4096)
// out lines: k chunk N S1 S2 C1 C2 C3 C4 (sums of D, D^2, D(n)D(n-l))
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#include <sys/mman.h>
#include <string.h>
static void*big(size_t b){ b=(b+(1<<21)-1)&~(size_t)((1<<21)-1); void*q=aligned_alloc(1<<21,b); if(!q)return 0; madvise(q,b,MADV_HUGEPAGE); memset(q,0,b); return q; }
typedef int64_t L; typedef int32_t I;
#define B 4096
#define MF 10.0
static int g0,K; static L x0,x1,clen,p; static I*E;
static struct{ I*r; L mask,M,pos; I tail[4]; L mx; double (*st)[7]; }G[40];
static void block(int k){
  L n=G[k].pos; I t[4+B]; I*o=G[k].r+(n&G[k].mask);
  for(int i=0;i<4;i++)t[i]=G[k].tail[i];
  if(k==g0){ L j=((n%p)+p)%p; for(int i=0;i<B;i++){t[4+i]=o[i]=E[j]; if(++j==p)j=0;} }
  else{ I*q=G[k-1].r; L m=G[k-1].mask; L d1=t[3],d2=t[2];
    for(int i=0;i<B;i++){ L D=(L)q[((n+i+1-d1)>>1)&m]+q[((n+i+2-d2)>>1)&m]+((3-d1-d2)>>1); o[i]=t[4+i]=D; d2=d1; d1=D; } }
  I mx=0; for(int i=4;i<4+B;i++){I a=abs(t[i]); if(a>mx)mx=a;} if(mx>G[k].mx)G[k].mx=mx;
  if(k>g0&&mx>G[k].M){printf("window exceeded at gen %d: %d\n",k,mx);exit(5);}
  int s=k-g0; L x=n>>s; if(x>=x0&&x<x1){ double a0=0,a1=0,b1=0,b2=0,b3=0,b4=0;
    for(int i=4;i<4+B;i++){double d=t[i];a0+=d;a1+=d*d;b1+=d*t[i-1];b2+=d*t[i-2];b3+=d*t[i-3];b4+=d*t[i-4];}
    double*S=G[k].st[(x-x0)/clen]; S[0]+=B;S[1]+=a0;S[2]+=a1;S[3]+=b1;S[4]+=b2;S[5]+=b3;S[6]+=b4; }
  for(int i=0;i<4;i++)G[k].tail[i]=t[B+i];
  G[k].pos=n+B;
}
static void adv(int k,L upto){ while(G[k].pos<=upto){ if(k>g0)adv(k-1,(G[k].pos+B+2+G[k].M)/2+1); block(k);} }
int main(int c,char**v){
  FILE*f=fopen(v[1],"rb");fseek(f,0,2);p=ftell(f)/4;rewind(f);E=malloc(4*p);if(fread(E,4,p,f)!=(size_t)p)return 2;fclose(f);
  g0=atoi(v[2]);double sd=atof(v[3]);K=atoi(v[4]);x0=atoll(v[5]);x1=atoll(v[6]);clen=atoll(v[7]);
  if(clen%B||x0%B||x1%B)return 3; int nc=(x1-x0+clen-1)/clen; double mem=0;
  for(int k=g0;k<=K;k++) G[k].M=MF*sd*pow(1.85,k-g0);
  for(int k=g0;k<=K;k++){ L need=(k<K?G[k+1].M:0)+8*B,z=B; while(z<need)z*=2; G[k].mask=z-1; G[k].r=big(4*z); mem+=4.0*z; G[k].st=calloc(nc,sizeof*G[k].st);
    if(!G[k].r)return 4; }
  L st=(x0<<(K-g0))-16*B; for(int k=K;k>=g0;k--){ G[k].pos=st; G[k].tail[3]=1;G[k].tail[2]=0; st=((st-G[k].M)/2-17*B)&~(L)(B-1); }
  fprintf(stderr,"rings %.0f MB, base %.0f MB\n",mem/1e6,4.0*p/1e6);
  clock_t t0=clock(); adv(K,(x1<<(K-g0))-1);
  double steps=2.0*(x1-x0)*pow(2,K-g0); fprintf(stderr,"%.1f s, %.2f ns/step\n",(double)(clock()-t0)/CLOCKS_PER_SEC,1e9*(clock()-t0)/CLOCKS_PER_SEC/steps);
  FILE*o=fopen(v[8],"w"); for(int k=g0;k<=K;k++)for(int i=0;i<nc;i++){double*S=G[k].st[i]; fprintf(o,"%d %ld",k,(long)((x0+(L)i*clen)/clen)); for(int j=0;j<7;j++)fprintf(o," %.17g",S[j]); fprintf(o,"\n");}
  fclose(o); for(int k=g0;k<=K;k++)printf("gen %d max|D|/M=%.3f\n",k,(double)G[k].mx/G[k].M);
}

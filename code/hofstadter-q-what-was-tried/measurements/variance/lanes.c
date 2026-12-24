// As stream.c, but SL base stretches advance in lockstep in one thread (hides memory latency). One chunk per lane.
// usage: lanes base.bin g0 sd0 K clen out.txt x0_1 .. x0_SL     each stretch [x0,x0+clen), clen and x0 multiples of 4096
// out lines: k x0/4096 N S1 S2 C1 C2 C3 C4
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <sys/mman.h>
#ifndef SL
#define SL 2
#endif
typedef int64_t L; typedef int32_t I;
#define B 4096
#define MF 10.0
static void*big(size_t b){ b=(b+(1<<21)-1)&~(size_t)((1<<21)-1); void*q=aligned_alloc(1<<21,b); if(!q)exit(4); madvise(q,b,MADV_HUGEPAGE); memset(q,0,b); return q; }
static int g0,K; static L x0[SL],clen,p; static I*E;
static struct{ I*r[SL]; L mask,M,pos; I tail[SL][4]; L mx; double st[SL][7]; }G[40];   // pos is lane 0's; lane l is shifted by (x0[l]-x0[0])<<s
static void block(int k){
  static I t[SL][4+B]; int s=k-g0; L N[SL]; I*o[SL];
  for(int l=0;l<SL;l++){ N[l]=G[k].pos+((x0[l]-x0[0])<<s); o[l]=G[k].r[l]+(N[l]&G[k].mask); memcpy(t[l],G[k].tail[l],16); }
  if(k==g0) for(int l=0;l<SL;l++){ L j=((N[l]%p)+p)%p; for(int i=0;i<B;i++){t[l][4+i]=o[l][i]=E[j]; if(++j==p)j=0;} }
  else{ L m=G[k-1].mask,d1[SL],d2[SL]; I*q[SL]; for(int l=0;l<SL;l++){q[l]=G[k-1].r[l];d1[l]=t[l][3];d2[l]=t[l][2];}
    for(int i=0;i<B;i++) for(int l=0;l<SL;l++){ L n=N[l]+i; L D=(L)q[l][((n+1-d1[l])>>1)&m]+q[l][((n+2-d2[l])>>1)&m]+((3-d1[l]-d2[l])>>1); o[l][i]=t[l][4+i]=D; d2[l]=d1[l]; d1[l]=D; } }
  for(int l=0;l<SL;l++){ I*T=t[l]; I mx=0; for(int i=4;i<4+B;i++){I a=abs(T[i]); if(a>mx)mx=a;} if(mx>G[k].mx)G[k].mx=mx;
    if(k>g0&&mx>G[k].M){printf("window exceeded at gen %d: %d\n",k,mx);exit(5);}
    L x=N[l]>>s; if(x>=x0[l]&&x<x0[l]+clen){ double a0=0,a1=0,b1=0,b2=0,b3=0,b4=0;
      for(int i=4;i<4+B;i++){double d=T[i];a0+=d;a1+=d*d;b1+=d*T[i-1];b2+=d*T[i-2];b3+=d*T[i-3];b4+=d*T[i-4];}
      double*S=G[k].st[l]; S[0]+=B;S[1]+=a0;S[2]+=a1;S[3]+=b1;S[4]+=b2;S[5]+=b3;S[6]+=b4; }
    memcpy(G[k].tail[l],T+B,16); }
  G[k].pos+=B;
}
static void adv(int k,L upto){ while(G[k].pos<=upto){ if(k>g0)adv(k-1,(G[k].pos+B+2+G[k].M)/2+1); block(k);} }
int main(int c,char**v){
  if(c!=7+SL)return 1; FILE*f=fopen(v[1],"rb");fseek(f,0,2);p=ftell(f)/4;E=mmap(0,4*p,PROT_READ,MAP_SHARED,fileno(f),0);
  g0=atoi(v[2]);double sd=atof(v[3]);K=atoi(v[4]);clen=atoll(v[5]); for(int l=0;l<SL;l++){x0[l]=atoll(v[7+l]);if(x0[l]%B)return 3;} if(clen%B)return 3;
  double mem=0; for(int k=g0;k<=K;k++) G[k].M=MF*sd*pow(1.85,k-g0);
  for(int k=g0;k<=K;k++){ L need=(k<K?G[k+1].M:0)+8*B,z=B; while(z<need)z*=2; G[k].mask=z-1; for(int l=0;l<SL;l++)G[k].r[l]=big(4*z); mem+=4.0*z*SL; }
  L st=(x0[0]<<(K-g0))-16*B; for(int k=K;k>=g0;k--){ G[k].pos=st; for(int l=0;l<SL;l++){G[k].tail[l][3]=1;G[k].tail[l][2]=0;} st=((st-G[k].M)/2-17*B)&~(L)(B-1); }
  clock_t t0=clock(); adv(K,((x0[0]+clen)<<(K-g0))-1); double T=(double)(clock()-t0)/CLOCKS_PER_SEC;
  FILE*o=fopen(v[6],"w"); for(int k=g0;k<=K;k++)for(int l=0;l<SL;l++){double*S=G[k].st[l]; fprintf(o,"%d %ld",k,x0[l]/4096); for(int j=0;j<7;j++)fprintf(o," %.17g",S[j]); fprintf(o,"\n");}
  fclose(o); double mm=0; for(int k=g0+1;k<=K;k++)if((double)G[k].mx/G[k].M>mm)mm=(double)G[k].mx/G[k].M; printf("%s rings %.0f MB %.1f s, max|D|/window %.3f\n",v[6],mem/1e6,T,mm);
}

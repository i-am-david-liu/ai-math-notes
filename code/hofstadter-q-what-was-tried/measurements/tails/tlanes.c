// Tail version of scripts/variance/lanes.c: SL base stretches advance in lockstep in one thread (hides memory latency). One chunk per lane.
// usage: lanes base.bin g0 sd0 K clen out.txt x0_1 .. x0_SL     each stretch [x0,x0+clen), clen and x0 multiples of 4096
// out records (float64): k x0 sg | 9 sub-stretches x (N, sums of x^1..x^12, x^16, x^20, x^24, max|x|) | histogram 2048 bins of x*64+1024 ; x = D/sg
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
static struct{ I*r[SL]; L mask,M,pos; I tail[SL][4]; L mx; double sg,(*st)[9][17],(*hi)[2048]; }G[40];   // pos is lane 0's; lane l is shifted by (x0[l]-x0[0])<<s
static void block(int k){
  static I t[SL][4+B]; int s=k-g0; L N[SL]; I*o[SL];
  for(int l=0;l<SL;l++){ N[l]=G[k].pos+((x0[l]-x0[0])<<s); o[l]=G[k].r[l]+(N[l]&G[k].mask); memcpy(t[l],G[k].tail[l],16); }
  if(k==g0) for(int l=0;l<SL;l++){ L j=((N[l]%p)+p)%p; for(int i=0;i<B;i++){t[l][4+i]=o[l][i]=E[j]; if(++j==p)j=0;} }
  else{ L m=G[k-1].mask,d1[SL],d2[SL]; I*q[SL]; for(int l=0;l<SL;l++){q[l]=G[k-1].r[l];d1[l]=t[l][3];d2[l]=t[l][2];}
    for(int i=0;i<B;i++) for(int l=0;l<SL;l++){ L n=N[l]+i; L D=(L)q[l][((n+1-d1[l])>>1)&m]+q[l][((n+2-d2[l])>>1)&m]+((3-d1[l]-d2[l])>>1); o[l][i]=t[l][4+i]=D; d2[l]=d1[l]; d1[l]=D; } }
  for(int l=0;l<SL;l++){ I*T=t[l]; I mx=0; for(int i=4;i<4+B;i++){I a=abs(T[i]); if(a>mx)mx=a;} if(mx>G[k].mx)G[k].mx=mx;
    if(k>g0&&mx>G[k].M){printf("window exceeded at gen %d: %d\n",k,mx);exit(5);}
    L x=N[l]>>s; if(x>=x0[l]&&x<x0[l]+clen){ double a[16]={0},iv=1/G[k].sg,*H=G[k].hi[l],*S=G[k].st[l][(x-x0[l])*9/clen];
      for(int i=4;i<4+B;i++){double u=T[i]*iv,u2=u*u,u3=u2*u,u4=u2*u2,u8=u4*u4,u12=u8*u4;
        a[1]+=u;a[2]+=u2;a[3]+=u3;a[4]+=u4;a[5]+=u4*u;a[6]+=u4*u2;a[7]+=u4*u3;a[8]+=u8;a[9]+=u8*u;a[10]+=u8*u2;a[11]+=u8*u3;a[12]+=u12;
        a[13]+=u8*u8;a[14]+=u12*u8;a[15]+=u12*u12; }
      for(int i=4;i<4+B;i++){int h=(int)(T[i]*iv*64+1024); H[h<0?0:h>2047?2047:h]++;}
      S[0]+=B; for(int j=1;j<16;j++)S[j]+=a[j]; if(mx*iv>S[16])S[16]=mx*iv; }
    memcpy(G[k].tail[l],T+B,16); }
  G[k].pos+=B;
}
static void adv(int k,L upto){ while(G[k].pos<=upto){ if(k>g0)adv(k-1,(G[k].pos+B+2+G[k].M)/2+1); block(k);} }
int main(int c,char**v){
  if(c!=7+SL)return 1; FILE*f=fopen(v[1],"rb");fseek(f,0,2);p=ftell(f)/4;E=mmap(0,4*p,PROT_READ,MAP_SHARED,fileno(f),0);
  g0=atoi(v[2]);double sd=atof(v[3]);K=atoi(v[4]);clen=atoll(v[5]); for(int l=0;l<SL;l++){x0[l]=atoll(v[7+l]);if(x0[l]%B)return 3;} if(clen%B)return 3;
  double mem=0; for(int k=g0;k<=K;k++) {G[k].sg=sd*pow(1.85,k-g0);G[k].M=MF*G[k].sg;G[k].st=calloc(SL,sizeof*G[k].st);G[k].hi=calloc(SL,sizeof*G[k].hi);}
  for(int k=g0;k<=K;k++){ L need=(k<K?G[k+1].M:0)+8*B,z=B; while(z<need)z*=2; G[k].mask=z-1; for(int l=0;l<SL;l++)G[k].r[l]=big(4*z); mem+=4.0*z*SL; }
  L st=(x0[0]<<(K-g0))-16*B; for(int k=K;k>=g0;k--){ G[k].pos=st; for(int l=0;l<SL;l++){G[k].tail[l][3]=1;G[k].tail[l][2]=0;} st=((st-G[k].M)/2-17*B)&~(L)(B-1); }
  clock_t t0=clock(); adv(K,((x0[0]+clen)<<(K-g0))-1); double T=(double)(clock()-t0)/CLOCKS_PER_SEC;
  FILE*o=fopen(v[6],"w"); for(int k=g0;k<=K;k++)for(int l=0;l<SL;l++){double h[3]={k,x0[l],G[k].sg}; fwrite(h,8,3,o); fwrite(G[k].st[l],8,9*17,o); fwrite(G[k].hi[l],8,2048,o);}
  fclose(o); double mm=0; for(int k=g0+1;k<=K;k++)if((double)G[k].mx/G[k].M>mm)mm=(double)G[k].mx/G[k].M; printf("%s rings %.0f MB %.1f s, max|D|/window %.3f\n",v[6],mem/1e6,T,mm);
}

// Enumerate attractor words of the frozen dynamics reading periodic word E, exact stats of each.
// usage: attr parent.bin|- nstates(0=all in |D|<=M) M outprefix [seed]      ("-" = generation 0 word i mod 2)
// word files: int32, entry j = value at index n==j mod P. States taken at n = 1 mod 2p.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef int64_t L; typedef struct{int32_t a,b;}S;
static L p; static int32_t*E;
static inline L md(L a){ if(a>=p)a-=p; else if(a<0)a+=p; if(a<0||a>=p){a%=p;if(a<0)a+=p;} return a;}
static inline int32_t step(L n,int32_t d1,int32_t d2){ return E[md((n+1-d1)/2)]+E[md((n+2-d2)/2)]+(3-d1-d2)/2; }
static int cmp(const void*x,const void*y){return memcmp(x,y,8);}
static L uniq(S*s,L m){ qsort(s,m,8,cmp); L k=0; for(L i=0;i<m;i++) if(!k||memcmp(&s[i],&s[k-1],8)) s[k++]=s[i]; return k;}
static uint64_t r=88172645463325252ull; static uint64_t rnd(){r^=r<<13;r^=r>>7;r^=r<<17;return r;}
int main(int c,char**v){
  if(!strcmp(v[1],"-")){p=2;E=malloc(8);E[0]=0;E[1]=1;}
  else{FILE*f=fopen(v[1],"rb");fseek(f,0,2);p=ftell(f)/4;rewind(f);E=malloc(4*p);if(fread(E,4,p,f)!=(size_t)p)return 2;fclose(f);}
  L ns=atoll(v[2]),M=atoll(v[3])&~1ll; if(c>5)for(int i=0;i<100*atoi(v[5]);i++)rnd();
  L m=0; S*s; L B=2*p;
  if(!ns){ s=malloc(8*(M+1)*(M+2)); for(L a=-M;a<=M;a+=2)for(L b=-M-1;b<=M+1;b+=2){s[m].a=a;s[m++].b=b;} }
  else { s=malloc(8*ns); for(;m<ns;m++){s[m].a=2*(L)(rnd()%(M+1))-M;s[m].b=2*(L)(rnd()%(M+1))-M+1;} }
  L m0=m;
  // one block with periodic dedup => image of the block map; repeat until only cycles remain
  L img1=0; int blocks=0;
  for(;;){ L before=m; L n=1,next=1; while(n<=B){ L h=next<4096?next:4096; if(n+h>B+1)h=B+1-n;
      for(L i=0;i<m;i++){int32_t d1=s[i].a,d2=s[i].b; for(L j=0;j<h;j++){int32_t D=step(n+j,d1,d2);d2=d1;d1=D;} s[i].a=d1;s[i].b=d2;}
      n+=h; if(next<4096)next*=2; m=uniq(s,m);} 
    blocks++; if(blocks==1)img1=m; if(m==before&&blocks>1)break; }
  // counts stable, but sampled states may still be on transients: walk each to its cycle
  #define BLK(x) for(L n=1;n<=B;n++){int32_t D=step(n,x.a,x.b);x.b=x.a;x.a=D;}
  L stable=m,nc=0; S*cy=0;
  for(L i=0;i<m;i++){ S h=s[i],t=h; L pw=1,lam=0; int known=0;
    do{ if(lam==pw){t=h;pw*=2;lam=0;} BLK(h); lam++; if(nc&&bsearch(&h,cy,nc,8,cmp)){known=1;break;} }while(cmp(&h,&t));
    if(!known){ cy=realloc(cy,8*(nc+lam)); for(L j=0;j<lam;j++){cy[nc+j]=h;BLK(h);} nc=uniq(cy,nc+lam);} }
  s=cy; m=nc;
  printf("p=%ld states0=%ld image1=%ld survivors=%ld cyclic=%ld after %d blocks\n",p,m0,img1,stable,m,blocks); fflush(stdout);
  char*seen=calloc(m,1); int id=0;
  for(L i=0;i<m;i++) if(!seen[i]){ int32_t d1=s[i].a,d2=s[i].b; L lam=0,n=1; char fn[300]; snprintf(fn,300,"%s.%d.bin",v[4],id);
    int32_t*W=malloc(4*B*(m)); if(!W)return 3;
    do{ for(L j=0;j<B;j++,n++){int32_t D=step((n-1)%B+1,d1,d2);W[n-1]=D;d2=d1;d1=D;} lam++;
      S t={d1,d2}; S*q=bsearch(&t,s,m,8,cmp); if(!q){puts("ERR");return 4;} seen[q-s]=1; }while(d1!=s[i].a||d2!=s[i].b);
    L P=lam*B; __int128 S1=0,S2=0,C[5]={0}; L mx=0; for(L j=0;j<P;j++){L D=W[j];S1+=D;S2+=D*D;if(labs(D)>mx)mx=labs(D); for(int l=1;l<5;l++)C[l]+=D*(L)W[(j+l)%P];}
    double mean=(double)S1/P,V=(double)S2/P-mean*mean;
    printf(" word %d mult=%ld P=%ld mean=%.6f V=%.8g max|D|=%ld rho1..4=%.5f %.5f %.5f %.5f\n",id,lam,P,mean,V,mx,((double)C[1]/P-mean*mean)/V,((double)C[2]/P-mean*mean)/V,((double)C[3]/P-mean*mean)/V,((double)C[4]/P-mean*mean)/V);
    FILE*f=fopen(fn,"wb"); fwrite(W+P-1,4,1,f); fwrite(W,4,P-1,f); fclose(f); free(W); id++; }
}

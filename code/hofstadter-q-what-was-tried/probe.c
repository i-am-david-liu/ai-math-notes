// Second doubling probe. build: gcc -O2 -o probe probe.c -lm   usage: probe L m seed start   (start 0: independent uniform, 1: ideal u^(1))
// start 0: statistics of block 2 = (2L,4L], reading B = block 1. start 1: statistics of block 1 = (L,2L], reading B = the start.
// All averages over the middle 3/4 of the block, divided by the variance V of B over the positions of its middle 3/4.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t x; static uint64_t rnd(void){uint64_t z=(x+=0x9E3779B97F4A7C15ull);z=(z^z>>30)*0xBF58476D1CE4E5B9ull;z=(z^z>>27)*0x94D049BB133111EBull;return z^z>>31;}
static double U(void){return 2*((rnd()>>11)*0x1p-53)-1;}
#define H 400
int main(int c,char**v){
  if(c<5)return 1;
  int64_t L=atoll(v[1]);double m=atof(v[2]);x=atoll(v[3])*1000003ull;int st=atoi(v[4]);
  int64_t N=st?2*L:4*L,P=N/2;int32_t*D=malloc((N+2)*4);uint8_t*R=calloc(P+2,1);if(!D||!R)return 2;
  double u1=0,u2=0;
  for(int64_t i=1;i<=L;i++){double u;
    if(st){u=-u1/2-u2/2+U()+U();u2=u1;u1=u;double z=u*m;int64_t k=llround((z-(i&1))/2)*2+(i&1);D[i]=k;}
    else{int64_t mm=(((int64_t)m^i)&1)?m-1:m;D[i]=-mm+2*(int64_t)(rnd()%(uint64_t)(mm+1));}
    if(D[i]<2-i)D[i]=2-i;
    if(D[i]>i)D[i]=i;}
  int64_t lo=P+P/8,hi=N-P/8;double S[14]={0};int64_t k=0;static double hr[2*H+1],ha[2*H+1];double sc=H/(6*m);
  for(int64_t n=L+1;n<=N;n++){int64_t a=(n+1-(int64_t)D[n-1])/2,b=(n+2-(int64_t)D[n-2])/2;
    if(a<1||b<1||a>=n||b>=n){puts("dies");return 0;}
    D[n]=(2*(D[a]+D[b])+3-D[n-1]-D[n-2])/2;
    if(n>lo&&n<=hi){double X=D[a],Y=D[a+1],w=D[b],d1=D[n-1],d2=D[n-2],d=D[n];
      double t[14]={X*X,Y*Y,X*Y,X*d1,X*d2,X*w,Y*d1,Y*d2,Y*w,d*d,X,d,X*X*X*X,X*X*d1*d1};for(int i=0;i<14;i++)S[i]+=t[i];k++;hr[H+(int)lrint(X*sc)]++;}
    if(R[a]<255)R[a]++;}
  int64_t p0=lo/2,p1=hi/2,q=0;double s=0,s2=0,s4=0,sxy=0;
  for(int64_t p=p0;p<p1;p++){double z=D[p];s+=z;s2+=z*z;s4+=z*z*z*z;sxy+=z*D[p+1];q++;ha[H+(int)lrint(z*sc)]++;}
  double mu=s/q,V=s2/q-mu*mu;double nb=0,nn=0,n1=0,un=0;
  for(int64_t p=p0;p<p1;p++){double e=(double)D[p]*D[p]/V-1;n1+=R[p];nn+=(double)R[p]*R[p];nb+=R[p]*e;un+=R[p]==0;}
  double se2=s4/q/V/V-1;n1/=q;nn=nn/q-n1*n1;
  double ks=0,A=0,B=0;for(int i=0;i<=2*H;i++){A+=hr[i]/k;B+=ha[i]/q;if(fabs(A-B)>ks)ks=fabs(A-B);}
  for(int i=0;i<14;i++)S[i]/=k;
  double id=1.5*(S[0]+S[1])-S[2]-S[8]+3*S[5]-S[6]+.5*S[7]-S[3]-1.5*S[4];
  // m seed ratio | identity | xx yy xy(minus position average) xd1 xd2 xw yd1 yd2 yw | x4 excess, x2d1^2 excess, corr(N,B^2), KS, unread, varN
  printf("%g %s %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.4f %.4f\n",m,v[3],(S[9]-S[11]*S[11])/V,id/V,S[0]/V-1,S[1]/V-1,(S[2]-sxy/q)/V,
    S[3]/V,S[4]/V,S[5]/V,S[6]/V,S[7]/V,S[8]/V,S[12]/(s4/q)-1,S[13]/S[0]/S[9]-1,nb/q/sqrt(nn*se2),ks,un/q,nn);}

// Rule B straight from Q. run mode L m eps seed blocks ; start: 0 uniform 1 const m 2 alternating +-m 3 alkan 4 small noise(m/200)+one spike pair +-m 5 worst: sign blocks 6 all +m on even/-m on odd in half
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t s0,s1;static inline uint64_t rl(uint64_t a,int k){return a<<k|a>>(64-k);}
static inline uint64_t rn(){uint64_t a=s0,b=s1,r=rl(a*5,7)*9;b^=a;s0=rl(a,24)^b^(b<<16);s1=rl(b,37);return r;}
static long U(long k){return ((rn()>>32)*(uint64_t)k)>>32;}
int main(int c,char**v){int mode=atoi(v[1]);long L=atol(v[2]),m=atol(v[3]);double eps=atof(v[4]);s0=12345+atol(v[5])*0x9e3779b97f4a7c15ULL;s1=~s0;for(int i=0;i<40;i++)rn();int B=atoi(v[6]);long N=L<<B;
 int32_t*Q=malloc(4*(N+3));int8_t*bad=0;long sp=3*L/4;
 for(long i=1;i<=L;i++){long k=((m^i)&1)?m-1:m,d;long par=i&1;long m2=m/200+2,k2=((m2^i)&1)?m2-1:m2;
  switch(mode){case 0:d=-k+2*U(k+1);break;case 1:d=k;break;case 2:d=par?k:-k;break;case 3:d=par;break;case 4:d=-k2+2*U(k2+1);if(i==sp)d=k;if(i==sp+1)d=-k;break;case 5:d=((i/(4*m))&1)?k:-k;break;default:d=i<3*L/4?(par?k:-k):k;}
  if(d<2-i)d=par?1:0;if(d>i)d=par;Q[i]=(i+d)/2;}
 #define D(i) (2.0*Q[i]-(i))
 long xp=0,R=pow(L,eps);double chk=0;double pv=0,pn=0;long pX=0;
 double V=0,mu=0,mx=0;for(long i=1;i<=L;i++){mu+=D(i);V+=D(i)*D(i);if(i<L){double x=D(i),y=D(i+1),n=(1+M_SQRT2)*(x*x+y*y)+2*x*y;if(n>mx)mx=n;}}mu/=L;pv=V/L-mu*mu;pn=sqrt(mx);
 printf("mode %d L=%ld m=%ld eps=%.2f seed %s | b0 mean %.1f sd %.1f maxN %.0f\n",mode,L,m,eps,v[5],mu,sqrt(pv),pn);
 for(int b=1;b<=B;b++){V=mu=mx=0;double al=0,wm=0,ws=0,wa=0,maxwm=0,maxwa=0;long cnt=0,big=0;long lo=L<<(b-1);
  for(long n=lo+1;n<=2*lo;n++){if((n&63)==0||n<L+3)R=(long)pow(n,eps);long xi=U(2*R+1)-R;long p=n-Q[n-1]+xi,q=n-Q[n-2]+xp;if(p<1||p>=n||q<1||q>=n){printf("DIES %ld\n",n);return 0;}
   Q[n]=Q[p]+Q[q];if(n<L+2000){double e=D(n)+.5*D(n-1)+.5*D(n-2)-(D(p)+xi+D(q)+xp+1.5);chk+=fabs(e);}xp=xi;
   double x=D(n-1),y=D(n),nn=(1+M_SQRT2)*(x*x+y*y)+2*x*y;if(n>lo+1&&nn>mx)mx=nn;mu+=y;V+=y*y;ws+=y;wa+=(n&1)?y:-y;if(++cnt==2*R+1){if(fabs(ws/cnt)>maxwm)maxwm=fabs(ws/cnt);if(fabs(wa/cnt)>maxwa)maxwa=fabs(wa/cnt);ws=wa=0;cnt=0;}}
  mu/=lo;double va=V/lo-mu*mu;mx=sqrt(mx);printf("  b%d R=%ld mean %.2f sd %.1f var ratio %.4f maxN %.0f (x%.3f) maxN/sd %.1f win-mean %.1f win-alt %.1f max|N|/n %.3f\n",b,R,mu,sqrt(va),va/pv,mx,mx/pn,mx/sqrt(va),maxwm,maxwa,mx/lo);pv=va;pn=mx;}
 printf("  (1.1) residual sum %.1f\n",chk);}

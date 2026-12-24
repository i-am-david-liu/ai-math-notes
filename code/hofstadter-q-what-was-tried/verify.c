// Runs the plain rule on Q from a sparse start. usage: verify file.start [nmax]   (exit 1 if the start breaks |D|<=m or parity)
// Default on 1..L: D(i)=0 for even i, a fixed hash sign +-1 for odd i; the file lists the exceptions. Prints sup|D| per block over 2^(j)m.
#include <stdio.h>
#include <stdlib.h>
// Stores Q in full up to 0.63 nmax and the last 2^20 values beyond (a read that misses both stops the program).
#define G(i) (*((i)<=S?&Q[i]:&R[(i)&1048575]))
static inline int bg0(long long i){ unsigned x=(unsigned)i*0x9E3779B1u; x^=x>>15; x*=0x85EBCA6Bu; return (i&1)?(((x>>13)&1)?1:-1):0; }
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); long long m,L,n,s,k,want; if(!f||fscanf(f,"%lld %lld %lld %lld %lld %lld",&k,&m,&L,&n,&want,&s)!=6) return 2;
 long long X=c>2?atoll(v[2]):n; long long S=(long long)(0.63*X)+1000; if(S<100000000)S=X<100000000?X:100000000; if(S<L)S=L; int*Q=malloc((S+2)*sizeof(int)),*R=malloc(sizeof(int)<<20); if(!Q||!R) return 2; for(long long i=1;i<=L;i++) Q[i]=(i+bg0(i))/2;
 for(long long i=0;i<s;i++){ long long p,d; if(fscanf(f,"%lld %lld",&p,&d)!=2) return 2; if(p<1||p>L||((p^d)&1)||llabs(d)>m){puts("bad start");return 1;} Q[p]=(p+d)/2; }
 for(long long i=1;i<=L;i++) if(Q[i]<1||llabs(2LL*Q[i]-i)>m){puts("bad start");return 1;}
 long long hi=2*L,M=0,at=0,b=1; printf("k=%lld m=%lld L=%lld L/m=%.1f\n",k,m,L,(double)L/m);
 for(long long i=L+1;i<=X;i++){ long long q1=G(i-1),q2=G(i-2); if(q1>=i||q2>=i||q1<1||q2<1){ printf("dies at %lld (block %lld)\n",i,b); return 0; }
  long long a=i-q1,b2=i-q2; if((a>S&&a<i-1048575)||(b2>S&&b2<i-1048575)){puts("ring miss");return 2;} int z=G(a)+G(b2); G(i)=z; long long d=llabs(2LL*z-i); if(d>M){M=d;at=i;}
  if(i==hi||i==X){ printf("block %lld%s: sup|D|=%lld =%.4f m, ratio/2^k %.4f at n=%lld\n",b,i<hi?" (part)":"",M,(double)M/m,(double)M/m/(1LL<<b),at); hi*=2;b++; M=0; } }
 printf("D(n)=%lld planned %lld %s\n",2LL*G(n)-n,want,2LL*G(n)-n==want?"MATCH":"DIFFER"); return 0; }

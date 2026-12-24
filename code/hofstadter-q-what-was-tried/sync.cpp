// recovery certificate: periodic background (period l, 0 at even, +-1 at odd). For each level j, do ALL states in the absorbing box merge?
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cmath>
#include <random>
using namespace std;typedef long long I;
int main(int c,char**v){int l=atoi(v[1]),kmax=atoi(v[2]),seed=atoi(v[3]),alk=c>4?atoi(v[4]):0;mt19937 g(seed);vector<int>E(l);for(int i=0;i<l;i++)E[i]=i&1?(alk?1:(g()&1?1:-1)):0;double b=1;
 for(int j=1;j<=kmax;j++){I P=E.size(),P2=2*P;I box=(I)floor(5.27659*b+1.5)+1;auto e=[&](I p){p%=P;if(p<0)p+=P;return (I)E[p];};
  vector<pair<I,I>>S;I t=0;for(I d1=-box;d1<=box;d1++)if((d1-(t-1))%2==0)for(I d2=-box;d2<=box;d2++)if((d2-t)%2==0)S.push_back({d1,d2});size_t n0=S.size();
  I lim=60*P2+400;I next=1;I merged=-1;while(t<lim){for(auto&s:S){I d1=s.first,d2=s.second;I a=(t+1-d1)>>1,bb=(t+2-d2)>>1;I d=e(a)+e(bb)+((3-d1-d2)>>1);s={d,d1};}t++;
   if(t>=next||S.size()<200){sort(S.begin(),S.end());S.erase(unique(S.begin(),S.end()),S.end());next=t+max<I>(1,t/8);if(S.size()==1&&merged<0){merged=t;break;}}}
  if(merged<0){printf("level %d box %lld states %zu: NOT merged, %zu left after %lld steps (%lld periods)\n",j,box,n0,S.size(),t,t/P2);return 1;}
  // canonical orbit over a full period
  I d1=S[0].first,d2=S[0].second;while(t%P2){I d=e((t+1-d1)>>1)+e((t+2-d2)>>1)+((3-d1-d2)>>1);d2=d1;d1=d;t++;}
  vector<int>F(P2);I s1=d1,s2=d2;b=0;for(I i=0;i<P2;i++){I d=e((t+1-d1)>>1)+e((t+2-d2)>>1)+((3-d1-d2)>>1);F[i]=d;b=max(b,fabs((double)d));d2=d1;d1=d;t++;}
  bool per=d1==s1&&d2==s2;printf("level %d box %lld states %zu merged after %lld steps; background periodic %d, sup %g\n",j,box,n0,merged,per,b);if(!per)return 1;E=F;}
 return 0;}

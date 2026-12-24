// Tails of D(n)=2Q(n)-n per octave (2^j,2^(j+1)], j=12..e-1, 512 equal slices. usage: qtails e out.bin pinn.txt
// records (float64): j sigma | 512 x (N, sums x^1..x^12, x^16,x^20,x^24, max|x|) | hist 2048 bins x*64+1024 ; x=D/sigma
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
int main(int c,char**v){ int e=atoi(v[1]); int64_t N=1ll<<e; int32_t*q=malloc(4*(N+1)); if(!q)return 2; q[1]=q[2]=1;
  for(int64_t n=3;n<=N;n++)q[n]=q[n-q[n-1]]+q[n-q[n-2]];
  FILE*o=fopen(v[2],"wb"); static double st[512][17],H[2048];
  for(int j=12;j<e;j++){ int64_t lo=1ll<<j,w=lo/512; double s=0,t=0; for(int64_t n=lo+1;n<=2*lo;n++){double D=2.*q[n]-n;s+=D;t+=D*D;}
    double sg=sqrt(t/lo-s/lo*s/lo),iv=1/sg; memset(st,0,sizeof st); memset(H,0,sizeof H);
    for(int i=0;i<512;i++){ double a[16]={0},m=0; for(int64_t n=lo+1+i*w;n<=lo+(i+1)*w;n++){ double u=(2.*q[n]-n)*iv,u2=u*u,u3=u2*u,u4=u2*u2,u8=u4*u4,u12=u8*u4;
        a[1]+=u;a[2]+=u2;a[3]+=u3;a[4]+=u4;a[5]+=u4*u;a[6]+=u4*u2;a[7]+=u4*u3;a[8]+=u8;a[9]+=u8*u;a[10]+=u8*u2;a[11]+=u8*u3;a[12]+=u12;a[13]+=u8*u8;a[14]+=u12*u8;a[15]+=u12*u12; m=fmax(m,fabs(u)); 
        int h=(int)(u*64+1024); H[h<0?0:h>2047?2047:h]++; }
      st[i][0]=w; for(int k=1;k<16;k++)st[i][k]=a[k]; st[i][16]=m; }
    double h[2]={j,sg}; fwrite(h,8,2,o); fwrite(st,8,512*17,o); fwrite(H,8,2048,o); }
  fclose(o);
  // Pinn's figure 8: R = n^-0.88 (Q-[n/2]), 2^13.5 < n <= 2^25.5
  static double P[1200]; double s=0,t=0,f=0; int64_t a=(int64_t)pow(2,13.5)+1,b=(int64_t)pow(2,25.5); for(int64_t n=a;n<=b;n++){double R=(q[n]-n/2)*pow(n,-.88);s+=R;t+=R*R;f+=R*R*R*R;int h=(int)((R+.3)*2000);if(h>=0&&h<1200)P[h]++;}
  double M=b-a+1; o=fopen(v[3],"w"); fprintf(o,"# mean %g sd %g raw kurtosis %g\n",s/M,sqrt(t/M-s/M*s/M),f*M/t/t); for(int h=0;h<1200;h++)fprintf(o,"%g %g\n",(h+.5)/2000-.3,P[h]/M*2000); fclose(o);
}

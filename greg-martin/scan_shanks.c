// scan_shanks.c: exhaustive walk of A_d(x) = sum_{n<=x} lambda(n) chi_d(n) for d = -4 and d = -3
// (Shanks' sums; lambda = Liouville, chi_d = Kronecker symbol (d/.)). Parallel segmented sieve for Omega(n) mod 2.
// Prints, per d: A_d(N), the minimum of A_d over x in [1,N] and where, the minimum of A_d(x)/sqrt(x) over chunk
// minima (x >= 10^4), and the number of chunks containing a value <= 0 beyond x = 10^4.
// Build: gcc -O3 -march=native -fopenmp -o scan_shanks scan_shanks.c -lm
// Run:   OMP_NUM_THREADS=4 ./scan_shanks N
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
int main(int argc,char**argv){
  uint64_t N=strtoull(argv[1],0,10), CH=1ull<<22, nch=(N+CH-1)/CH;
  uint32_t sq=(uint32_t)sqrt((double)N)+2; char*comp=calloc(sq+1,1); uint32_t*pr=malloc(4*(sq+1)); int np=0;
  for(uint32_t i=2;i<=sq;i++) if(!comp[i]){pr[np++]=i; for(uint64_t j=(uint64_t)i*i;j<=sq;j+=i) comp[j]=1;}
  static const int c4[4]={0,1,0,-1}, c3[3]={0,1,-1};
  int64_t *tot=malloc(16*nch),*mn=malloc(16*nch); uint64_t *amn=malloc(16*nch);
  #pragma omp parallel
  { uint64_t*part=malloc(CH*8); uint8_t*om=malloc(CH);
    #pragma omp for schedule(dynamic,1)
    for(uint64_t c=0;c<nch;c++){
      uint64_t L=c*CH+1,R=L+CH-1; if(R>N)R=N; uint64_t len=R-L+1;
      for(uint64_t i=0;i<len;i++){part[i]=1;om[i]=0;}
      for(int t=0;t<np;t++){ uint64_t p=pr[t]; if(p*p>R)break;
        for(uint64_t pk=p;pk<=R;pk*=p){ for(uint64_t v=((L+pk-1)/pk)*pk;v<=R;v+=pk){om[v-L]^=1; part[v-L]*=p;} if(pk>R/p)break; } }
      int64_t e4=0,e3=0,m4=INT64_MAX,m3=INT64_MAX; uint64_t a4=0,a3=0;
      for(uint64_t i=0;i<len;i++){ uint64_t n=L+i; int lam=((om[i]^(part[i]!=n))&1)?-1:1;
        e4+=lam*c4[n&3]; e3+=lam*c3[n%3];
        if(e4<m4){m4=e4;a4=n;} if(e3<m3){m3=e3;a3=n;} }
      tot[2*c]=e4; tot[2*c+1]=e3; mn[2*c]=m4; mn[2*c+1]=m3; amn[2*c]=a4; amn[2*c+1]=a3;
    } }
  const char*nm[2]={"-4","-3"};
  for(int k=0;k<2;k++){ int64_t S=0,gm=INT64_MAX; uint64_t ag=0; double nmin=1e300; uint64_t an=0; long bad=0;
    for(uint64_t c=0;c<nch;c++){ uint64_t L=c*CH+1,R=L+CH-1; if(R>N)R=N; int64_t lo=S+mn[2*c+k];
      if(lo<gm){gm=lo;ag=amn[2*c+k];}
      if(amn[2*c+k]>=10000){ double v=lo/sqrt((double)amn[2*c+k]); if(v<nmin){nmin=v;an=amn[2*c+k];} if(lo<=0) bad++; }
      S+=tot[2*c+k]; }
    printf("d=%s N=%llu A(N)=%lld min A=%lld at %llu ; min over chunks of (chunk min)/sqrt(x) for x>=1e4: %.5f at %llu ; chunks with a value <=0 beyond 1e4: %ld\n",
      nm[k],(unsigned long long)N,(long long)S,(long long)gm,(unsigned long long)ag,nmin,(unsigned long long)an,bad); }
  return 0; }

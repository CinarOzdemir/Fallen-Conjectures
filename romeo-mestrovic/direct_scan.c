// Direct scan from the definition S_k(n) = 1^k + ... + (n-1)^k, all n <= N (no Bernoulli numbers, no criterion).
// Reports odd n >= 3 with:  (A) n^3 | S_{n-2}(n)   [Conj 12]   (B) n^4 | S_{n-2}(n)  [Conj 13]
//   (C) n = 3 mod 4 and n^3 | S_{(n-1)/2}(n)  [Conj 15]   (D) n = 1 mod 4 and n^3 | S_{(n-1)/2}(n)  [Conj 16]
//   (E) n = 1 mod 4 and n^2 | S_{(n-1)/2}(n)  [paper's remark: only composite <16000 is 3737]
// usage: direct_scan N     (uses 4 OpenMP threads; arithmetic mod n^4 < 2^64 needs n < 65536)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
static uint64_t pw(uint64_t b,uint64_t e,uint64_t M){uint64_t r=1%M;b%=M;while(e){if(e&1)r=(u128)r*b%M;b=(u128)b*b%M;e>>=1;}return r;}
int main(int argc,char**argv){
  long N=atol(argv[1]); omp_set_num_threads(4);
  #pragma omp parallel for schedule(dynamic,16)
  for(long n=3;n<=N;n+=2){
    uint64_t M4=(uint64_t)n*n*n*n, M3=(uint64_t)n*n*n, M2=(uint64_t)n*n;
    uint64_t s1=0,s2=0; uint64_t k2=(n-1)/2;
    for(uint64_t i=1;i<(uint64_t)n;i++){ s1+=pw(i,n-2,M4); if(s1>=M4) s1-=M4; s2+=pw(i,k2,M3); if(s2>=M3) s2-=M3; }
    char buf[200]; buf[0]=0; int any=0;
    if(s1%M3==0){ any=1; }
    if(any || (s2==0) || (n%4==1 && s2%M2==0)){
      #pragma omp critical
      printf("n=%ld A=%d B=%d C=%d D=%d E=%d\n",n,(int)(s1%M3==0),(int)(s1==0),(int)(n%4==3&&s2==0),(int)(n%4==1&&s2==0),(int)(n%4==1&&s2%M2==0));
    }
  }
}

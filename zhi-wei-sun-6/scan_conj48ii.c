/* scan_conj48ii.c -- exhaustive test of Sun, arXiv:1309.1679, Conjecture 4.8(ii):
   for every integer m > 2 there is a positive integer n < 2m with (m+n) | phi(m)*sigma(n).
   (Equivalently OEIS A248030: a(m) = least n with (n+m) | sigma(n)*phi(m); claim a(m) < 2m for m > 2.)
   For each m in [3, M] the program finds the least n >= 1 with (m+n) | phi(m)*sigma(n), searching up to
   n <= 3m, and prints every m whose least n is >= 2m (a counterexample), with that least n (or ">3m").
   It also prints each new record of (least n)/m.  phi and sigma come from simple sieves up to 3M.
   Exact 64-bit arithmetic: phi(m) < 2^32, sigma(n) < 2^32 for n <= 3M <= 3e8, residues < 2^32.
   usage: gcc -O3 -march=native -fopenmp scan_conj48ii.c -o scan_conj48ii
          OMP_NUM_THREADS=4 ./scan_conj48ii M
*/
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned long long u64;
int main(int argc,char**argv){
  long long M=atoll(argv[1]); long long L=3*M+3;
  uint32_t *sg=malloc(4*(L+1)), *ph=malloc(4*(M+1));
  for(long long i=0;i<=L;i++) sg[i]=0;
  for(long long d=1;d<=L;d++) for(long long k=d;k<=L;k+=d) sg[k]+=(uint32_t)d;
  for(long long i=0;i<=M;i++) ph[i]=(uint32_t)i;
  for(long long p=2;p<=M;p++) if(ph[p]==p) for(long long k=p;k<=M;k+=p) ph[k]-=ph[k]/p;
  long long *best=malloc(8*(M+1));
  #pragma omp parallel for schedule(dynamic,1024)
  for(long long m=3;m<=M;m++){
    u64 f=ph[m]; long long n;
    for(n=1;n<=3*m;n++){ u64 d=(u64)(m+n); if( (f%d)*((u64)sg[n]%d)%d==0 ) break; }
    best[m]=n;  /* n = 3m+1 means none found up to 3m */
  }
  double rec=0; long long cnt=0;
  for(long long m=3;m<=M;m++){
    double r=(double)best[m]/m;
    if(best[m]>=2*m){ cnt++; if(best[m]>3*m) printf("COUNTEREXAMPLE m=%lld least n > 3m\n",m);
      else printf("COUNTEREXAMPLE m=%lld least n=%lld (2m=%lld)\n",m,best[m],2*m); }
    if(r>rec){ rec=r; printf("record m=%lld least n=%lld ratio=%.6f\n",m,best[m],r); }
  }
  printf("done M=%lld counterexamples=%lld\n",M,cnt);
  return 0;
}

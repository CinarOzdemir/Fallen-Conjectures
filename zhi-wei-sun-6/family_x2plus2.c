/* family_x2plus2.c -- least good n for the primes m = x^2 + 2 (the only primes m for which n = m-2 fails,
   since sigma(m-2) is odd exactly when m-2 is a square or twice a square).  Prints every such m <= P whose
   least n with (m+n) | (m-1)*sigma(n) exceeds 0.9m, and the largest ratio.  Trial-division primality, sigma sieve to 2P.
   usage: gcc -O2 family_x2plus2.c -o family_x2plus2 ; ./family_x2plus2 50000000
   (variable names: p = Sun's m, m = Sun's n) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned long long u64;
int isprime(u64 n){ if(n<2) return 0; for(u64 d=2; d*d<=n; d++) if(n%d==0) return 0; return 1; }
int main(int argc,char**argv){
  u64 P=strtoull(argv[1],0,10); u64 L=2*P+10;
  uint32_t *sg=malloc(4*(L+1));
  for(u64 i=0;i<=L;i++) sg[i]=0;
  for(u64 d=1;d<=L;d++) for(u64 k=d;k<=L;k+=d) sg[k]+=(uint32_t)d;
  double rmax=0;
  for(u64 x=1; x*x+2<=P; x+=2){ u64 p=x*x+2; if(!isprime(p)) continue;
    u64 ph=p-1, m;
    for(m=1;m<=L-p;m++){ u64 d=m+p; if( ((u64)sg[m]%d)*(ph%d)%d==0 ) break; }
    double r=(double)m/p; if(r>rmax) rmax=r;
    if(r>0.9) printf("x=%llu p=%llu a=%llu ratio=%.5f\n",x,p,m,r);
  }
  printf("done P=%llu maxratio=%.5f\n",P,rmax);
}

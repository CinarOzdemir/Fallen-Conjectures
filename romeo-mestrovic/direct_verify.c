// Fully direct check from the definition: S_k(n) = sum_{i=1}^{n-1} i^k  reduced mod q = p^e for each given prime p,
// where e <= 4 is the largest exponent with p^e < 2^62 (so e = 4 for p < 46341, e = 3 for p < 1664510).
// Montgomery arithmetic (q odd, q < 2^62), 4 OpenMP threads, i^k by square-and-multiply for every i.
// usage: direct_verify n k p1 [p2 ...]     prints S_k(n) mod p^e and the resulting v_p (capped at e)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
static uint64_t Q, QINV, R2;   // QINV = -Q^{-1} mod 2^64
static inline uint64_t redc(u128 T){ uint64_t m=(uint64_t)T*QINV; u128 t=(T+(u128)m*Q)>>64; return t>=Q? t-Q : t; }
static inline uint64_t mul(uint64_t a,uint64_t b){ return redc((u128)a*b); }
int main(int argc,char**argv){
  uint64_t n=strtoull(argv[1],0,10), k=strtoull(argv[2],0,10);
  omp_set_num_threads(4);
  for(int a=3;a<argc;a++){
    uint64_t p=strtoull(argv[a],0,10); int e=0; Q=1; while(e<4 && (u128)Q*p < ((u128)1<<62)){ Q*=p; e++; }
    uint64_t inv=1; for(int i=0;i<7;i++) inv*=2-Q*inv;  QINV=-inv;
    R2=(uint64_t)(((u128)1<<64)%Q); R2=(uint64_t)((u128)R2*R2%Q); // R^2 mod Q
    uint64_t one=redc(R2); // R mod Q
    uint64_t total=0;
    #pragma omp parallel
    {
      uint64_t loc=0;
      #pragma omp for schedule(static,1<<16)
      for(uint64_t i=1;i<n;i++){
        uint64_t b=mul(i%Q,R2), r=one, e=k;
        while(e){ if(e&1) r=mul(r,b); b=mul(b,b); e>>=1; }
        loc+=r; if(loc>=Q) loc-=Q;
      }
      #pragma omp critical
      { total+=loc; if(total>=Q) total-=Q; }
    }
    uint64_t s=redc(total); // out of Montgomery form
    int v=0; uint64_t t=s; if(t==0) v=e; else while(t%p==0){t/=p;v++;}
    printf("p=%llu  S_k(n) mod p^%d = %llu   v_p %s %d\n",(unsigned long long)p,e,(unsigned long long)s, v<e?"=":">=", v);
    fflush(stdout);
  }
}

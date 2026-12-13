// Full factorisation of gcd{C(n,k): b<k<p^e, gcd(k,n)=1} for n=4782975, all primes q<=n, by Legendre's formula.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static long vf(long m,long q){long s=0; for(long qq=q;qq<=m;qq*=q) s+=m/qq; return s;}
static long g(long a,long b){while(b){long t=a%b;a=b;b=t;}return a;}
int main(){ long n=4782975, pe=4782971, b=n-pe;
  char *comp=calloc(n+1,1);
  for(long i=2;i*i<=n;i++) if(!comp[i]) for(long j=i*i;j<=n;j+=i) comp[j]=1;
  for(long q=2;q<=n;q++){ if(comp[q]) continue;
    long vn=vf(n,q), mn=1L<<40;
    for(long k=b+1;k<pe;k++){ if(g(k,n)!=1) continue; long v=vn-vf(k,q)-vf(n-k,q); if(v<mn) mn=v; if(mn==0) break; }
    if(mn>0) printf("prime %ld divides gcd B1(n) with exponent %ld\n",q,mn);
  }
}

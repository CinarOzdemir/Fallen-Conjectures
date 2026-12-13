// Conjecture 5.2 (Chung, arXiv:2612.11603): odd n>2 not prime power => gcd B1(n) = n*p.
// Reduction (paper Lemma 3.1, Lemma 3.3, Prop 4.2(ii)): need, for each prime q|n,
// some k in (b, p^e) with gcd(k,n)=1 and v_q(C(n-1,k-1)) == (q==p ? 1 : 0).
// Compile: gcc -O2 -o c52 c52.c      Run: ./c52 100000000
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint32_t u32;
static int borrows(u32 a,u32 c,u32 q){ // number of borrows computing a-c in base q (a>=c)
  int br=0,cnt=0; while(a||c){ int da=a%q, dc=c%q+br; if(da<dc){cnt++;br=1;}else br=0; a/=q;c/=q;} return cnt;}
static u32 gcd(u32 a,u32 b){while(b){u32 t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  u32 N=atol(argv[1]); u32 *spf=calloc(N+1,4);
  for(u32 i=2;i<=N;i++) if(!spf[i]){ for(uint64_t j=i;j<=N;j+=i) if(!spf[j]) spf[j]=i; }
  u32 pe=2,p=2; long fails=0, tested=0;
  for(u32 n=3;n<=N;n++){
    u32 m=n,s=spf[n]; while(m%s==0) m/=s;
    if(m==1){pe=n;p=s;continue;}            // prime power: update, skip
    if(!(n&1)) continue;
    if(n==6) continue;
    tested++;
    u32 b=n-pe; u32 x=n;
    while(x>1){ u32 q=spf[x]; while(x%q==0) x/=q;
      int need=(q==p); int ok=0;
      for(u32 k=b+1;k<pe;k++){ if(k%q==0) continue; if(gcd(k,n)!=1) continue;
        if(borrows(n-1,k-1,q)==need){ok=1;break;} }
      if(!ok){ fails++; printf("FAIL n=%u = %u^? + %u (p=%u) prime q=%u\n",n,p,b,p,q); fflush(stdout);} }
  }
  printf("checked odd non-prime-power n<=%u: %ld values, %ld failures\n",N,tested,fails);
}

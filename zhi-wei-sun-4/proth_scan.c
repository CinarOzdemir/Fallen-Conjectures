// Proth primes in increasing order up to 2^B; tests all three claims of Sun's Conj 2.5(ii) (arXiv:1208.2683):
//  (a) Pr(n+1) < Pr(n)^{1+1/n} unless n=2,4,5       [R_n = n log(Pr(n+1)/Pr(n))/log Pr(n) >= 1 is a failure]
//  (b) PR(n) < n Pr(n)/3 for n > 50, PR(n)=sum_{k<=n} Pr(k)   [exact integer test 3*PR(n) < n*Pr(n)]
//  (c) b_n = PR(n+1)^{1/(n+1)}/PR(n)^{1/n} strictly increasing for n >= 34   [quad precision; reports b_{n+1} <= b_n]
// compile: gcc -O3 -march=native -fopenmp proth_scan.c -o proth_scan -lm -lquadmath
// usage:   ./proth_scan B maxprint   (scans all Proth numbers below 2^B; prints at most maxprint failures per claim;
//          per-range progress goes to stderr).  Primality: Miller-Rabin with the 12 prime bases 2..37 (deterministic below 3.3e24).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <quadmath.h>
#include <omp.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 mulmod(u64 a,u64 b,u64 m){return (u128)a*b%m;}
static u64 powmod(u64 a,u64 e,u64 m){u64 r=1;a%=m;while(e){if(e&1)r=mulmod(r,a,m);a=mulmod(a,a,m);e>>=1;}return r;}
static int isprime(u64 n){ if(n<2)return 0; static const u64 sp[]={2,3,5,7,11,13,17,19,23,29,31,37};
 for(int i=0;i<12;i++){ if(n%sp[i]==0) return n==sp[i]; }
 u64 d=n-1; int s=0; while(!(d&1)){d>>=1;s++;}
 for(int i=0;i<12;i++){ u64 a=sp[i]; u64 x=powmod(a,d,n); if(x==1||x==n-1) continue; int ok=0; for(int r=1;r<s;r++){x=mulmod(x,x,n); if(x==n-1){ok=1;break;}} if(!ok) return 0; }
 return 1; }
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y;}
static void p128(u128 v,char*s){ char t[64]; int i=0; if(!v){strcpy(s,"0");return;} while(v){t[i++]='0'+(int)(v%10);v/=10;} for(int j=0;j<i;j++)s[j]=t[i-1-j]; s[i]=0; }
int main(int argc,char**argv){ int B=atoi(argv[1]); long maxp=atol(argv[2]);
 u64 n=0, prev=0; u128 S=0; long fa=0,fb=0,fc=0;
 __float128 h0=0,h1=0,b0=0; int haveb=0; // h(n)=log(PR(n))/n ; b_n = h(n+1)-h(n) (log of ratio)
 for(int t=1;t<B;t++){
   u64 lo=1ULL<<t, hi=(1ULL<<(t+1));
   size_t cap=0; for(int m=1;m<=t;m++){ u64 k0=((lo-1)+(1ULL<<m)-1)>>m, k1=(hi-2)>>m; if(k1>=(1ULL<<m)) k1=(1ULL<<m)-1; if(k0>k1) continue; cap+=(k1-k0)/2+2; }
   u64*a=malloc(sizeof(u64)*(cap+1)); size_t cnt=0;
   for(int m=1;m<=t;m++){ u64 k0=((lo-1)+(1ULL<<m)-1)>>m, k1=(hi-2)>>m; if(k1>=(1ULL<<m)) k1=(1ULL<<m)-1; if(k0>k1) continue;
      if(!(k0&1)) k0++; for(u64 k=k0;k<=k1;k+=2){ u64 N=(k<<m)+1; if(N>=lo && N<hi) a[cnt++]=N; } }
   qsort(a,cnt,sizeof(u64),cmp);
   char*f=malloc(cnt+1);
   #pragma omp parallel for num_threads(4) schedule(dynamic,4096)
   for(size_t i=0;i<cnt;i++) f[i]=isprime(a[i]);
   for(size_t i=0;i<cnt;i++) if(f[i]){ u64 N=a[i];
      // (a) uses n = index of prev
      if(n>=1){ double R=(double)n*(log((double)N)-log((double)prev))/log((double)prev);
        if(R>=1){ fa++; if(fa<=maxp) printf("(a) FAIL n=%llu Pr(n)=%llu Pr(n+1)=%llu R=%.6f\n",n,prev,N,R); } }
      n++; prev=N; S+=N;
      // (b) at index n
      if(n>50){ u128 lhs=3*S, rhs=(u128)n*N; if(!(lhs<rhs)){ fb++; if(fb<=maxp){ char s1[64],s2[64]; p128(lhs,s1); p128(rhs,s2); printf("(b) FAIL n=%llu Pr(n)=%llu 3PR(n)=%s nPr(n)=%s ratio=%.6f\n",n,N,s1,s2,(double)lhs/(double)rhs);} } }
      // (c)
      __float128 h=logq((__float128)S)/(__float128)n;
      if(n>=2){ __float128 b=h-h1; // b_{n-1} = h(n)-h(n-1)
         if(haveb && n-2>=34 && !(b>b0)){ fc++; if(fc<=maxp) printf("(c) FAIL b_%llu <= b_%llu (n=%llu, Pr=%llu) diff=%.3e\n",n-1,n-2,n,N,(double)(b-b0)); }
         b0=b; haveb=1; }
      h1=h;
   }
   free(a); free(f);
   fprintf(stderr,"t=%d count=%llu fa=%ld fb=%ld fc=%ld\n",t,n,fa,fb,fc);
 }
 printf("done B=%d count=%llu failures: (a) %ld (b) %ld (c) %ld\n",B,n,fa,fb,fc);
}

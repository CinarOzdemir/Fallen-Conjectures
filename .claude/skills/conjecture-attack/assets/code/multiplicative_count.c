// Skeleton: count n <= x EXACTLY by the state of a completely multiplicative map, in about x^(3/4) time.
//
// As shipped: state(n) = (Omega(n) mod M, n mod M); prints #{n <= x : M | n - Omega(n)} (Sun's Conjecture 1.2).
// It works for any map f from the positive integers to a finite commutative monoid that is
// completely multiplicative (f(ab) = f(a) f(b)) and where f(p) depends only on p mod M:
//   1. Lucy-Hedgehog sieve: for every v in {floor(x/k)}, count primes <= v in each residue class mod M.
//      (The recurrence works class by class because multiplying by p permutes residue classes.)
//   2. min_25-style recursion F(v, k): sum of f(n) over 2 <= n <= v whose least prime factor is >= p_k,
//      returned as a vector indexed by monoid state.
// To adapt: change the state encoding (index t*M + r), the shift applied in F for f(p^e),
// and the final selection of states. Keep vectors small: cost grows with the number of states.
//
// Validate against brute force before trusting it: totals must equal x, and counts must match an
// exhaustive sieve at several x (1e8, 1e10 and an odd-looking x). This file once overflowed in
// `pe*p <= v` for x > 4.4e12; it now tests `pe <= v/p`. Re-check every product of two
// numbers near sqrt(x) or near x for 64-bit overflow when you change it.
//
// Build: gcc -O2 -o mcount multiplicative_count.c -lm      Run: ./mcount X M
// Exact count of n<=x with m | n - Omega(n), via a Lucy-Hedgehog prime count by residue class
// and a min_25-style recursion over the completely multiplicative map n -> (Omega(n) mod m, n mod m).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef long long ll;
static ll X; static int M, MM; static ll SQ; static int nv;
static ll *vals; static ll *S;     // S[idx*M + r] = #primes <= vals[idx] that are = r (mod M)
static int *lo, *hi; static int *pr; static int np;
static inline int id(ll v){ return v<=SQ ? lo[v] : hi[X/v]; }
static ll isqrt(ll n){ ll r=(ll)sqrtl((long double)n); while(r*r>n) r--; while((r+1)*(r+1)<=n) r++; return r; }
// F(v,k): vector acc += sum of e_{(Omega mod M, n mod M)} over 2<=n<=v with lpf(n) >= pr[k]
static void F(ll v, int k, ll *acc){
  if(k<np && pr[k]>v) return;
  // primes in [pr[k], v]  (if k>=np, all primes > pr[np-1] up to v, i.e. above sqrt(X))
  ll pk = (k<np)? pr[k] : (ll)pr[np-1]+1;
  int iv=id(v), ip=id(pk-1);
  for(int r=0;r<M;r++){ ll c=S[(ll)iv*M+r]-S[(ll)ip*M+r]; if(c) acc[1*M+r]+=c; }
  ll *sub = NULL;
  for(int i=k;i<np && (ll)pr[i]*pr[i]<=v;i++){
    ll p=pr[i]; ll pe=p; int e=1; int pm=(int)(p%M);  int pem=pm;
    if(!sub) sub=malloc(sizeof(ll)*MM);
    while(pe<=v/p){
      memset(sub,0,sizeof(ll)*MM);
      F(v/pe, i+1, sub);
      for(int t=0;t<M;t++) for(int r=0;r<M;r++){ ll c=sub[t*M+r]; if(c) acc[((t+e)%M)*M + (int)(((ll)r*pem)%M)]+=c; }
      int pem2=(int)(((ll)pem*pm)%M);
      acc[((e+1)%M)*M + pem2] += 1;     // n = p^(e+1)
      pe*=p; e++; pem=pem2;
    }
  }
  free(sub);
}
int main(int argc,char**argv){
  X=atoll(argv[1]); M=atoi(argv[2]); MM=M*M; SQ=isqrt(X);
  // primes up to SQ
  char*c=calloc(SQ+2,1); pr=malloc(sizeof(int)*(SQ+2)); np=0;
  for(ll i=2;i<=SQ;i++) if(!c[i]){pr[np++]=(int)i; for(ll j=i*i;j<=SQ;j+=i) c[j]=1;}
  free(c);
  // value set
  nv=0; vals=malloc(sizeof(ll)*(2*SQ+3)); lo=malloc(sizeof(int)*(SQ+2)); hi=malloc(sizeof(int)*(SQ+2));
  for(ll i=1;i<=SQ;i++){ ll v=X/i; vals[nv]=v; hi[i]=nv; nv++; }
  for(ll v=X/SQ-1; v>=1; v--){ vals[nv]=v; lo[v]=nv; nv++; }
  // when X/SQ == SQ, value SQ is in hi part; set lo for v in hi part with v<=SQ
  for(ll i=1;i<=SQ;i++){ ll v=X/i; if(v<=SQ) lo[v]=hi[i]; }
  lo[0]=-1;
  S=malloc(sizeof(ll)*(ll)nv*M);
  for(int i=0;i<nv;i++){ ll v=vals[i]; for(int r=0;r<M;r++){ // count n in [2,v] with n%M==r
      ll cnt = (v>=r ? (v - r)/M + 1 : 0) - (r<=1 && 1>=r ? 0:0);
      // subtract n=0 (not in range) and n=1
      if(r==0) cnt -= 1;          // n=0 counted
      if(r==1%M) cnt -= 1;        // n=1
      if(M==1) cnt = v-1;
      S[(ll)i*M+r]=cnt; } }
  ll *tmp=malloc(sizeof(ll)*M);
  for(int t=0;t<np;t++){ ll p=pr[t]; ll p2=p*p; if(p2>X) break; int pm=(int)(p%M); int ip=id(p-1);
    for(int i=0;i<nv && vals[i]>=p2;i++){
      int iq=id(vals[i]/p);
      for(int s=0;s<M;s++){ ll d=S[(ll)iq*M+s]-S[(ll)ip*M+s]; tmp[s]=d; }
      for(int s=0;s<M;s++){ int r=(int)(((ll)s*pm)%M); S[(ll)i*M+r]-=tmp[s]; }
    } }
  ll *acc=calloc(MM,sizeof(ll));
  acc[0*M + 1%M] += 1; // n = 1
  F(X,0,acc);
  ll hits=0, tot=0; for(int t=0;t<M;t++) for(int r=0;r<M;r++){ tot+=acc[t*M+r]; if(((r-t)%M+M)%M==0) hits+=acc[t*M+r]; }
  // D = hits - X/M ; print exactly as fraction: M*hits - X over M
  printf("x=%lld m=%d count=%lld total=%lld  m*count-x=%lld  D=%.6f\n", X, M, hits, tot, M*hits - X, (double)hits - (double)X/M);
  return 0;
}

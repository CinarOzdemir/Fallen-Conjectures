// sublinear_twisted.c: exact S_d(x) = sum_{n<=x} (-1)^(n-Omega(n)) (d/n) at a single x, in about x^(3/4) time.
//
// Independent of the sieve programs: it counts n <= x by the state (Omega(n) mod M, n mod M) with
// M = lcm(2, |d|), using a Lucy-Hedgehog prime count per residue class and a min_25-style recursion
// over this completely multiplicative map (adapted from the conjecture-attack skill's
// multiplicative_count.c, which was validated for Sun's Conjecture 1.2). Then
//     S_d(x) = sum over states (t, r) of count(t, r) * (-1)^(r - t) * (d/r),
// which is valid because M is even (so r mod 2 = n mod 2 and t mod 2 = Omega(n) mod 2) and |d| divides M.
// Invariant check: the counts must add up to x.
//
// Build: gcc -O2 -o sublinear_twisted sublinear_twisted.c -lm
// Run:   ./sublinear_twisted X d          (prints S_d(X) and the total, which must equal X)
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
static int kronecker(long a, long n){   // Kronecker symbol (a/n), n >= 1
  int r = 1;
  while (n % 2 == 0) { n /= 2; if (a % 2 == 0) return 0; long m = ((a % 8) + 8) % 8; if (m == 3 || m == 5) r = -r; }
  a %= n; if (a < 0) a += n;
  while (a) {
    while (a % 2 == 0) { a /= 2; long m = n % 8; if (m == 3 || m == 5) r = -r; }
    long t = a; a = n; n = t;
    if (a % 4 == 3 && n % 4 == 3) r = -r;
    a %= n;
  }
  return n == 1 ? r : 0;
}
int main(int argc,char**argv){
  int dd=atoi(argv[2]); int q=dd<0?-dd:dd;
  X=atoll(argv[1]); M = (q%2==0)? q : 2*q; MM=M*M; SQ=isqrt(X);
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
  ll Sd=0, tot=0;
  for(int t=0;t<M;t++) for(int r=0;r<M;r++){ ll c=acc[t*M+r]; tot+=c; if(!c) continue;
    int chi = kronecker(dd, r==0 ? M : r);      // (d/n) depends only on n mod |d|, and |d| divides M
    int sg = ((r - t) % 2 == 0) ? 1 : -1;       // (-1)^(n - Omega(n)), M even
    Sd += c * sg * chi; }
  printf("x=%lld d=%d M=%d S_d(x)=%lld total=%lld %s\n", X, dd, M, Sd, tot, tot==X ? "(total ok)" : "(TOTAL MISMATCH)");
  return 0;
}

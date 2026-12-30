// sublinear_mod5.c: exact L(x;5,S) = sum_{n<=x} lambda(n;5,S) at a single x, in about x^(3/4) time, with no sieve
// over [1,x]. lambda(n;5,S) is completely multiplicative with lambda(p) = -1 if p mod 5 is in S, else +1.
// Method: Lucy-Hedgehog counts pi(v;5,r) for all v = floor(x/k), then the min_25 recursion
//   G(v,k) = sum_{2<=n<=v, lpf(n)>=p_k} f(n) = [sum of f(p) over primes p_k<=p<=v]
//            + sum_{i>=k, p_i^2<=v} sum_{e>=1, p_i^(e+1)<=v} ( f(p_i)^e G(v/p_i^e, i+1) + f(p_i)^(e+1) ).
// L(x) = 1 + G(x,0). Also prints pi(x) (sum of the residue counts) as a sanity value.
// Build: gcc -O2 -o sublinear_mod5 sublinear_mod5.c -lm
// Run:   ./sublinear_mod5 MASK x1 [x2 ...]      (MASK: bit r set if r in S; S={1,3} -> 10)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef long long ll;
static ll X, SQ; static int nv; static ll *vals; static ll *C; // C[idx*5+r] = #primes <= vals[idx] that are = r mod 5
static int *lo,*hi; static int *pr; static int np; static int g[5];
static inline int id(ll v){ return v<=SQ? lo[v] : hi[X/v]; }
static ll isqrt_(ll n){ ll r=(ll)sqrtl((long double)n); while(r*r>n) r--; while((r+1)*(r+1)<=n) r++; return r; }
static ll primesum(int iv,int ip){ ll s=0; for(int r=0;r<5;r++) s+= (ll)g[r]*(C[(ll)iv*5+r]-C[(ll)ip*5+r]); return s; }
static ll G(ll v,int k){
  ll pk = (k<np)? pr[k] : (ll)pr[np-1]+1;
  if(pk>v) return 0;
  ll res = primesum(id(v), id(pk-1));
  for(int i=k;i<np && (ll)pr[i]*pr[i]<=v;i++){
    ll p=pr[i]; int fp=g[p%5]; ll pe=p; int fe=fp;
    while(pe<=v/p){ res += fe*G(v/pe,i+1) + fe*fp; pe*=p; fe*=fp; }
  }
  return res;
}
int main(int argc,char**argv){
  int MASK=atoi(argv[1]); for(int r=0;r<5;r++) g[r]=((MASK>>r)&1)?-1:1;
  for(int a=2;a<argc;a++){
    X=atoll(argv[a]); SQ=isqrt_(X);
    nv=0; vals=malloc(sizeof(ll)*(2*SQ+10)); lo=calloc(SQ+2,sizeof(int)); hi=calloc(SQ+2,sizeof(int));
    for(ll k=1;k<=X;){ ll v=X/k; vals[nv]=v; if(v<=SQ) lo[v]=nv; else hi[X/v]=nv; nv++; k=X/v+1; }
    C=malloc(sizeof(ll)*5*nv);
    for(int j=0;j<nv;j++){ ll v=vals[j]; // count of 2..v in each residue class mod 5
      C[(ll)j*5+0]=v/5; C[(ll)j*5+1]=(v>=1)?(v-1)/5:0; for(int r=2;r<5;r++) C[(ll)j*5+r]=(v>=r)?(v-r)/5+1:0; }
    np=0; pr=malloc(sizeof(int)*(SQ+2));
    for(ll p=2;p<=SQ;p++){
      int ip=id(p), ip1=id(p-1);
      ll cp=0; for(int r=0;r<5;r++) cp+=C[(ll)ip*5+r]-C[(ll)ip1*5+r];
      if(cp==0) continue; // p composite
      pr[np++]=(int)p; ll p2=p*p; int pm=(int)(p%5);
      for(int j=0;j<nv && vals[j]>=p2;j++){
        int jj=id(vals[j]/p);
        // C_new[v][r] = C[v][r] - (C[v/p][r*pinv] - C[p-1][r*pinv])
        int pinv=1; if(pm) while((pinv*pm)%5!=1) pinv++;
        ll tmp[5]; for(int r=0;r<5;r++){ int s=(r*pinv)%5; tmp[r]=C[(ll)jj*5+s]-C[(ll)ip1*5+s]; }
        if(pm==0){ // p=5: multiples of 5 all land in class 0
          ll t=0; for(int s=0;s<5;s++) t+=C[(ll)jj*5+s]-C[(ll)ip1*5+s]; C[(ll)j*5+0]-=t;
        } else for(int r=0;r<5;r++) C[(ll)j*5+r]-=tmp[r];
      }
    }
    ll pix=0; for(int r=0;r<5;r++) pix+=C[(ll)id(X)*5+r];
    ll Lx = 1 + G(X,0);
    printf("MASK=%d x=%lld L=%lld pi(x)=%lld\n",MASK,X,Lx,pix); fflush(stdout);
    free(vals);free(lo);free(hi);free(C);free(pr);
  }
  return 0; }

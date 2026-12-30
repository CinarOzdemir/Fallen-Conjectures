// Exhaustive scan for m = 3: E(x) = 3*#{n<=x : 3 | n - Omega(n)} - x for every integer x in [1, N].
// Omega via segmented sieve; the single possible prime factor > sqrt(N) is detected with scaled logs.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
int main(int argc,char**argv){
  uint64_t N=strtoull(argv[1],0,10), CH=1ull<<22; uint64_t nch=(N+CH-1)/CH;
  uint32_t sq=(uint32_t)sqrt((double)N)+2; char*isc=calloc(sq+1,1); uint32_t*pr=malloc(4*(sq+1)); uint8_t*lp=malloc(sq+1); int np=0;
  for(uint32_t i=2;i<=sq;i++) if(!isc[i]){pr[np]=i; lp[np]=(uint8_t)floor(4*log2((double)i)); np++; for(uint64_t j=(uint64_t)i*i;j<=sq;j+=i) isc[j]=1;}
  int64_t *tot=malloc(8*nch), *mn=malloc(8*nch); uint64_t *amn=malloc(8*nch);
  #pragma omp parallel
  { uint8_t*lg=malloc(CH); uint8_t*om=malloc(CH);
    #pragma omp for schedule(dynamic,1)
    for(uint64_t c=0;c<nch;c++){ uint64_t L=c*CH+1,R=L+CH-1; if(R>N)R=N; uint64_t len=R-L+1;
      for(uint64_t i=0;i<len;i++){lg[i]=0;om[i]=0;}
      for(int t=0;t<np;t++){uint64_t p=pr[t]; if(p*p>R)break; uint8_t l=lp[t];
        for(uint64_t pk=p;pk<=R;pk*=p){uint64_t s=((L+pk-1)/pk)*pk; for(uint64_t v=s;v<=R;v+=pk){uint64_t i=v-L;om[i]++;lg[i]+=l;} if(pk>R/p)break;}}
      // n has a prime factor q > sqrt(R) (at most one) iff the logged part is short of log2(n) by >= ~log2(sqrt(R)) bits.
      // Scaled logs underestimate by < 4*Omega/4 = Omega bits-units; threshold: 4*log2(n) - lg > 4*10 (q >= 2^10 always here for n >= 2^20).
      int64_t e=0,m=INT64_MAX; uint64_t am=0; int rr=(int)(L%3);
      double lg0 = 4*log2((double)L);
      for(uint64_t i=0;i<len;i++){ uint64_t n=L+i; int big;
        if(n < (1u<<20)) { // exact for small n: recompute directly
          uint64_t r=n; int o=0; for(int t=0;t<np && (uint64_t)pr[t]*pr[t]<=r;t++){ while(r%pr[t]==0){r/=pr[t];o++;} } if(r>1)o++; big = o - om[i];
        } else { double ln = lg0 + 4*log2(1.0+(double)i/L); big = (ln - lg[i] > 40.0); }
        int o=om[i]+big; e += (((rr-o)%3+3)%3==0)?2:-1; if(++rr==3)rr=0;
        if(n>=62 && e<m){m=e;am=n;} }
      tot[c]=e; mn[c]=m; amn[c]=am; }
  }
  int64_t E=0, gmin=INT64_MAX; uint64_t gam=0; int reported=0;
  for(uint64_t c=0;c<nch;c++){ if(mn[c]!=INT64_MAX && E+mn[c]<gmin){gmin=E+mn[c];gam=amn[c];}
    if(!reported && mn[c]!=INT64_MAX && E+mn[c]<=0){ printf("FIRST_FAIL_CHUNK %llu start=%llu (E before=%lld, chunk min=%lld at x=%llu)\n",(unsigned long long)c,(unsigned long long)(c*CH+1),(long long)E,(long long)(E+mn[c]),(unsigned long long)amn[c]); reported=1; }
    E+=tot[c];
    if((c+1)%23842==0 || c==nch-1) printf("x=%llu E=%lld running_min_E(x>=62)=%lld at %llu\n",(unsigned long long)((c+1)*CH>N?N:(c+1)*CH),(long long)E,(long long)gmin,(unsigned long long)gam);
  }
  fflush(stdout); return 0;
}

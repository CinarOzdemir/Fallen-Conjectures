// Given L and E0 = 3*N_3(L-1) - (L-1) (from sublinear_count), walk x = L..R and print the first x
// with E(x) = 3*N_3(x) - x <= 0, plus the minimum of E on [L, R]. Omega(n) by direct trial division
// with a prime table (independent of both other programs' sieving logic).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int main(int argc,char**argv){
  uint64_t L=strtoull(argv[1],0,10), R=strtoull(argv[2],0,10); long long E=atoll(argv[3]);
  uint32_t sq=(uint32_t)sqrt((double)R)+2; char*c=calloc(sq+1,1); uint32_t*pr=malloc(4*(sq+1)); int np=0;
  for(uint32_t i=2;i<=sq;i++) if(!c[i]){pr[np++]=i; for(uint64_t j=(uint64_t)i*i;j<=sq;j+=i) c[j]=1;}
  uint64_t len=R-L+1; uint64_t*rem=malloc(8*len); uint8_t*om=calloc(len,1);
  for(uint64_t i=0;i<len;i++) rem[i]=L+i;
  for(int t=0;t<np;t++){ uint64_t p=pr[t]; for(uint64_t v=((L+p-1)/p)*p; v<=R; v+=p){ uint64_t i=v-L; while(rem[i]%p==0){rem[i]/=p; om[i]++;} } }
  long long mn=E; uint64_t amn=L-1, first=0;
  for(uint64_t i=0;i<len;i++){ uint64_t n=L+i; int o=om[i]+(rem[i]>1); E += ((n%3 + 3 - o%3)%3==0)?2:-1;
    if(E<mn){mn=E;amn=n;} if(!first && E<=0) first=n; }
  printf("E(R)=%lld  min E on [L,R] = %lld at x=%llu  first x with E<=0: %llu\n",E,mn,(unsigned long long)amn,(unsigned long long)first);
  return 0;
}

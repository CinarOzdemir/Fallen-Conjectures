// rescan_mod5.c: sequential exact walk of L(x;5,S) = sum_{n<=x} lambda(n;5,S) for one set S (bitmask over residues
// 0..4 mod 5), from x = 1 to N. Prints the first x >= X0 with L(x) <= 0, the first with L(x) < 0, the number of
// x in [X0, N] with L(x) <= 0, the minimum and where, and L at a few checkpoints.
// Build: gcc -O3 -march=native -o rescan_mod5 rescan_mod5.c -lm
// Run:   ./rescan_mod5 MASK N X0      e.g. MASK=10 for S={1,3}
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int main(int argc,char**argv){
  int MASK=atoi(argv[1]); uint64_t N=strtoull(argv[2],0,10), X0=strtoull(argv[3],0,10), CH=1ull<<22;
  uint32_t sq=(uint32_t)sqrt((double)N)+2; char*comp=calloc(sq+1,1); uint32_t*pr=malloc(4*(sq+1)); int np=0;
  for(uint32_t i=2;i<=sq;i++) if(!comp[i]){pr[np++]=i; for(uint64_t j=(uint64_t)i*i;j<=sq;j+=i) comp[j]=1;}
  uint64_t*part=malloc(CH*8); uint8_t*par=malloc(CH);
  int64_t Lx=0, mn=INT64_MAX; uint64_t amn=0, first0=0, firstneg=0, cnt=0, lastnonpos=0;
  for(uint64_t L=1;L<=N;L+=CH){
    uint64_t R=L+CH-1; if(R>N)R=N; uint64_t len=R-L+1;
    for(uint64_t i=0;i<len;i++){part[i]=1;par[i]=0;}
    for(int t=0;t<np;t++){ uint64_t p=pr[t]; if(p*p>R)break; uint8_t b=(MASK>>(p%5))&1;
      for(uint64_t pk=p;pk<=R;pk*=p){ for(uint64_t v=((L+pk-1)/pk)*pk;v<=R;v+=pk){par[v-L]^=b; part[v-L]*=p;} if(pk>R/p)break; } }
    for(uint64_t i=0;i<len;i++){ uint64_t n=L+i; uint8_t b=par[i]; if(part[i]!=n){ uint64_t q=n/part[i]; b^=(MASK>>(q%5))&1; }
      Lx+= b? -1: 1;
      if(n>=X0){ if(Lx<=0){cnt++; lastnonpos=n; if(!first0) first0=n;} if(Lx<0&&!firstneg) firstneg=n; if(Lx<mn){mn=Lx;amn=n;} }
      if(n==10000000ull||n==100000000ull||n==348980255ull||n==1000000000ull||n==N) printf("L(%llu)=%lld\n",(unsigned long long)n,(long long)Lx);
    }
  }
  printf("MASK=%d N=%llu X0=%llu first x>=X0 with L<=0: %llu ; first with L<0: %llu ; #x in [X0,N] with L<=0: %llu ; last such x: %llu ; min L=%lld at %llu\n",
    MASK,(unsigned long long)N,(unsigned long long)X0,(unsigned long long)first0,(unsigned long long)firstneg,(unsigned long long)cnt,(unsigned long long)lastnonpos,(long long)mn,(unsigned long long)amn);
  return 0; }

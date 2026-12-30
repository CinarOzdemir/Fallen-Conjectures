// scan_mod5.c: exhaustive scan of L(x;5,S) = sum_{n<=x} lambda(n;5,S), lambda(n;5,S) = (-1)^{#prime factors of n
// (with multiplicity) lying in residue classes S mod 5}, for several sets S (Humphries-Shekatkar-Wong).
// Parallel segmented sieve; per chunk of 2^22 records total, min, max (with arg) of the running sum.
// Build: gcc -O3 -march=native -fopenmp -o scan_mod5 scan_mod5.c -lm
// Run:   OMP_NUM_THREADS=4 ./scan_mod5 N [chunkfile]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
#define NS 8
static const char *NAME[NS] = {"{1,3}","{2,4}","{3,4}","{1,2}","{1,4}","{0,1,4}","{2,3}","{0,2,3}"};
static const int MASK[NS] = {(1<<1)|(1<<3),(1<<2)|(1<<4),(1<<3)|(1<<4),(1<<1)|(1<<2),(1<<1)|(1<<4),1|(1<<1)|(1<<4),(1<<2)|(1<<3),1|(1<<2)|(1<<3)};
int main(int argc,char**argv){
  uint64_t N=strtoull(argv[1],0,10), CH=1ull<<22, nch=(N+CH-1)/CH;
  uint32_t sq=(uint32_t)sqrt((double)N)+2;
  char*comp=calloc(sq+1,1); uint32_t*pr=malloc(4*(sq+1)); int np=0;
  for(uint32_t i=2;i<=sq;i++) if(!comp[i]){pr[np++]=i; for(uint64_t j=(uint64_t)i*i;j<=sq;j+=i) comp[j]=1;}
  int8_t sg[NS][32]; for(int k=0;k<NS;k++) for(int m=0;m<32;m++) sg[k][m]=(__builtin_popcount(m&MASK[k])&1)?-1:1;
  int64_t *tot=malloc(8*nch*NS),*mn=malloc(8*nch*NS),*mx=malloc(8*nch*NS); uint64_t *amn=malloc(8*nch*NS),*amx=malloc(8*nch*NS);
  #pragma omp parallel
  { uint64_t*part=malloc(CH*8); uint8_t*ms=malloc(CH);
    #pragma omp for schedule(dynamic,1)
    for(uint64_t c=0;c<nch;c++){
      uint64_t L=c*CH+1,R=L+CH-1; if(R>N)R=N; uint64_t len=R-L+1;
      for(uint64_t i=0;i<len;i++){part[i]=1;ms[i]=0;}
      for(int t=0;t<np;t++){ uint64_t p=pr[t]; if(p*p>R)break; uint8_t b=1u<<(p%5);
        for(uint64_t pk=p;pk<=R;pk*=p){ for(uint64_t v=((L+pk-1)/pk)*pk;v<=R;v+=pk){ms[v-L]^=b; part[v-L]*=p;} if(pk>R/p)break; } }
      int64_t e[NS],m[NS],M[NS]; uint64_t am[NS],aM[NS];
      for(int k=0;k<NS;k++){e[k]=0;m[k]=INT64_MAX;M[k]=INT64_MIN;am[k]=aM[k]=0;}
      for(uint64_t i=0;i<len;i++){ uint64_t n=L+i; uint8_t mk=ms[i]; if(part[i]!=n){ uint64_t q=n/part[i]; mk^=1u<<(q%5);} 
        for(int k=0;k<NS;k++){ e[k]+=sg[k][mk]; if(e[k]<m[k]){m[k]=e[k];am[k]=n;} if(e[k]>M[k]){M[k]=e[k];aM[k]=n;} } }
      for(int k=0;k<NS;k++){tot[c*NS+k]=e[k];mn[c*NS+k]=m[k];mx[c*NS+k]=M[k];amn[c*NS+k]=am[k];amx[c*NS+k]=aM[k];}
    } }
  FILE*fo=argc>2?fopen(argv[2],"w"):NULL;
  int64_t S[NS]={0},gmin[NS],gmax[NS]; uint64_t agmin[NS],agmax[NS],lastnonpos[NS],lastnonneg[NS];
  for(int k=0;k<NS;k++){gmin[k]=INT64_MAX;gmax[k]=INT64_MIN;lastnonpos[k]=0;lastnonneg[k]=0;}
  for(uint64_t c=0;c<nch;c++){ uint64_t L=c*CH+1,R=L+CH-1; if(R>N)R=N;
    for(int k=0;k<NS;k++){ int64_t lo=S[k]+mn[c*NS+k],hi=S[k]+mx[c*NS+k];
      if(lo<gmin[k]){gmin[k]=lo;agmin[k]=amn[c*NS+k];} if(hi>gmax[k]){gmax[k]=hi;agmax[k]=amx[c*NS+k];}
      if(lo<=0) lastnonpos[k]=L; if(hi>=0) lastnonneg[k]=L;
      S[k]+=tot[c*NS+k]; }
    if(fo){fprintf(fo,"%llu",(unsigned long long)R); for(int k=0;k<NS;k++){ fprintf(fo," %lld %lld %lld",(long long)S[k],(long long)(S[k]-tot[c*NS+k]+mn[c*NS+k]),(long long)(S[k]-tot[c*NS+k]+mx[c*NS+k]));} fprintf(fo,"\n");}
  }
  if(fo)fclose(fo);
  printf("N=%llu\n",(unsigned long long)N);
  for(int k=0;k<NS;k++) printf("S=%-8s L(N)=%lld min=%lld at %llu max=%lld at %llu  last chunk with value<=0 starts %llu, with value>=0 starts %llu\n",NAME[k],(long long)S[k],(long long)gmin[k],(unsigned long long)agmin[k],(long long)gmax[k],(unsigned long long)agmax[k],(unsigned long long)lastnonpos[k],(unsigned long long)lastnonneg[k]);
  return 0; }

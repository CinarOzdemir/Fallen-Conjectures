// irregular pairs (p,k): p | B_k, k even, 2<=k<=p-3, for primes 5<=p<=P.
// Method: T_k = sum_{r=1}^{p-1} r^k mod p^2 ; T_k == p*B_k (mod p^2) for even k with (p-1) not dividing k.
// usage: irr_pairs P > irr.txt   (lines: p k1 k2 ...)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
int main(int argc,char**argv){
  long P=atol(argv[1]);
  char *comp=calloc(P+1,1);
  for(long i=2;i*i<=P;i++) if(!comp[i]) for(long j=i*i;j<=P;j+=i) comp[j]=1;
  long np=0; long *pr=malloc(sizeof(long)*P);
  for(long i=5;i<=P;i++) if(!comp[i]) pr[np++]=i;
  char **out=calloc(np,sizeof(char*));
  omp_set_num_threads(4);
  #pragma omp parallel for schedule(dynamic,1)
  for(long t=np-1;t>=0;t--){
    uint64_t p=pr[t], M=p*p, h=(p-1)/2;
    uint64_t *T=calloc(h+1,8);
    for(uint64_t r=1;r<p;r++){
      uint64_t r2=r*r%M, x=r2;
      for(uint64_t j=1;j<=h;j++){ T[j]+=x; if(T[j]>=M) T[j]-=M; x=x*r2%M; }
    }
    char buf[4096]; int len=sprintf(buf,"%lu",p);
    for(uint64_t j=1;2*j<=p-3;j++) if(T[j]==0) len+=sprintf(buf+len," %lu",2*j);
    out[t]=malloc(len+2); sprintf(out[t],"%s\n",buf);
    free(T);
  }
  for(long t=0;t<np;t++) fputs(out[t],stdout);
  return 0;
}

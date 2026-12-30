// Exact counts N_m(x) = #{n<=x : m | n - Omega(n)} at chunk boundaries, plus T1_m(x)=sum e((n-Omega(n))/m).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#define NM 18
static const int MS[NM]={3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20};
int main(int argc,char**argv){
  uint64_t N=strtoull(argv[1],0,10); uint64_t CH=1ull<<22; if(argc>2) CH=strtoull(argv[2],0,10);
  uint64_t nch=(N+CH-1)/CH;
  uint32_t sq=(uint32_t)sqrt((double)N)+2;
  char*isc=calloc(sq+1,1); uint32_t*pr=malloc(sizeof(uint32_t)*(sq+1)); int np=0;
  for(uint32_t i=2;i<=sq;i++) if(!isc[i]){pr[np++]=i; for(uint64_t j=(uint64_t)i*i;j<=sq;j+=i) isc[j]=1;}
  int64_t *cnt=calloc(nch*NM,sizeof(int64_t)); double *re=calloc(nch*NM,sizeof(double)),*im=calloc(nch*NM,sizeof(double));
  double cs[NM][21],sn[NM][21];
  for(int k=0;k<NM;k++) for(int r=0;r<MS[k];r++){cs[k][r]=cos(2*M_PI*r/MS[k]); sn[k][r]=sin(2*M_PI*r/MS[k]);}
  #pragma omp parallel
  {
    uint64_t*rem=malloc(CH*8); uint8_t*om=malloc(CH);
    #pragma omp for schedule(dynamic,1)
    for(uint64_t c=0;c<nch;c++){
      uint64_t L=c*CH+1, R=L+CH-1; if(R>N) R=N; uint64_t len=R-L+1;
      for(uint64_t i=0;i<len;i++){rem[i]=L+i; om[i]=0;}
      for(int t=0;t<np;t++){ uint64_t p=pr[t]; if(p*p>R) break;
        for(uint64_t pk=p; pk<=R; pk*=p){
          uint64_t s=((L+pk-1)/pk)*pk;
          for(uint64_t v=s; v<=R; v+=pk){ uint64_t i=v-L; om[i]++; rem[i]/=p; }
          if(pk>R/p) break;
        }
      }
      for(uint64_t i=0;i<len;i++) if(rem[i]>1) om[i]++;
      for(int k=0;k<NM;k++){ int m=MS[k]; int rr=(int)(L%m); int64_t hit=0; int64_t hist[21]={0};
        for(uint64_t i=0;i<len;i++){ int r=rr-om[i]%m; if(r<0) r+=m; hist[r]++; if(++rr==m) rr=0; }
        hit=hist[0]; double a=0,b=0; for(int r=0;r<m;r++){a+=hist[r]*cs[k][r]; b+=hist[r]*sn[k][r];}
        cnt[c*NM+k]=hit; re[c*NM+k]=a; im[c*NM+k]=b; }
    }
  }
  // prefix and print
  int64_t C[NM]={0}; double A[NM]={0},B[NM]={0};
  for(uint64_t c=0;c<nch;c++){ uint64_t x=(c+1)*CH; if(x>N) x=N;
    printf("%llu",(unsigned long long)x);
    for(int k=0;k<NM;k++){C[k]+=cnt[c*NM+k]; A[k]+=re[c*NM+k]; B[k]+=im[c*NM+k];
      printf(" %.6f %.3f %.3f",(double)C[k]-(double)x/MS[k],A[k],B[k]);}
    printf("\n"); }
  return 0;
}

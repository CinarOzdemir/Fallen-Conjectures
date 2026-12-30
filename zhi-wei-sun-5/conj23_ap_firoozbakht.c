/* ap_firoozbakht.c -- test Sun's Conjecture 2.3 (arXiv:1208.2683): for even q <= QMAX, odd a<q, gcd(a,q)=1,
   p_n(a,q) = n-th prime = a mod q.  Claim: p_{n+1}^{1/(n+1)} < p_n^{1/n} for all n >= 2.
   Failure at n <=> p_{n+1} >= p_n^{1+1/n}  <=> n*log p_{n+1} >= (n+1)*log p_n.
   Two passes of a segmented odd-only sieve up to X: pass 1 counts primes per class per segment;
   pass 2 knows the exact index n of each prime in its class and tests every gap.
   Candidates (gap*n > 0.8*p*log(segment start)) are a rigorous superset of failures; they are tested in long double,
   and printed if ratio gap/allowed > PRINTR (allowed = p_n*(p_n^{1/n}-1)).
   usage: gcc -O3 -march=native -fopenmp conj23_ap_firoozbakht.c -o conj23 -lm
          OMP_NUM_THREADS=4 ./conj23 X [QMAX=44] [PRINTR=0.9]   (decisive run: ./conj23 100000000000 46 0.93)
   Side check of Conjecture 2.3 (a dead end): no failure for q <= 44 below 1e11; q = 46 reproduces Sun's n = 4 exception.
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>
typedef uint64_t u64;
#define W (1u<<24)
static int QMAX=44; static double PRINTR=0.9;
static int nq, qs[64], cls_off[64], ncls; static int clsidx[64][64]; /* clsidx[qi][a] -> global class id or -1 */
static u64 X; static int nseg; static unsigned *bp; static int nbp;
static void sieve_seg(u64 lo, unsigned char *s){ /* s[i] =1 if lo+2i+1 prime, lo even */
  u64 hi=lo+W; memset(s,1,W/2);
  for(int i=0;i<nbp;i++){ u64 p=bp[i]; if(p*p>=hi) break;
    u64 st=p*p; if(st<lo){ st=((lo+p-1)/p)*p; if(!(st&1)) st+=p; }
    for(u64 m=st;m<hi;m+=2*p) s[(m-lo)>>1]=0; }
  if(lo==0) s[0]=0; /* 1 */
}
int main(int argc,char**argv){
  X=strtoull(argv[1],0,10); if(argc>2) QMAX=atoi(argv[2]); if(argc>3) PRINTR=atof(argv[3]);
  for(int q=2;q<=QMAX;q+=2){ qs[nq]=q; for(int a=0;a<64;a++) clsidx[nq][a]=-1; cls_off[nq]=ncls;
    for(int a=1;a<q;a+=2){ int g=a,b=q; while(b){int t=g%b;g=b;b=t;} if(g==1) clsidx[nq][a]=ncls++; } nq++; }
  u64 r=(u64)sqrtl((long double)X)+2; unsigned char *t=calloc(r+1,1); bp=malloc(sizeof(unsigned)*(r/2+10));
  for(u64 i=3;i<=r;i+=2) if(!t[i]){ bp[nbp++]=i; for(u64 j=i*i;j<=r;j+=2*i) t[j]=1; } free(t);
  nseg=(int)((X+W-1)/W);
  unsigned *cnt=calloc((size_t)nseg*ncls,sizeof(unsigned)); u64 *lastp=calloc((size_t)nseg*ncls,sizeof(u64));
  /* pass 1 */
  #pragma omp parallel
  { unsigned char *s=malloc(W/2);
    #pragma omp for schedule(dynamic,4)
    for(int g=0;g<nseg;g++){ u64 lo=(u64)g*W; sieve_seg(lo,s); unsigned *c=cnt+(size_t)g*ncls; u64 *lp=lastp+(size_t)g*ncls;
      for(u64 i=0;i<W/2;i++) if(s[i]){ u64 p=lo+2*i+1; if(p>X) break;
        for(int k=0;k<nq;k++){ int id=clsidx[k][p%qs[k]]; if(id<0) continue; c[id]++; lp[id]=p; } } }
    free(s); }
  /* prefix: start count and previous prime per segment */
  u64 *n0=malloc(sizeof(u64)*(size_t)nseg*ncls); u64 *prev=malloc(sizeof(u64)*(size_t)nseg*ncls);
  u64 *run=calloc(ncls,8), *rl=calloc(ncls,8);
  for(int g=0;g<nseg;g++) for(int id=0;id<ncls;id++){ n0[(size_t)g*ncls+id]=run[id]; prev[(size_t)g*ncls+id]=rl[id];
      run[id]+=cnt[(size_t)g*ncls+id]; if(cnt[(size_t)g*ncls+id]) rl[id]=lastp[(size_t)g*ncls+id]; }
  double *maxr=calloc(ncls,sizeof(double)); u64 *maxrp=calloc(ncls,8), *maxrn=calloc(ncls,8); long nfail=0;
  /* pass 2 */
  #pragma omp parallel
  { unsigned char *s=malloc(W/2); u64 *nn=malloc(8*ncls), *pv=malloc(8*ncls);
    #pragma omp for schedule(dynamic,4)
    for(int g=0;g<nseg;g++){ u64 lo=(u64)g*W; sieve_seg(lo,s);
      memcpy(nn,n0+(size_t)g*ncls,8*ncls); memcpy(pv,prev+(size_t)g*ncls,8*ncls);
      double L=log((double)(lo<3?3:lo));
      for(u64 i=0;i<W/2;i++) if(s[i]){ u64 p=lo+2*i+1; if(p>X) break;
        for(int k=0;k<nq;k++){ int id=clsidx[k][p%qs[k]]; if(id<0) continue; u64 n=nn[id]; /* p is p_{n+1}, pv is p_n */
          if(n>=1){ u64 gap=p-pv[id];
            if((double)gap*(double)n > 0.8*(double)pv[id]*L || pv[id]<1000000){
              long double pn=pv[id]; long double allowed=pn*expm1l(logl(pn)/n); long double rat=(long double)gap/allowed;
              int fail = ((long double)n*logl((long double)p) >= (long double)(n+1)*logl(pn));
              #pragma omp critical
              { if(n>=2 && rat>maxr[id]){maxr[id]=rat;maxrp[id]=pv[id];maxrn[id]=n;}
                if(fail || (n>=2 && rat>PRINTR)){ printf("%s q=%d a=%d n=%llu p_n=%llu p_n+1=%llu gap=%llu ratio=%.6f\n",
                    fail?"FAIL":"near",qs[k],(int)(p%qs[k]),(unsigned long long)n,(unsigned long long)pv[id],(unsigned long long)p,(unsigned long long)gap,(double)rat);
                  if(fail&&n>=2) nfail++; } } } }
          nn[id]=n+1; pv[id]=p; } } }
    free(s); free(nn); free(pv); }
  printf("# X=%llu QMAX=%d classes=%d failures(n>=2)=%ld\n",(unsigned long long)X,QMAX,ncls,nfail);
  for(int k=0;k<nq;k++) for(int a=1;a<qs[k];a++){ int id=clsidx[k][a]; if(id<0) continue;
    printf("# q=%d a=%d count=%llu maxratio(n>=2)=%.6f at n=%llu p_n=%llu\n",qs[k],a,(unsigned long long)run[id],maxr[id],(unsigned long long)maxrn[id],(unsigned long long)maxrp[id]); }
  return 0; }

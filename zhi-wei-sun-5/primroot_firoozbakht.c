/* primroot_firoozbakht.c -- test Sun's Conjecture 2.4(i),(ii) (arXiv:1208.2683).
   For each prime 3 <= p <= X (X < 2^32): g+(p) = least positive primitive root, b(p) = least b>=1 with -b a primitive root
   (largest negative primitive root is -b).  For each a, p_n(a) = n-th prime with g+(p)=a (resp. -b(p)=a).
   Claim: p_{n+1}(a) < p_n(a)^{1+1/n} for all n>=1 (only exception a=-2, n=13).  Failure <=> n log p_{n+1} >= (n+1) log p_n.
   usage: gcc -O3 -march=native -fopenmp primroot_firoozbakht.c -o primroot_firoozbakht -lm
          OMP_NUM_THREADS=4 ./primroot_firoozbakht X [PRINTR=0.95]
   X must satisfy ceil(X/2^18)*2^18 < 2^32 (e.g. X = 4294000000), because values are held in 32 bits
   and products in 64 bits.  Each prime's p-1 is factored by a segmented sieve with all primes <= 65536.
   Output: FAIL lines (and 'near' lines with ratio gap/allowed > PRINTR, allowed = p_n(p_n^{1/n}-1)), then a
   summary line per a (count of primes, largest one, largest ratio and where).  p = 2 is skipped (it has no effect
   on any sequence with |a| >= 2).
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <omp.h>
typedef uint64_t u64; typedef uint32_t u32;
#define S (1u<<18)
#define AM 4096
static u32 *bp; static int nbp;
static u64 pw(u64 b,u64 e,u64 m){ u64 r=1; b%=m; while(e){ if(e&1) r=r*b%m; b=b*b%m; e>>=1;} return r; }
typedef struct { u64 n,last; double maxr; u64 maxn,maxp; } st_t;
static st_t P[AM], N[AM];
static double PRINTR=0.95;
static void upd(st_t *s,int a,u64 p,int sign){
  if(s->n>=1){ u64 pn=s->last, n=s->n; long double lp=logl((long double)pn);
    long double allowed=(long double)pn*expm1l(lp/n); double r=(double)((long double)(p-pn)/allowed);
    int fail=((long double)n*logl((long double)p) >= (long double)(n+1)*lp);
    if(r>s->maxr){ s->maxr=r; s->maxn=n; s->maxp=pn; }
    if(fail||r>PRINTR) printf("%s a=%d n=%llu p_n=%llu p_n+1=%llu ratio=%.6f\n",fail?"FAIL":"near",sign*a,(unsigned long long)n,(unsigned long long)pn,(unsigned long long)p,r); }
  s->n++; s->last=p; }
int main(int argc,char**argv){
  u64 X=strtoull(argv[1],0,10); if(argc>2) PRINTR=atof(argv[2]);
  u32 R=65536; unsigned char *t=calloc(R+1,1); bp=malloc(4*7000);
  for(u32 i=2;i<=R;i++) if(!t[i]){ bp[nbp++]=i; for(u32 j=i*i;j<=R && j>i;j+=i) t[j]=1; }
  int nth=omp_get_max_threads(); int B=8*nth; u64 nseg=(X+S-1)/S;
  u32 **pl=malloc(sizeof(u32*)*B); unsigned short **gp=malloc(sizeof(void*)*B), **gn=malloc(sizeof(void*)*B); int *np=malloc(sizeof(int)*B);
  for(int i=0;i<B;i++){ pl[i]=malloc(4*S); gp[i]=malloc(2*S); gn[i]=malloc(2*S); }
  long tooBig=0;
  for(u64 g0=0; g0<nseg; g0+=B){
    int nb = (int)((nseg-g0)<(u64)B ? (nseg-g0) : (u64)B);
    #pragma omp parallel
    { u32 *rem=malloc(4*(S+2)); u32 (*fl)[10]=malloc(40*(S+2)); unsigned char *fc=malloc(S+2);
      #pragma omp for schedule(dynamic,1) reduction(+:tooBig)
      for(int bi=0;bi<nb;bi++){ u64 lo=(g0+bi)*(u64)S; /* values m in [lo, lo+S+1) */
        u32 L=S+1; for(u32 i=0;i<L;i++){ rem[i]=(u32)(lo+i); fc[i]=0; }
        for(int k=0;k<nbp;k++){ u64 r=bp[k]; u64 st=((lo+r-1)/r)*r; if(st==0) st=r; for(u64 m=st;m<lo+L;m+=r){ u32 i=(u32)(m-lo); fl[i][fc[i]++]=(u32)r; do rem[i]/=(u32)r; while(rem[i]%r==0); } }
        int c=0;
        for(u32 i=1;i<L;i++){ u64 p=lo+i; if(p<3||p>X) continue;
          int isp = (fc[i]==0 && rem[i]>1) || (fc[i]==1 && fl[i][0]==p);
          if(!isp) continue;
          /* factors of p-1 at index i-1 */
          u32 f[10]; int nf=fc[i-1]; for(int j=0;j<nf;j++) f[j]=fl[i-1][j]; if(rem[i-1]>1) f[nf++]=rem[i-1];
          int a; for(a=2;a<p;a++){ int ok=1; for(int j=0;j<nf;j++) if(pw(a,(p-1)/f[j],p)==1){ok=0;break;} if(ok) break; }
          int b; for(b=1;b<p;b++){ int ok=1; for(int j=0;j<nf;j++) if(pw(p-b,(p-1)/f[j],p)==1){ok=0;break;} if(ok) break; }
          if(a>=AM||b>=AM) tooBig++;
          pl[bi][c]=(u32)p; gp[bi][c]=(unsigned short)(a<AM?a:0); gn[bi][c]=(unsigned short)(b<AM?b:0); c++; }
        np[bi]=c; }
      free(rem); free(fl); free(fc); }
    for(int bi=0;bi<nb;bi++) for(int c=0;c<np[bi];c++){ u64 p=pl[bi][c]; int a=gp[bi][c], b=gn[bi][c];
      if(a) upd(&P[a],a,p,1); if(b) upd(&N[b],b,p,-1); }
  }
  printf("# X=%llu tooBig=%ld\n",(unsigned long long)X,tooBig);
  for(int a=1;a<AM;a++) if(P[a].n) printf("# a=%d count=%llu first? last=%llu maxratio=%.6f at n=%llu p_n=%llu\n",a,(unsigned long long)P[a].n,(unsigned long long)P[a].last,P[a].maxr,(unsigned long long)P[a].maxn,(unsigned long long)P[a].maxp);
  for(int b=1;b<AM;b++) if(N[b].n) printf("# a=-%d count=%llu last=%llu maxratio=%.6f at n=%llu p_n=%llu\n",b,(unsigned long long)N[b].n,(unsigned long long)N[b].last,N[b].maxr,(unsigned long long)N[b].maxn,(unsigned long long)N[b].maxp);
  return 0; }

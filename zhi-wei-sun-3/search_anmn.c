/* search_anmn.c -- exhaustive search for counterexamples to Sun's Conjecture 1.1 (arXiv:1312.1166):
 *   for all integers a and m > 0, {a^n - n : n = 1..2p_m - 3} (and likewise {a^n + n})
 *   contains a complete system of residues modulo m.
 * For every m <= M and every a in [0, m) (a^n mod m depends only on a mod m) the program walks
 * n = 1..2p_m - 3, marks the residues of a^n + sign*n mod m, and prints every (m, a) that misses a class.
 * Primes p_m come from a simple sieve of Eratosthenes. Uses 4 OpenMP threads.
 * compile: gcc -O3 -march=native -fopenmp search_anmn.c -o search_anmn
 * run:     ./search_anmn 2000 -1     (sign -1: a^n - n;  sign +1: a^n + n)
 */


#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
int main(int argc,char**argv){int M=atoi(argv[1]);int sg=atoi(argv[2]);
 int LIM=M*40+100; char*c=calloc(LIM,1); int *pr=malloc(sizeof(int)*LIM); int np=0;
 for(int i=2;i<LIM;i++){if(!c[i]){pr[np++]=i; for(long long j=(long long)i*i;j<LIM;j+=i)c[j]=1;}}
 omp_set_num_threads(4);
 #pragma omp parallel for schedule(dynamic,1)
 for(int m=1;m<=M;m++){ int T=2*pr[m-1]-3; char*seen=malloc(m); 
   for(int a=0;a<m;a++){ memset(seen,0,m); int cnt=0; long long p=1%m; int n; int maxn=0;
     for(n=1;n<=T;n++){ p=(p*a)%m; long long v=(p + (long long)sg*(n%m) + m)%m; if(!seen[v]){seen[v]=1;cnt++; if(cnt==m)break;} }
     if(cnt<m){
       #pragma omp critical
       {printf("FAIL m=%d a=%d T=%d covered=%d\n",m,a,T,cnt);fflush(stdout);} }
   } free(seen);}
 printf("done M=%d\n",M);}

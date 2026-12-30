// Search squarefree odd n = p1*...*pr (r=2,3; r=4 if n<=NMAX4), all p_i irregular primes <= table bound,
// such that for every i: p_i | B_{j_i}, where
//   mode 12: j_i = (n-3) mod (p_i-1)            [criterion for n^3 | S_{n-2}(n)]
//   mode 15: n = 3 mod 4, j_i = ((n-3)/2) mod (p_i-1)   [criterion for n^3 | S_{(n-1)/2}(n)]
// (p | B_j for even j with (p-1) not dividing j  <=>  (p, j mod (p-1)) is an irregular pair, by Kummer.)
// usage: search_sqfree irr.txt mode NMAX4
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXP 4000
long pr[MAXP]; int nk[MAXP]; int ks[MAXP][8]; int np=0; int mode;
static int ok(int t, unsigned __int128 n){
  long p=pr[t]; unsigned __int128 j;
  if(mode==12) j=(n-3)%(p-1);
  else { if(n%4!=3) return 0; j=((n-3)/2)%(p-1); }
  for(int i=0;i<nk[t];i++) if((long)j==ks[t][i]) return 1;
  return 0;
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); mode=atoi(argv[2]); double NMAX4=atof(argv[3]);
  char line[4096];
  while(fgets(line,sizeof line,f)){
    char*s=line; long p=strtol(s,&s,10); int c=0; long k;
    while(1){ char*e; k=strtol(s,&e,10); if(e==s) break; s=e; ks[np][c++]=k; }
    if(c>0){ pr[np]=p; nk[np]=c; np++; }
  }
  fprintf(stderr,"%d irregular primes, max %ld\n",np,pr[np-1]);
  long found=0;
  for(int a=0;a<np;a++) for(int b=a+1;b<np;b++){
    unsigned __int128 n2=(unsigned __int128)pr[a]*pr[b];
    if(ok(a,n2)&&ok(b,n2)){ printf("r=2 n=%ld = %ld*%ld\n",(long)n2,pr[a],pr[b]); found++; }
    for(int c=b+1;c<np;c++){
      unsigned __int128 n3=n2*pr[c];
      if(ok(c,n3)&&ok(a,n3)&&ok(b,n3)){ printf("r=3 n=%llu = %ld*%ld*%ld\n",(unsigned long long)n3,pr[a],pr[b],pr[c]); found++; }
      if((double)n3*pr[c+1<np?c+1:c] > NMAX4) continue;
      for(int d=c+1;d<np && (double)n3*pr[d]<=NMAX4;d++){
        unsigned __int128 n4=n3*pr[d];
        if(ok(d,n4)&&ok(a,n4)&&ok(b,n4)&&ok(c,n4)){ printf("r=4 n=%llu = %ld*%ld*%ld*%ld\n",(unsigned long long)n4,pr[a],pr[b],pr[c],pr[d]); found++;}
      }
    }
  }
  fprintf(stderr,"found %ld\n",found);
}

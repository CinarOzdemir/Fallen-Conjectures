/* Simulated annealing for a perfect starter in Z_m (1-rotational perfect
   1-factorization of K_{m+1}).
   usage: sa_starter m seed max_seconds [T0] [k]
   State: a starter (pairs covering Z_m\{0}, each difference +-d once).
   Move: remove k random pairs, refill by Dinitz-Stinson hill-climbing.
   Cost: sum over g=1..(m-1)/2 of (#cycles of F0 u F_g) - 1.  Cost 0 = perfect.
   Prints the starter and exits 0 when found. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define MAXM 256
static int m, h, INF;
static unsigned long long rs;
static inline unsigned long long rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline int rint_(int n){ return (int)(rnd() % (unsigned long long)n); }
static inline double runif(void){ return (rnd() >> 11) * (1.0/9007199254740992.0); }

typedef struct { int partner[MAXM]; int dx[MAXM]; } St;  /* partner[x] (0 = uncovered), dx[d] = x with pair {x,x+d}, -1 if unused */
static inline int md(int a){ a %= m; return a < 0 ? a + m : a; }
static inline int dcls(int a, int b){ int d = md(b - a); return d <= h ? d : m - d; }

static void addpair(St *s, int x, int y){ int d = dcls(x, y); if (md(x + d) != y) { int t = x; x = y; y = t; }
  s->partner[x] = y; s->partner[y] = x; s->dx[d] = x; }
static void rempair(St *s, int x){ int y = s->partner[x]; int d = dcls(x, y); s->partner[x] = 0; s->partner[y] = 0; s->dx[d] = -1; }

/* complete a partial starter by Dinitz-Stinson style random hill climbing */
static void complete(St *s){
  int unc[MAXM], nu, und[MAXM], nd;
  for (long it = 0; ; it++) {
    nu = 0; for (int x = 1; x < m; x++) if (!s->partner[x]) unc[nu++] = x;
    if (!nu) return;
    nd = 0; for (int d = 1; d <= h; d++) if (s->dx[d] < 0) und[nd++] = d;
    int x = unc[rint_(nu)], d = und[rint_(nd)];
    int y = (rnd() & 1) ? md(x + d) : md(x - d);
    if (y == 0) continue;
    if (s->partner[y]) rempair(s, y);
    addpair(s, x, y);
  }
}
static int sigma[MAXM+1];
static int cost(const St *s, int *cyc){
  sigma[0] = INF; sigma[INF] = 0;
  for (int x = 1; x < m; x++) sigma[x] = s->partner[x];
  int tot = 0; static int seen[MAXM+1];
  for (int g = 1; g <= h; g++) {
    memset(seen, 0, sizeof(int) * (m + 1));
    int c = 0;
    for (int v0 = 0; v0 <= m; v0++) if (!seen[v0]) {
      c++; int v = v0;
      do { seen[v] = 1; int w = sigma[v]; seen[w] = 1;   /* F0 edge v-w, then F_g edge from w */
           /* tau_g(w) = sigma(w-g)+g with inf fixed */
           int u = (w == INF) ? INF : md(w - g); int z = sigma[u]; v = (z == INF) ? INF : md(z + g);
      } while (v != v0);
    }
    if (cyc) cyc[g] = c;
    tot += c - 1;
  }
  return tot;
}
int main(int argc, char **argv){
  m = atoi(argv[1]); rs = strtoull(argv[2], 0, 10) * 2654435761ULL + 88172645463325252ULL;
  double maxs = atof(argv[3]); double T0 = argc > 4 ? atof(argv[4]) : 1.0; int K = argc > 5 ? atoi(argv[5]) : 2;
  h = (m - 1) / 2; INF = m;
  St cur, nw, bestst; memset(&cur, 0, sizeof cur); for (int d = 0; d <= h; d++) cur.dx[d] = -1;
  complete(&cur);
  int c = cost(&cur, 0), best = c; bestst = cur;
  clock_t t0 = clock(); long long it = 0; double T = T0;
  while (1) {
    it++;
    nw = cur;
    int k = 1 + rint_(K);
    for (int j = 0; j < k; j++) { int x; do x = 1 + rint_(m - 1); while (!nw.partner[x]); rempair(&nw, x); }
    complete(&nw);
    int c2 = cost(&nw, 0);
    if (c2 <= c || runif() < exp((c - c2) / T)) { cur = nw; c = c2; }
    if (c < best) { best = c; bestst = cur; }
    if (c == 0) break;
    if ((it & 0xFFFF) == 0) {
      double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
      if (el > maxs) { int cy[MAXM]; cost(&bestst, cy); printf("m=%d TIMEOUT it=%lld best=%d T=%.3f failing g:", m, it, best, T); for (int g=1; g<=h; g++) if (cy[g]>1) printf(" %d(%d)", g, cy[g]); printf("\n"); return 1; }
      if ((it & 0xFFFFF) == 0) { fprintf(stderr, "it=%lld cur=%d best=%d T=%.3f %.0fs\n", it, c, best, T, el); }
    }
  }
  double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
  printf("m=%d FOUND it=%lld time=%.1fs\nstarter:", m, it, el);
  for (int x = 1; x < m; x++) if (x < cur.partner[x]) printf(" {%d,%d}", x, cur.partner[x]);
  printf("\n");
  int cyc[MAXM]; printf("check cost=%d\n", cost(&cur, cyc));
  return 0;
}

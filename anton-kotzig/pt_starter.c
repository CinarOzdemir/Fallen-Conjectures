/* Parallel-tempering search for a perfect starter in Z_m
   (=> 1-rotational perfect 1-factorization of K_{m+1}).
   usage: pt_starter m seed max_seconds nrep Tmin Tmax [K]
   Each replica: a starter; move = remove 1..K random pairs, refill by
   Dinitz-Stinson ejection walk; cost = sum_{g=1}^{(m-1)/2} (#cycles(F0 u F_g) - 1).
   Replica exchange between neighbouring temperatures every sweep.
   On success prints FOUND and the starter (pairs {x,y}), exit 0. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define MAXM 128
#define MAXR 64
static int m, h, INF;
typedef struct { unsigned long long s; } Rng;
static inline unsigned long long rnd(Rng *r){ r->s ^= r->s << 13; r->s ^= r->s >> 7; r->s ^= r->s << 17; return r->s; }
static inline int rint_(Rng *r, int n){ return (int)((rnd(r) >> 33) % (unsigned)n); }
static inline double runif(Rng *r){ return (rnd(r) >> 11) * (1.0/9007199254740992.0); }
static int MODT[3*MAXM];
#define MD(a) MODT[(a)+MAXM]
static int DCL[MAXM][MAXM];   /* difference class of {x,y} */

typedef struct {
  int partner[MAXM];          /* 0 = uncovered */
  int dpair[MAXM];            /* dpair[d] = x (pair {x, x+d}), -1 unused */
  int unc[MAXM], uncpos[MAXM], nu;   /* set of uncovered elements */
  int und[MAXM], undpos[MAXM], nd;   /* set of unused differences */
  int cost;
} St;
static void set_add(int *arr, int *pos, int *n, int v){ pos[v] = *n; arr[(*n)++] = v; }
static void set_del(int *arr, int *pos, int *n, int v){ int i = pos[v], last = arr[--(*n)]; arr[i] = last; pos[last] = i; }
static void addpair(St *s, int x, int y){
  int d = DCL[x][y]; if (MD(x + d) != y) { int t = x; x = y; y = t; }
  s->partner[x] = y; s->partner[y] = x; s->dpair[d] = x;
  set_del(s->unc, s->uncpos, &s->nu, x); set_del(s->unc, s->uncpos, &s->nu, y); set_del(s->und, s->undpos, &s->nd, d);
}
static void rempair(St *s, int x){
  int y = s->partner[x], d = DCL[x][y];
  s->partner[x] = 0; s->partner[y] = 0; s->dpair[d] = -1;
  set_add(s->unc, s->uncpos, &s->nu, x); set_add(s->unc, s->uncpos, &s->nu, y); set_add(s->und, s->undpos, &s->nd, d);
}
static void complete(St *s, Rng *r){
  while (s->nu) {
    int x = s->unc[rint_(r, s->nu)], d = s->und[rint_(r, s->nd)];
    int y = (rnd(r) & 1) ? MD(x + d) : MD(x - d);
    if (y == 0) continue;
    if (s->partner[y]) rempair(s, y);
    addpair(s, x, y);
  }
}
static int cost_of(const St *s, int *cyc){
  int sig[MAXM + 1]; static unsigned stamp[MAXM + 1]; static unsigned gen = 0;
  sig[0] = INF; sig[INF] = 0;
  for (int x = 1; x < m; x++) sig[x] = s->partner[x];
  int tot = 0;
  for (int g = 1; g <= h; g++) {
    gen++; int c = 0;
    for (int v0 = 0; v0 <= m; v0++) if (stamp[v0] != gen) {
      c++; int v = v0;
      do { stamp[v] = gen; int w = sig[v]; stamp[w] = gen;
           int u = (w == INF) ? INF : MD(w - g); int z = sig[u]; v = (z == INF) ? INF : MD(z + g);
      } while (v != v0);
    }
    if (cyc) cyc[g] = c;
    tot += c - 1;
  }
  return tot;
}
static void init_state(St *s, Rng *r){
  memset(s, 0, sizeof *s); s->nu = 0; s->nd = 0;
  for (int x = 1; x < m; x++) set_add(s->unc, s->uncpos, &s->nu, x);
  for (int d = 1; d <= h; d++) { s->dpair[d] = -1; set_add(s->und, s->undpos, &s->nd, d); }
  complete(s, r); s->cost = cost_of(s, 0);
}
int main(int argc, char **argv){
  m = atoi(argv[1]); unsigned long long seed = strtoull(argv[2], 0, 10);
  double maxs = atof(argv[3]); int R = atoi(argv[4]); double Tmin = atof(argv[5]), Tmax = atof(argv[6]);
  int K = argc > 7 ? atoi(argv[7]) : 2;
  h = (m - 1) / 2; INF = m;
  for (int a = -MAXM; a < 2 * MAXM; a++) { int b = a % m; if (b < 0) b += m; MODT[a + MAXM] = b; }
  for (int x = 0; x < m; x++) for (int y = 0; y < m; y++) { int d = ((y - x) % m + m) % m; DCL[x][y] = d <= h ? d : m - d; }
  static St rep[MAXR], tmp; Rng rng[MAXR]; double T[MAXR]; int best = 1 << 30;
  for (int i = 0; i < R; i++) { rng[i].s = seed * 0x9E3779B97F4A7C15ULL + 1234567ULL * (i + 1); for (int j=0;j<10;j++) rnd(&rng[i]);
    T[i] = (R == 1) ? Tmin : Tmin * pow(Tmax / Tmin, (double)i / (R - 1)); init_state(&rep[i], &rng[i]); }
  clock_t t0 = clock(); long long it = 0, swaps = 0, swapacc = 0;
  for (;;) {
    for (int i = 0; i < R; i++) {
      St *s = &rep[i]; Rng *r = &rng[i];
      for (int step = 0; step < 64; step++) {
        tmp = *s;
        int k = 1 + rint_(r, K);
        for (int j = 0; j < k; j++) { int x; do x = 1 + rint_(r, m - 1); while (!tmp.partner[x]); rempair(&tmp, x); }
        complete(&tmp, r);
        tmp.cost = cost_of(&tmp, 0);
        int dc = tmp.cost - s->cost;
        if (dc <= 0 || runif(r) < exp(-dc / T[i])) *s = tmp;
        it++;
        if (s->cost < best) { best = s->cost; }
        if (s->cost == 0) {
          double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
          printf("m=%d FOUND it=%lld time=%.1fs rep=%d T=%.3f\nstarter:", m, it, el, i, T[i]);
          for (int x = 1; x < m; x++) if (x < s->partner[x]) printf(" {%d,%d}", x, s->partner[x]);
          printf("\n"); int cyc[MAXM]; printf("check cost=%d\n", cost_of(s, cyc)); fflush(stdout); return 0;
        }
      }
    }
    for (int i = 0; i + 1 < R; i++) {   /* replica exchange */
      double a = (1.0 / T[i] - 1.0 / T[i + 1]) * (rep[i].cost - rep[i + 1].cost);
      swaps++;
      if (a >= 0 || runif(&rng[0]) < exp(a)) { tmp = rep[i]; rep[i] = rep[i + 1]; rep[i + 1] = tmp; swapacc++; }
    }
    if ((it & 0x3FFFF) < (long long)(64 * R)) {
      double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
      if (el > maxs) { printf("m=%d TIMEOUT it=%lld best=%d swapacc=%.2f costs:", m, it, best, (double)swapacc / swaps);
        for (int i = 0; i < R; i++) printf(" %d", rep[i].cost); printf("\n"); return 1; }
    }
  }
}

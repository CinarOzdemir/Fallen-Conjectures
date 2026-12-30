/* Parallel tempering search for a perfect EVEN starter in Z_n, n = 2t-2
   (Wolfe/Pike construction) => perfect 1-factorization of K_{2t}.
   usage: pt_even 2t seed max_seconds nrep Tmin Tmax [K]
   Even starter E: t-2 disjoint pairs of Z_n, missing two elements a,b, such
   that each difference +-d, d = 1..t-2, occurs exactly once (d = t-1 unused).
   F0 = E + {a,inf1} + {b,inf2}; F_i = F0 + i (inf fixed); M = {x,x+t-1} + {inf1,inf2}.
   cost = sum_{i=1}^{t-1} (cyc(F0 u F_i) - 1) + (cyc(M u F0) - 1); perfect iff 0. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define MAXN 160
#define MAXR 64
static int N2, t, n, h, I1, I2;     /* 2t, t, n = 2t-2, h = t-1 (unused difference) */
typedef struct { unsigned long long s; } Rng;
static inline unsigned long long rnd(Rng *r){ r->s ^= r->s << 13; r->s ^= r->s >> 7; r->s ^= r->s << 17; return r->s; }
static inline int rint_(Rng *r, int k){ return (int)((rnd(r) >> 33) % (unsigned)k); }
static inline double runif(Rng *r){ return (rnd(r) >> 11) * (1.0/9007199254740992.0); }
static int MODT[3*MAXN];
#define MD(a) MODT[(a)+MAXN]
static int DCL[MAXN][MAXN];
typedef struct {
  int partner[MAXN];                 /* -1 = uncovered */
  int dpair[MAXN];                   /* dpair[d] = x with pair {x,x+d}, -1 unused, d = 1..h-1 */
  int unc[MAXN], uncpos[MAXN], nu;
  int und[MAXN], undpos[MAXN], nd;
  int cost;
} St;
static void set_add(int *arr, int *pos, int *k, int v){ pos[v] = *k; arr[(*k)++] = v; }
static void set_del(int *arr, int *pos, int *k, int v){ int i = pos[v], last = arr[--(*k)]; arr[i] = last; pos[last] = i; }
static void addpair(St *s, int x, int y){
  int d = DCL[x][y]; if (MD(x + d) != y) { int tt = x; x = y; y = tt; }
  s->partner[x] = y; s->partner[y] = x; s->dpair[d] = x;
  set_del(s->unc, s->uncpos, &s->nu, x); set_del(s->unc, s->uncpos, &s->nu, y); set_del(s->und, s->undpos, &s->nd, d);
}
static void rempair(St *s, int x){
  int y = s->partner[x], d = DCL[x][y];
  s->partner[x] = -1; s->partner[y] = -1; s->dpair[d] = -1;
  set_add(s->unc, s->uncpos, &s->nu, x); set_add(s->unc, s->uncpos, &s->nu, y); set_add(s->und, s->undpos, &s->nd, d);
}
/* refill until all differences 1..h-1 are used (2 elements stay uncovered) */
static void complete(St *s, Rng *r){
  while (s->nd) {
    int x = s->unc[rint_(r, s->nu)], d = s->und[rint_(r, s->nd)];
    int y = (rnd(r) & 1) ? MD(x + d) : MD(x - d);
    if (s->partner[y] >= 0) rempair(s, y);
    else if (s->nu == 2) continue;          /* would leave fewer than 2 uncovered */
    addpair(s, x, y);
  }
}
static int cost_of(const St *s, int *cyc){
  int sig[MAXN]; static unsigned stamp[MAXN]; static unsigned gen = 0;
  for (int x = 0; x < n; x++) sig[x] = s->partner[x];
  int a = s->unc[0], b = s->unc[1];
  sig[a] = I1; sig[I1] = a; sig[b] = I2; sig[I2] = b;
  int tot = 0;
  for (int i = 1; i <= h; i++) {
    gen++; int c = 0;
    for (int v0 = 0; v0 < N2; v0++) if (stamp[v0] != gen) {
      c++; int v = v0;
      do { stamp[v] = gen; int w = sig[v]; stamp[w] = gen;
           int u = (w >= n) ? w : MD(w - i); int z = sig[u]; v = (z >= n) ? z : MD(z + i);
      } while (v != v0);
    }
    if (cyc) cyc[i] = c;
    tot += c - 1;
  }
  { /* M u F0 */
    gen++; int c = 0;
    for (int v0 = 0; v0 < N2; v0++) if (stamp[v0] != gen) {
      c++; int v = v0;
      do { stamp[v] = gen; int w = sig[v]; stamp[w] = gen;
           v = (w == I1) ? I2 : (w == I2) ? I1 : MD(w + h);
      } while (v != v0);
    }
    if (cyc) cyc[0] = c;
    tot += c - 1;
  }
  return tot;
}
static void init_state(St *s, Rng *r){
  memset(s, 0, sizeof *s);
  for (int x = 0; x < n; x++) { s->partner[x] = -1; set_add(s->unc, s->uncpos, &s->nu, x); }
  for (int d = 0; d < MAXN; d++) s->dpair[d] = -1;
  for (int d = 1; d < h; d++) set_add(s->und, s->undpos, &s->nd, d);
  complete(s, r); s->cost = cost_of(s, 0);
}
int main(int argc, char **argv){
  N2 = atoi(argv[1]); unsigned long long seed = strtoull(argv[2], 0, 10);
  double maxs = atof(argv[3]); int R = atoi(argv[4]); double Tmin = atof(argv[5]), Tmax = atof(argv[6]);
  int K = argc > 7 ? atoi(argv[7]) : 2;
  t = N2 / 2; n = 2 * t - 2; h = t - 1; I1 = n; I2 = n + 1;
  for (int a = -MAXN; a < 2 * MAXN; a++) { int b = a % n; if (b < 0) b += n; MODT[a + MAXN] = b; }
  for (int x = 0; x < n; x++) for (int y = 0; y < n; y++) { int d = ((y - x) % n + n) % n; DCL[x][y] = d <= h ? d : n - d; }
  static St rep[MAXR], tmp; Rng rng[MAXR]; double T[MAXR]; int best = 1 << 30;
  for (int i = 0; i < R; i++) { rng[i].s = seed * 0x9E3779B97F4A7C15ULL + 7654321ULL * (i + 1); for (int j = 0; j < 10; j++) rnd(&rng[i]);
    T[i] = (R == 1) ? Tmin : Tmin * pow(Tmax / Tmin, (double)i / (R - 1)); init_state(&rep[i], &rng[i]); }
  clock_t t0 = clock(); long long it = 0; long long swaps = 0, swapacc = 0;
  for (;;) {
    for (int i = 0; i < R; i++) {
      St *s = &rep[i]; Rng *r = &rng[i];
      for (int step = 0; step < 64; step++) {
        tmp = *s;
        int k = 1 + rint_(r, K);
        for (int j = 0; j < k; j++) { int x; do x = rint_(r, n); while (tmp.partner[x] < 0); rempair(&tmp, x); }
        complete(&tmp, r);
        tmp.cost = cost_of(&tmp, 0);
        int dc = tmp.cost - s->cost;
        if (dc <= 0 || runif(r) < exp(-dc / T[i])) *s = tmp;
        it++;
        if (s->cost < best) best = s->cost;
        if (s->cost == 0) {
          double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
          printf("K%d FOUND it=%lld time=%.1fs rep=%d\nE:", N2, it, el, i);
          for (int x = 0; x < n; x++) if (s->partner[x] > x) printf(" {%d,%d}", x, s->partner[x]);
          printf("  missing a=%d b=%d\n", s->unc[0], s->unc[1]);
          int cyc[MAXN]; printf("check cost=%d\n", cost_of(s, cyc)); fflush(stdout); return 0;
        }
      }
    }
    for (int i = 0; i + 1 < R; i++) {
      double a = (1.0 / T[i] - 1.0 / T[i + 1]) * (rep[i].cost - rep[i + 1].cost);
      swaps++;
      if (a >= 0 || runif(&rng[0]) < exp(a)) { tmp = rep[i]; rep[i] = rep[i + 1]; rep[i + 1] = tmp; swapacc++; }
    }
    if ((it & 0x3FFFF) < (long long)(64 * R)) {
      double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
      if (el > maxs) { printf("K%d TIMEOUT it=%lld best=%d swapacc=%.2f costs:", N2, it, best, swaps ? (double)swapacc / swaps : 0.0);
        for (int i = 0; i < R; i++) printf(" %d", rep[i].cost); printf("\n"); return 1; }
    }
  }
}

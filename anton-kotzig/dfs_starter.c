/* dfs_starter.c -- exact backtracking for perfect starters in Z_m (m odd),
 * with cycle pruning in every F0 u Fg (g = 1..(m-1)/2), MRV branching, and a
 * Knuth random-probe estimator of the search-tree size.
 *
 * 1-factorization: vertices Z_m u {inf}; F0 = S u {0,inf}; Fg = F0 + g.
 * A partial starter is abandoned as soon as some F0 u Fg contains a closed
 * cycle that does not pass through all m+1 vertices.
 *
 * usage: dfs m full [maxsec]        exhaustive DFS: counts nodes and perfect starters
 *        dfs m full maxsec K i     same, only subtrees (at depth 3) with index = i mod K
 *        dfs m probe N seed         N Knuth probes: estimates tree size and #solutions
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <math.h>

#define MAXM 128
static int m, h, INF;
static int partner[MAXM];
static int usedd[MAXM];
static int oth[MAXM / 2 + 1][MAXM + 1], len_[MAXM / 2 + 1][MAXM + 1];
typedef struct { short g, v, o, l; } Tr;
static Tr trail[1 << 22];
static int tp = 0;
static int nassigned = 0;

static inline int md(int x) { x %= m; return x < 0 ? x + m : x; }

/* insert edge (u,v) in union for shift g; return 0 if a premature cycle is closed */
static inline int ins(int g, int u, int v) {
  int a = oth[g][u], b = oth[g][v];
  if (a == v) { /* closes a cycle */
    return len_[g][u] == m + 1;
  }
  int L = len_[g][u] + len_[g][v];
  trail[tp].g = g; trail[tp].v = a; trail[tp].o = oth[g][a]; trail[tp].l = len_[g][a]; tp++;
  trail[tp].g = g; trail[tp].v = b; trail[tp].o = oth[g][b]; trail[tp].l = len_[g][b]; tp++;
  oth[g][a] = b; oth[g][b] = a; len_[g][a] = L; len_[g][b] = L;
  return 1;
}
static inline void undo_to(int t) {
  while (tp > t) { tp--; Tr *r = &trail[tp]; oth[r->g][r->v] = r->o; len_[r->g][r->v] = r->l; }
}
/* place pair {x,y}; returns 1 if ok (state changed, trail recorded) else 0 (state restored) */
static int place(int x, int y) {
  int t0 = tp;
  for (int g = 1; g <= h; g++) {
    if (!ins(g, x, y)) { undo_to(t0); return 0; }
    if (!ins(g, md(x + g), md(y + g))) { undo_to(t0); return 0; }
  }
  return 1;
}
static void init(void) {
  INF = m; h = (m - 1) / 2;
  for (int x = 0; x < m; x++) partner[x] = -1;
  memset(usedd, 0, sizeof usedd);
  for (int g = 1; g <= h; g++) for (int v = 0; v <= m; v++) { oth[g][v] = v; len_[g][v] = 1; }
  tp = 0; nassigned = 0;
  for (int g = 1; g <= h; g++) { ins(g, 0, INF); ins(g, g, INF); }
}
static inline int dcls(int x, int y) { int d = md(y - x); return d <= h ? d : m - d; }

/* collect feasible children for the most constrained variable */
static int cx[MAXM], cy[MAXM];
static int children(int *ox, int *oy) {
  int best = 1 << 30, nb = 0;
  int tx[MAXM], ty[MAXM];
  /* classes */
  for (int d = 1; d <= h; d++) if (!usedd[d]) {
    int n = 0;
    for (int x = 1; x < m; x++) { int y = md(x + d); if (y == 0 || partner[x] >= 0 || partner[y] >= 0) continue;
      int t0 = tp; if (place(x, y)) { undo_to(t0); tx[n] = x; ty[n] = y; n++; if (n >= best) break; } }
    if (n < best) { best = n; nb = n; memcpy(ox, tx, n * sizeof(int)); memcpy(oy, ty, n * sizeof(int)); if (n == 0) return 0; }
  }
  /* elements */
  for (int x = 1; x < m; x++) if (partner[x] < 0) {
    int n = 0;
    for (int d = 1; d <= h; d++) if (!usedd[d]) {
      int ys[2] = { md(x + d), md(x - d) };
      for (int k = 0; k < 2; k++) { int y = ys[k]; if (y == 0 || partner[y] >= 0) continue;
        int t0 = tp; if (place(x, y)) { undo_to(t0); tx[n] = x; ty[n] = y; n++; } }
      if (n >= best) break;
    }
    if (n < best) { best = n; nb = n; memcpy(ox, tx, n * sizeof(int)); memcpy(oy, ty, n * sizeof(int)); if (n == 0) return 0; }
  }
  return nb;
}
static void assign(int x, int y) { partner[x] = y; partner[y] = x; usedd[dcls(x, y)] = 1; nassigned++; }
static void unassign(int x, int y) { partner[x] = -1; partner[y] = -1; usedd[dcls(x, y)] = 0; nassigned--; }

static int splitK = 1, spliti = 0, splitdepth = 3; static long long subctr = 0;
static long long nodes = 0, sols = 0; static double tlim; static clock_t t0c; static int timed_out = 0;
static void print_sol(void) {
  printf("SOL:"); for (int x = 1; x < m; x++) if (partner[x] > x) printf(" {%d,%d}", x, partner[x]); printf("\n"); fflush(stdout);
}
static void dfs(void) {
  nodes++;
  if ((nodes & 1023) == 0 && (double)(clock() - t0c) / CLOCKS_PER_SEC > tlim) timed_out = 1;
  if (timed_out) return;
  if (nassigned == h) { sols++; if (sols <= 3) print_sol(); return; }
  if (nassigned == splitdepth && splitK > 1) { if ((subctr++ % splitK) != spliti) return; }
  int xs[MAXM * 2], ys[MAXM * 2];
  int n = children(xs, ys);
  for (int i = 0; i < n && !timed_out; i++) {
    int t = tp; place(xs[i], ys[i]); assign(xs[i], ys[i]);
    dfs();
    unassign(xs[i], ys[i]); undo_to(t);
  }
}
static unsigned long long rs = 88172645463325252ULL;
static inline unsigned long long xr(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: dfs m full [maxsec] | dfs m probe N seed\n"); return 1; }
  m = atoi(argv[1]); init();
  if (!strcmp(argv[2], "full")) {
    tlim = argc > 3 ? atof(argv[3]) : 1e18; t0c = clock();
    if (argc > 5) { splitK = atoi(argv[4]); spliti = atoi(argv[5]); }
    dfs();
    printf("m=%d split=%d/%d full: nodes=%lld perfect_starters=%lld %s time=%.1fs\n", m, spliti, splitK, nodes, sols, timed_out ? "TIMEOUT" : "COMPLETE", (double)(clock() - t0c) / CLOCKS_PER_SEC);
    return 0;
  }
  int N = atoi(argv[3]); rs ^= (unsigned long long)atoll(argv[4]) * 0x9E3779B97F4A7C15ULL; for (int i = 0; i < 10; i++) xr();
  double sumT = 0, sumS = 0, sumT2 = 0; double depthsum = 0; long long solprobes = 0;
  double levelsum[MAXM] = {0};
  clock_t c0 = clock();
  for (int p = 0; p < N; p++) {
    init();
    double w = 1, T = 1; int depth = 0;
    int xs[MAXM * 2], ys[MAXM * 2];
    levelsum[0] += 1;
    while (1) {
      if (nassigned == h) { sumS += w; solprobes++; break; }
      int n = children(xs, ys);
      if (n == 0) break;
      int k = (int)(xr() % (unsigned)n);
      w *= n; T += w; depth++;
      levelsum[depth] += w;
      place(xs[k], ys[k]); assign(xs[k], ys[k]);
    }
    sumT += T; sumT2 += T * T; depthsum += depth;
  }
  double secs = (double)(clock() - c0) / CLOCKS_PER_SEC;
  double meanT = sumT / N, sdT = sqrt(fmax(0, sumT2 / N - meanT * meanT));
  printf("m=%d probes=%d est_tree_nodes=%.3e (sd/sqrtN=%.2e) est_solutions=%.3e solution_probes=%lld mean_depth=%.2f time=%.1fs\n",
         m, N, meanT, sdT / sqrt((double)N), sumS / N, solprobes, depthsum / N, secs);
  printf("level profile (est. nodes per depth):");
  for (int d = 0; d <= h; d++) printf(" %d:%.2e", d, levelsum[d] / N);
  printf("\n");
  return 0;
}

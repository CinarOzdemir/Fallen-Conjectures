/* merge_pool.c -- variant of merge_search.c that draws the two Z_q starters from
   structured families instead of uniformly, to test whether structure helps.
   usage: merge_pool 4m seed max_seconds mode [poolfile]
   mode 0: both starters random (same as merge_search)
   mode 1: S1, S2 = u*P + c for random pool starters P (perfect starters of Z_q
           from pt_starter, plus the patterned starter), random unit u, shift c
   mode 2: S1 = u*P + c, S2 = S1 + c' (a translate: union is automatically a
           Hamilton path when P is perfect)
   mode 3: S1 from the pool, S2 random
   Everything else (Pike's Algorithm 1 lift, the 2^(m-1) high/low vectors, the
   Hamiltonicity tests and the statistics) is as in merge_search.c. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define MAXQ 64
static int m, q, n, t, I1, I2;
static unsigned long long rs;
static inline unsigned long long rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline int rint_(int k){ return (int)((rnd() >> 33) % (unsigned)k); }
static inline int mq(int a){ a %= q; return a < 0 ? a + q : a; }
static inline int mn(int a){ a %= n; return a < 0 ? a + n : a; }
static inline int dq(int a, int b){ int d = mq(b - a); return d <= (q - 1) / 2 ? d : q - d; }

/* random starter of Z_q missing 0 (Dinitz-Stinson hill climbing), then translated */
static void rand_starter(int *partner, int *missing){
  int dpair[MAXQ]; int h = (q - 1) / 2;
  for (int x = 0; x < q; x++) partner[x] = -1;
  for (int d = 0; d <= h; d++) dpair[d] = -1;
  int left = h;
  while (left) {
    int x; do x = 1 + rint_(q - 1); while (partner[x] >= 0);
    int d; do d = 1 + rint_(h); while (0);
    if (dpair[d] >= 0 && (rnd() & 3)) { /* prefer unused differences */
      int tries = 0; while (dpair[d] >= 0 && tries++ < 4) d = 1 + rint_(h);
    }
    int y = (rnd() & 1) ? mq(x + d) : mq(x - d);
    if (y == 0) continue;
    if (partner[y] >= 0) { int z = partner[y]; int dd = dq(y, z); partner[y] = partner[z] = -1; dpair[dd] = -1; left++; }
    if (dpair[d] >= 0) { int u = dpair[d], v = partner[u]; partner[u] = partner[v] = -1; dpair[d] = -1; left++; }
    partner[x] = y; partner[y] = x; dpair[d] = x; left--;
  }
  int c = rint_(q), tmp[MAXQ];
  for (int x = 0; x < q; x++) tmp[mq(x + c)] = partner[x] < 0 ? -1 : mq(partner[x] + c);
  memcpy(partner, tmp, sizeof(int) * q);
  *missing = c;
}
static int sig[2 * MAXQ + 2];
static int pool[256][MAXQ]; static int npool = 0; static int mode = 0;
static void load_pool(const char *fn){
  FILE *f = fopen(fn, "r"); char line[4096];
  /* patterned starter first */
  for (int x = 0; x < q; x++) pool[0][x] = x ? mq(-x) : -1; npool = 1;
  if (!f) return;
  while (fgets(line, sizeof line, f) && npool < 256) {
    char *p = strchr(line, '{'); if (!p) continue;
    for (int x = 0; x < q; x++) pool[npool][x] = -1;
    while (p) { int a, b; if (sscanf(p, "{%d,%d}", &a, &b) == 2) { pool[npool][a] = b; pool[npool][b] = a; } p = strchr(p + 1, '{'); }
    npool++;
  }
  fclose(f);
}
/* starter = u * pool[k] + c (missing c) */
static void pool_starter(int *partner, int *missing, int k, int u, int c){
  for (int x = 0; x < q; x++) partner[x] = -1;
  for (int x = 1; x < q; x++) { int y = pool[k][x]; partner[mq(u * x + c)] = mq(u * y + c); }
  *missing = c;
}
static int rand_unit(void){ int u; do { u = 1 + rint_(q - 1); int a = u, b = q; while (b) { int t2 = a % b; a = b; b = t2; } if (a == 1) break; } while (1); return u; }
/* walk from inf1 alternating F0 and F_i (or M); return #vertices visited */
static inline int ham_shift(int i){
  int v = I1, len = 0;
  do { int w = sig[v]; int u = (w >= n) ? w : mn(w - i); int z = sig[u]; v = (z >= n) ? z : mn(z + i); len += 2; } while (v != I1);
  return len == 2 * t;
}
static inline int ham_M(void){
  int v = I1, len = 0;
  do { int w = sig[v]; v = (w == I1) ? I2 : (w == I2) ? I1 : mn(w + q); len += 2; } while (v != I1);
  return len == 2 * t;
}
int main(int argc, char **argv){
  int K = atoi(argv[1]); m = K / 4; q = 2 * m - 1; n = 2 * q; t = 2 * m; I1 = n; I2 = n + 1;
  rs = strtoull(argv[2], 0, 10) * 0x9E3779B97F4A7C15ULL + 12345; for (int j = 0; j < 20; j++) rnd();
  double maxs = atof(argv[3]); mode = argc > 4 ? atoi(argv[4]) : 0; if (argc > 5) load_pool(argv[5]); else load_pool("");
  long long maxpairs = (1LL << 60);
  int S1[MAXQ], S2[MAXQ], a1, b1;
  long long pairs = 0, drawn = 0, cand = 0, found = 0;
  long long passcnt[2 * MAXQ + 4]; memset(passcnt, 0, sizeof passcnt);
  int order[MAXQ + 2]; int no = 0; order[no++] = -1; for (int i = 1; i <= q; i++) order[no++] = i; /* -1 = M */
  clock_t t0 = clock();
  int nb = m - 1;               /* number of difference classes */
  while (pairs < maxpairs) {
    if (mode == 0) { rand_starter(S1, &a1); rand_starter(S2, &b1); }
    else if (mode == 1) { pool_starter(S1, &a1, rint_(npool), rand_unit(), rint_(q)); pool_starter(S2, &b1, rint_(npool), rand_unit(), rint_(q)); }
    else if (mode == 2) { int k = rint_(npool), u = rand_unit(), c = rint_(q); pool_starter(S1, &a1, k, u, c); pool_starter(S2, &b1, k, u, mq(c + 1 + rint_(q - 1))); }
    else { pool_starter(S1, &a1, rint_(npool), rand_unit(), rint_(q)); rand_starter(S2, &b1); }
    drawn++;
    if (a1 == b1) continue;
    /* union must be a Hamilton path a1 -> b1 starting with an S2 edge */
    int path[MAXQ + 1], cls[MAXQ], from1[MAXQ], len = 0, x = a1, use2 = 1;
    path[0] = a1;
    while (1) { int y = use2 ? S2[x] : S1[x]; if (y < 0) break; cls[len] = dq(x, y); from1[len] = !use2; len++; path[len] = y; x = y; use2 ^= 1; }
    if (len != q - 1) continue;
    pairs++;
    for (long long hl = 0; hl < (1LL << nb); hl++) {
      /* merge (Algorithm 1) */
      int a = a1 + q, ok = 1;
      for (int j = 0; j < len; j++) {
        int y = path[j + 1], d = cls[j];
        int Y0 = y, Y1 = y + q, yh;
        if (Y0 == mn(a - d) || Y0 == mn(a + d)) yh = Y0; else yh = Y1;
        int bit = (hl >> (d - 1)) & 1;            /* bit=1: S1 pair of class d high, S2 pair low */
        int high = from1[j] ? bit : !bit;
        int b = high ? (yh == Y0 ? Y1 : Y0) : yh;
        sig[a] = b; sig[b] = a;
        a = (b == Y0) ? Y1 : Y0;
      }
      /* missing elements: a1 (lift a1) and the final a */
      int ea = a1, eb = a;
      sig[ea] = I1; sig[I1] = ea; sig[eb] = I2; sig[I2] = eb;
      (void)ok;
      cand++;
      int pass = 0, k;
      for (k = 0; k < no; k++) {
        int c = order[k];
        int good = (c < 0) ? ham_M() : ham_shift(c);
        if (!good) break;
        pass++;
      }
      passcnt[pass]++;
      if (k > 0 && k < no) { /* move failing condition one step forward (adaptive ordering) */
        int tmp = order[k]; order[k] = order[k - 1]; order[k - 1] = tmp;
      }
      if (pass == no) {
        found++;
        printf("FOUND K%d pairs=%lld cand=%lld\nE:", K, pairs, cand);
        for (int v = 0; v < n; v++) if (sig[v] > v && sig[v] < n) printf(" {%d,%d}", v, sig[v]);
        printf("  missing %d %d\n", ea, eb); fflush(stdout);
      }
    }
    if ((pairs & 63) == 0) {
      double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
      if (el > maxs) break;
    }
  }
  double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
  printf("K%d pairs=%lld drawn=%lld cand=%lld found=%lld time=%.1fs rate=%.3g cand/s\n", K, pairs, drawn, cand, found, el, cand / el);
  printf("pass histogram (number of conditions passed, cumulative >= k):");
  long long cum = 0; for (int k = no; k >= 0; k--) { cum += passcnt[k]; if (k % 4 == 0 || k == no) printf(" %d:%.3g", k, (double)cum / cand); }
  printf("\n");
  return 0;
}

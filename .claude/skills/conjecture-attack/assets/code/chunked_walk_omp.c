// Skeleton: exhaustive check that a running quantity E(x) = sum_{n<=x} step(n) stays above a bound
// for EVERY integer x in [1, N], in parallel, with exact arithmetic.
//
// Pattern: split [1, N] into chunks; each thread sieves its chunk and records (total change,
// minimum prefix, where the minimum is). A sequential pass then adds the chunk totals and finds
// the first chunk where the true running value can reach the bound. Rescan that one chunk from a
// known starting value (computed by an independent method) to get the exact first failure.
//
// As shipped it computes Omega(n) and checks Sun's m = 3 claim: step = +2 if 3 | n - Omega(n), else -1,
// so E(x) = 3*#{n <= x : 3 | n - Omega(n)} - x, and the claim is E(x) > 0 for x >= 62.
// To adapt: change STEP() and START, and add whatever per-n data the sieve should collect.
//
// Build: gcc -O3 -march=native -fopenmp -o walk chunked_walk_omp.c -lm      Run: ./walk N
// Memory: about 9 bytes per number per thread in a chunk (CH = 2^22 -> ~38 MB per thread).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>

#define START 62                                   // the claim applies for x >= START
static inline int64_t STEP(uint64_t n, int omega){ // contribution of n to E
  return (((int64_t)(n % 3) - omega % 3 + 3) % 3 == 0) ? 2 : -1;
}

int main(int argc, char **argv){
  uint64_t N = strtoull(argv[1], 0, 10), CH = 1ull << 22, nch = (N + CH - 1) / CH;
  uint32_t sq = (uint32_t)sqrt((double)N) + 2;
  char *comp = calloc(sq + 1, 1); uint32_t *pr = malloc(4 * (sq + 1)); int np = 0;
  for (uint32_t i = 2; i <= sq; i++) if (!comp[i]) { pr[np++] = i; for (uint64_t j = (uint64_t)i * i; j <= sq; j += i) comp[j] = 1; }
  int64_t *tot = malloc(8 * nch), *mn = malloc(8 * nch); uint64_t *amn = malloc(8 * nch);
  #pragma omp parallel
  {
    uint64_t *part = malloc(CH * 8);   // product of the prime powers found so far (never exceeds n)
    uint8_t *om = malloc(CH);
    #pragma omp for schedule(dynamic, 1)
    for (uint64_t c = 0; c < nch; c++) {
      uint64_t L = c * CH + 1, R = L + CH - 1; if (R > N) R = N; uint64_t len = R - L + 1;
      for (uint64_t i = 0; i < len; i++) { part[i] = 1; om[i] = 0; }
      for (int t = 0; t < np; t++) {
        uint64_t p = pr[t]; if (p * p > R) break;
        for (uint64_t pk = p; pk <= R; pk *= p) {          // every multiple of p^k gets one more factor p
          for (uint64_t v = ((L + pk - 1) / pk) * pk; v <= R; v += pk) { om[v - L]++; part[v - L] *= p; }
          if (pk > R / p) break;                            // avoid overflow of pk * p
        }
      }
      int64_t e = 0, m = INT64_MAX; uint64_t am = 0;
      for (uint64_t i = 0; i < len; i++) {
        uint64_t n = L + i;
        int omega = om[i] + (part[i] != n);                  // leftover cofactor is one prime > sqrt(N)
        e += STEP(n, omega);
        if (n >= START && e < m) { m = e; am = n; }
      }
      tot[c] = e; mn[c] = m; amn[c] = am;
    }
  }
  int64_t E = 0, gmin = INT64_MAX; uint64_t gam = 0; int reported = 0;
  for (uint64_t c = 0; c < nch; c++) {
    if (mn[c] != INT64_MAX && E + mn[c] < gmin) { gmin = E + mn[c]; gam = amn[c]; }
    if (!reported && mn[c] != INT64_MAX && E + mn[c] <= 0) {
      printf("FIRST_FAIL_CHUNK start=%llu E_before=%lld chunk_min=%lld at x=%llu\n",
             (unsigned long long)(c * CH + 1), (long long)E, (long long)(E + mn[c]), (unsigned long long)amn[c]);
      reported = 1;
    }
    E += tot[c];
  }
  printf("x=%llu E=%lld min_E(x>=%d)=%lld at x=%llu\n", (unsigned long long)N, (long long)E, START, (long long)gmin, (unsigned long long)gam);
  return 0;
}

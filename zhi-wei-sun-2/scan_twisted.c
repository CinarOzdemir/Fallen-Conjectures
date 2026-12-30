// scan_twisted.c: exhaustive scan of Sun's twisted sums
//     S_d(x) = sum_{n<=x} (-1)^(n - Omega(n)) * (d/n)        (d/n) = Kronecker symbol
// for the discriminants of Sun's Conjecture 1.3, d = -4, -7, -8, 5, -3, -11, 24, 28, plus d = 8,
// over EVERY integer x in [1, N], with exact 64-bit arithmetic.
//
// Method: parallel segmented sieve for Omega(n) mod 2 (same pattern as the conjecture-attack
// skeleton chunked_walk_omp.c). Each thread handles chunks of 2^22 numbers and records, per d,
// the chunk total and the min and max of the running sum inside the chunk. A sequential pass then
// recovers exact S_d at every chunk end, the global extremes, and for each d the FIRST chunk at or
// beyond Sun's threshold in which the conjectured sign fails (the chunk minimum/maximum is attained,
// so the chunk-level test is exact). The first chunk [1, 2^22] contains every threshold and is NOT
// tested here; small_check.py covers [1, 10^7] exhaustively.
//
// Output (stdout): per-d summary lines. With a second argument FILE, also writes S_d at every
// chunk end (x, S_-4, S_-7, S_-8, S_8, S_5, S_-3, S_-11, S_24, S_28) for plotting/cross-checks.
//
// Build: gcc -O3 -march=native -fopenmp -o scan_twisted scan_twisted.c -lm
// Run:   ./scan_twisted N [chunk_values.txt]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>

#define ND 9
// d = -8 is Sun's literal statement (it fails at x = 3); d = 8 is the probable intended one.
static const int D[ND]      = {-4, -7, -8, 8, 5, -3, -11, 24, 28};
static const int SIGN[ND]   = {-1, -1, -1, -1, +1, +1, +1, -1, -1};    // conjectured sign of S_d(x)
static const int64_t THR[ND]= {1, 1, 1, 1, 11, 406759, 771862, 90601, 629819};  // claim holds for x >= THR
static int Q[ND];             // modulus |d|
static int8_t *CHI[ND];       // CHI[k][r] = (d/n) for n = r mod |d|

// Kronecker symbol (a/n) for n >= 1
static int kronecker(long a, long n){
  int r = 1;
  while (n % 2 == 0) {                 // (a/2) = 0 if a even, 1 if a = +-1 mod 8, -1 if a = +-3 mod 8
    n /= 2;
    if (a % 2 == 0) return 0;
    long m = ((a % 8) + 8) % 8; if (m == 3 || m == 5) r = -r;
  }
  // now n odd: Jacobi symbol (a/n)
  a %= n; if (a < 0) a += n;
  while (a) {
    while (a % 2 == 0) { a /= 2; long m = n % 8; if (m == 3 || m == 5) r = -r; }
    long t = a; a = n; n = t;
    if (a % 4 == 3 && n % 4 == 3) r = -r;
    a %= n;
  }
  return n == 1 ? r : 0;
}

int main(int argc, char **argv){
  uint64_t N = strtoull(argv[1], 0, 10), CH = 1ull << 22, nch = (N + CH - 1) / CH;
  for (int k = 0; k < ND; k++) {
    Q[k] = abs(D[k]); CHI[k] = malloc(Q[k]);
    for (int r = 0; r < Q[k]; r++) CHI[k][r] = (int8_t)kronecker(D[k], r == 0 ? Q[k] : r);
    // sanity: periodicity check on a few n
    for (long n = 1; n < 2000; n++) if (kronecker(D[k], n) != CHI[k][n % Q[k]]) { printf("period fail d=%d n=%ld\n", D[k], n); return 1; }
  }
  uint32_t sq = (uint32_t)sqrt((double)N) + 2;
  char *comp = calloc(sq + 1, 1); uint32_t *pr = malloc(4 * (sq + 1)); int np = 0;
  for (uint32_t i = 2; i <= sq; i++) if (!comp[i]) { pr[np++] = i; for (uint64_t j = (uint64_t)i * i; j <= sq; j += i) comp[j] = 1; }
  int64_t *tot = malloc(8 * nch * ND), *mn = malloc(8 * nch * ND), *mx = malloc(8 * nch * ND);
  uint64_t *amn = malloc(8 * nch * ND), *amx = malloc(8 * nch * ND);
  #pragma omp parallel
  {
    uint64_t *part = malloc(CH * 8);
    uint8_t *om = malloc(CH);
    #pragma omp for schedule(dynamic, 1)
    for (uint64_t c = 0; c < nch; c++) {
      uint64_t L = c * CH + 1, R = L + CH - 1; if (R > N) R = N; uint64_t len = R - L + 1;
      for (uint64_t i = 0; i < len; i++) { part[i] = 1; om[i] = 0; }
      for (int t = 0; t < np; t++) {
        uint64_t p = pr[t]; if (p * p > R) break;
        for (uint64_t pk = p; pk <= R; pk *= p) {
          for (uint64_t v = ((L + pk - 1) / pk) * pk; v <= R; v += pk) { om[v - L]++; part[v - L] *= p; }
          if (pk > R / p) break;
        }
      }
      int64_t e[ND], m[ND], M[ND]; uint64_t am[ND], aM[ND]; int r[ND];
      for (int k = 0; k < ND; k++) { e[k] = 0; m[k] = INT64_MAX; M[k] = INT64_MIN; am[k] = aM[k] = 0; r[k] = (int)(L % Q[k]); }
      for (uint64_t i = 0; i < len; i++) {
        uint64_t n = L + i;
        int omega = om[i] + (part[i] != n);
        int s = ((n ^ (uint64_t)omega) & 1) ? -1 : 1;          // (-1)^(n - Omega(n))
        for (int k = 0; k < ND; k++) {
          e[k] += s * CHI[k][r[k]];
          if (++r[k] == Q[k]) r[k] = 0;
          if (e[k] < m[k]) { m[k] = e[k]; am[k] = n; }
          if (e[k] > M[k]) { M[k] = e[k]; aM[k] = n; }
        }
      }
      for (int k = 0; k < ND; k++) { tot[c*ND+k] = e[k]; mn[c*ND+k] = m[k]; mx[c*ND+k] = M[k]; amn[c*ND+k] = am[k]; amx[c*ND+k] = aM[k]; }
    }
  }
  FILE *fo = argc > 2 ? fopen(argv[2], "w") : NULL;
  int64_t S[ND] = {0}, gmin[ND], gmax[ND]; uint64_t agmin[ND], agmax[ND]; int64_t firstfail[ND];
  double nmin[ND], nmax[ND]; uint64_t anmin[ND], anmax[ND];   // extremes of S/sqrt(x) at chunk ends, x >= 1e6
  for (int k = 0; k < ND; k++) { gmin[k] = INT64_MAX; gmax[k] = INT64_MIN; firstfail[k] = -1; nmin[k] = 1e300; nmax[k] = -1e300; }
  for (uint64_t c = 0; c < nch; c++) {
    uint64_t L = c * CH + 1, R = L + CH - 1; if (R > N) R = N;
    for (int k = 0; k < ND; k++) {
      int64_t lo = S[k] + mn[c*ND+k], hi = S[k] + mx[c*ND+k];
      if (lo < gmin[k]) { gmin[k] = lo; agmin[k] = amn[c*ND+k]; }
      if (hi > gmax[k]) { gmax[k] = hi; agmax[k] = amx[c*ND+k]; }
      // can the conjectured sign fail inside this chunk at some x >= THR?  (chunk-level test; exact via rescan)
      if (firstfail[k] < 0 && R >= (uint64_t)THR[k]) {
        int bad = SIGN[k] > 0 ? (lo <= 0) : (hi >= 0);
        if (bad && L >= (uint64_t)THR[k]) {
          firstfail[k] = (int64_t)L;
          printf("CANDIDATE_FAIL d=%d chunk_start=%llu S_before=%lld chunk_min=%lld chunk_max=%lld\n", D[k],
                 (unsigned long long)L, (long long)S[k], (long long)lo, (long long)hi);
        }
      }
      S[k] += tot[c*ND+k];
      if (R >= 1000000) { double v = S[k] / sqrt((double)R); if (v < nmin[k]) { nmin[k] = v; anmin[k] = R; } if (v > nmax[k]) { nmax[k] = v; anmax[k] = R; } }
    }
    if (fo) { fprintf(fo, "%llu", (unsigned long long)R); for (int k = 0; k < ND; k++) fprintf(fo, " %lld", (long long)S[k]); fprintf(fo, "\n"); }
  }
  if (fo) fclose(fo);
  printf("N=%llu\n", (unsigned long long)N);
  for (int k = 0; k < ND; k++)
    printf("d=%4d S(N)=%lld  min=%lld at %llu  max=%lld at %llu  S/sqrt(x) at chunk ends (x>=1e6): [%.5f at %llu, %.5f at %llu]  %s\n",
           D[k], (long long)S[k], (long long)gmin[k], (unsigned long long)agmin[k], (long long)gmax[k], (unsigned long long)agmax[k],
           nmin[k], (unsigned long long)anmin[k], nmax[k], (unsigned long long)anmax[k],
           firstfail[k] < 0 ? "no failure for x in [2^22+1, N]" : "FAILS at some x >= threshold (first such chunk printed above)");
  return 0;
}

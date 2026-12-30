// direct_check.c: direct verification of Axler's Conjecture 3.4 for every prime p_n <= N.
//
//   D(n) = log p_n - theta(p_n)/n  >  1 + 1/log p_n + 3/log^2 p_n      (claimed for all n >= 264)
//
// Method: single-threaded segmented sieve of Eratosthenes; theta(p_n) = sum_{k<=n} log p_k is
// accumulated in long double (x87 80-bit, 64-bit mantissa) with Kahan compensation. For every n
// the margin m(n) = D(n) - (1 + 1/L + 3/L^2), L = log p_n, is evaluated in long double.
// Reported: every n < 264 with m(n) <= 0 (expected: the failures below 264), every n >= 264 with
// m(n) <= TOL (should be none), the minimum over n >= 264 of m(n) and of m(n)*L^3 (Axler's
// Prop. 2.1 predicts m(n)*L^3 -> 13), and pi(x), theta(x) at x = 10^k (pi checks against OEIS A006880).
//
// Floating-point error: |error in theta(p_n)| < 1e-6 for p_n <= 1e10 (Kahan sum of < 5e8 terms,
// each logl correct to ~1e-18 relative), so |error in m(n)| < 1e-14, far below the observed
// minimum margin (printed). TOL = 1e-12 flags anything that is not clearly positive.
//
// Build: gcc -O3 -march=native -o direct_check direct_check.c -lm
// Run:   ./direct_check 10000000000
#define __USE_MINGW_ANSI_STDIO 1   // long double printf on MinGW
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

#define SEG (1u << 22)
#define TOL 1e-12L

int main(int argc, char **argv) {
  uint64_t N = argc > 1 ? strtoull(argv[1], 0, 10) : 1000000000ULL;
  uint64_t r = (uint64_t)sqrtl((long double)N) + 2;
  // base primes up to r
  char *small = calloc(r + 1, 1);
  uint32_t *bp = malloc(sizeof(uint32_t) * (r / 2 + 10)); size_t nb = 0;
  for (uint64_t i = 2; i <= r; i++) if (!small[i]) { bp[nb++] = (uint32_t)i; for (uint64_t j = i * i; j <= r; j += i) small[j] = 1; }
  unsigned char *seg = malloc(SEG);
  long double th = 0.0L, c = 0.0L;    // Kahan sum
  uint64_t n = 0, next_pow = 10;
  long double minm = 1e9L, minmL3 = 1e9L; uint64_t argminm = 0, argminmL3 = 0;
  long double minm_after = 1e9L; uint64_t arg_after = 0;   // min of m(n)*L^3 for p_n >= 1e6
  uint64_t bad = 0, lastfail = 0;
  for (uint64_t lo = 0; lo <= N; lo += SEG) {
    uint64_t hi = lo + SEG - 1; if (hi > N) hi = N;
    memset(seg, 1, hi - lo + 1);
    if (lo == 0) { seg[0] = 0; if (hi >= 1) seg[1] = 0; }
    for (size_t k = 0; k < nb; k++) {
      uint64_t p = bp[k]; if (p * p > hi) break;
      uint64_t s = (lo + p - 1) / p * p; if (s < p * p) s = p * p;
      for (uint64_t j = s; j <= hi; j += p) seg[j - lo] = 0;
    }
    for (uint64_t x = lo; x <= hi; x++) {
      while (x >= next_pow && next_pow <= N) {   // checkpoint at 10^k (value before adding x)
        printf("pi(%llu) = %llu   theta = %.6Lf\n", (unsigned long long)next_pow, (unsigned long long)n, th);
        next_pow *= 10;
      }
      if (!seg[x - lo]) continue;
      n++;
      long double L = logl((long double)x);
      long double y = L - c; long double t = th + y; c = (t - th) - y; th = t;
      long double m = L - th / (long double)n - 1.0L - 1.0L / L - 3.0L / (L * L);
      if (n < 264) { if (m <= 0) { lastfail = n; } continue; }
      if (m <= TOL) { bad++; if (bad < 20) printf("FAIL/near n=%llu p=%llu m=%.3Le\n", (unsigned long long)n, (unsigned long long)x, m); }
      if (m < minm) { minm = m; argminm = n; }
      long double mL3 = m * L * L * L;
      if (mL3 < minmL3) { minmL3 = mL3; argminmL3 = n; }
      if (x >= 1000000 && mL3 < minm_after) { minm_after = mL3; arg_after = n; }
    }
  }
  printf("N = %llu, pi(N) = %llu, theta(N) = %.6Lf\n", (unsigned long long)N, (unsigned long long)n, th);
  printf("largest n < 264 with m(n) <= 0: %llu\n", (unsigned long long)lastfail);
  printf("n >= 264 with m(n) <= %.0Le: %llu\n", TOL, (unsigned long long)bad);
  printf("min m(n) over n>=264: %.6Le at n=%llu\n", minm, (unsigned long long)argminm);
  printf("min m(n)*L^3 over n>=264: %.6Lf at n=%llu\n", minmL3, (unsigned long long)argminmL3);
  printf("min m(n)*L^3 over p_n>=1e6: %.6Lf at n=%llu\n", minm_after, (unsigned long long)arg_after);
  return 0;
}

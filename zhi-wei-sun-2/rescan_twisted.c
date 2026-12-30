// rescan_twisted.c: exact sequential walk of S_d(x) = sum_{n<=x} (-1)^(n-Omega(n)) (d/n) over [L, R],
// starting from a known value S_d(L-1). Prints the first x in [L, R] where the conjectured sign fails
// (S <= 0 if sign = +1, S >= 0 if sign = -1), plus S at x-1, x, x+1, the first STRICT failure
// (S < 0, resp. S > 0), and S(R) for cross-checking.
//
// Used to locate the exact first counterexample inside the chunk flagged by scan_twisted.c.
// S_d(L-1) must come from another computation (scan_twisted chunk totals or sublinear_twisted.c).
//
// Build: gcc -O2 -o rescan_twisted rescan_twisted.c -lm
// Run:   ./rescan_twisted L R d S_before sign          e.g. ./rescan_twisted 9848225793 9852420096 -3 1696 1
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

static int kronecker(long a, long n){   // Kronecker symbol (a/n), n >= 1
  int r = 1;
  while (n % 2 == 0) { n /= 2; if (a % 2 == 0) return 0; long m = ((a % 8) + 8) % 8; if (m == 3 || m == 5) r = -r; }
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
  uint64_t L = strtoull(argv[1], 0, 10), R = strtoull(argv[2], 0, 10);
  int d = atoi(argv[3]); int64_t S = strtoll(argv[4], 0, 10); int sign = atoi(argv[5]);
  int q = abs(d); int8_t *chi = malloc(q);
  for (int r = 0; r < q; r++) chi[r] = (int8_t)kronecker(d, r == 0 ? q : r);
  uint64_t len = R - L + 1, sq = (uint64_t)sqrt((double)R) + 2;
  char *comp = calloc(sq + 1, 1);
  uint64_t *part = malloc(len * 8); uint8_t *om = malloc(len);
  for (uint64_t i = 0; i < len; i++) { part[i] = 1; om[i] = 0; }
  for (uint64_t p = 2; p <= sq; p++) {
    if (comp[p]) continue;
    for (uint64_t j = p * p; j <= sq; j += p) comp[j] = 1;
    for (uint64_t pk = p; pk <= R; pk *= p) {
      for (uint64_t v = ((L + pk - 1) / pk) * pk; v <= R; v += pk) { om[v - L]++; part[v - L] *= p; }
      if (pk > R / p) break;
    }
  }
  int found = 0, found2 = 0; int64_t prev = S;
  for (uint64_t i = 0; i < len; i++) {
    uint64_t n = L + i;
    int omega = om[i] + (part[i] != n);
    int s = ((n ^ (uint64_t)omega) & 1) ? -1 : 1;
    prev = S;
    S += s * chi[n % q];
    if (!found && (sign > 0 ? S <= 0 : S >= 0)) {
      // next value, for display
      int64_t next = S;
      if (i + 1 < len) { uint64_t n1 = n + 1; int o1 = om[i + 1] + (part[i + 1] != n1); next = S + ((((n1 ^ (uint64_t)o1) & 1) ? -1 : 1) * chi[n1 % q]); }
      printf("FIRST_FAIL d=%d x=%llu  S(x-1)=%lld S(x)=%lld S(x+1)=%lld  Omega(x)=%d\n", d, (unsigned long long)n,
             (long long)prev, (long long)S, (long long)next, omega);
      found = 1;
    }
    if (!found2 && (sign > 0 ? S < 0 : S > 0)) {
      printf("FIRST_STRICT_FAIL d=%d x=%llu  S(x-1)=%lld S(x)=%lld\n", d, (unsigned long long)n, (long long)prev, (long long)S);
      found2 = 1;
    }
  }
  printf("S_%d(%llu) = %lld\n", d, (unsigned long long)R, (long long)S);
  if (!found) printf("no failure in [%llu, %llu]\n", (unsigned long long)L, (unsigned long long)R);
  return 0;
}

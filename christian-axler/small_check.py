"""small_check.py: raw-definition check of Axler's Conjecture 3.4 for small n, in 60-digit arithmetic.

    D(n) = log p_n - theta(p_n)/n,   claim: D(n) > 1 + 1/log p_n + 3/log^2 p_n  for all n >= 264.

Independent of direct_check.c: primes from sympy.primerange, logs and sums in mpmath at 60 digits.
Prints every n <= NMAX where the inequality fails, the margin at a few n (for the examples in
CONJECTURE.md), and the minimum of margin*L^3 over 264 <= n <= NMAX.

Usage: python small_check.py [NMAX]      (default 100000; about 1 minute)
"""
import sys
from mpmath import mp, mpf, log
from sympy import primerange

mp.dps = 60
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
theta = mpf(0)
fails = []
show = {1, 2, 10, 100, 262, 263, 264, 265, 1000, 10000, 100000}
minr, argr = None, None
n = 0
for p in primerange(2, 10**8):
    n += 1
    if n > NMAX:
        break
    L = log(p)
    theta += L
    D = L - theta / n
    bound = 1 + 1 / L + 3 / L**2
    m = D - bound
    if m <= 0:
        fails.append(n)
    if n in show:
        print(f"n={n} p_n={p} theta={mp.nstr(theta, 15)} D(n)={mp.nstr(D, 12)} bound={mp.nstr(bound, 12)} margin={mp.nstr(m, 6)}")
    if n >= 264:
        r = m * L**3
        if minr is None or r < minr:
            minr, argr = r, n
print("failures (n <= %d):" % NMAX, fails if len(fails) < 300 else (len(fails), fails[:20], fails[-5:]))
print("number of failures:", len(fails), " largest:", max(fails) if fails else None)
print("min margin*L^3 over 264<=n<=%d: %s at n=%d" % (NMAX, mp.nstr(minr, 10), argr))

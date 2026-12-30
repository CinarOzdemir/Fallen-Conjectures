"""Exact first n with a^n + s*n == r (mod m), for prime m not dividing a, via the CRT.

Let l = ord_m(a).  Since m is prime and l | m-1, gcd(l, m) = 1.  Write n = t (mod l) with
0 <= t < l.  Then a^n == a^t, so the congruence a^n + s*n == r (mod m) becomes
n == s*(r - a^t) (mod m) together with n == t (mod l), which has exactly one solution n_t
in [1, m*l] by the CRT.  The smallest positive solution of the original congruence is
min_t n_t.  The script prints l, that minimum, and the bound 2p_m - 3 of the conjecture,
and cross-checks the minimum by direct iteration.

usage: python crt_first_hit.py m a s r     e.g.  python crt_first_hit.py 619 184 -1 336
"""
import sys
from sympy import prime, n_order, isprime
from sympy.ntheory.modular import crt

m, a, s, r = map(int, sys.argv[1:5])
assert isprime(m) and a % m
l = n_order(a, m)
sols = []
for t in range(l):
    target = (s * (r - pow(a, t, m))) % m
    n, mod = crt([m, l], [target, t])
    n = int(n) % (m * l)
    if n == 0:
        n = m * l
    sols.append((n, t))
first, t0 = min(sols)
T = 2 * prime(m) - 3
print(f"m={m} a={a} sign={s:+d} r={r}: ord_m(a) = {l}, p_m = {prime(m)}, 2p_m-3 = {T}")
print(f"smallest n with a^n {'+' if s > 0 else '-'} n == r (mod m): n = {first} (n == {t0} mod {l})")
print("sorted smallest five CRT solutions:", sorted(sols)[:5])
# direct cross-check
x = 1
for n in range(1, first + 1):
    x = x * a % m
    if (x + s * n - r) % m == 0:
        print(f"direct iteration: first hit at n = {n}", "(agrees)" if n == first else "(DISAGREES)")
        break
print("first hit > 2p_m - 3 :", first > T)

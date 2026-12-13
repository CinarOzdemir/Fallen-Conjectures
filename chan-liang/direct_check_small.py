"""
Sanity check of the reduction used in c52.c: compute gcd B1(n) directly, with exact
binomial coefficients, for every odd non-prime-power n < 1200, and compare with n*p.
Expected output: no exceptions (the first counterexample is n = 4782975).
Run: python3 direct_check_small.py   (needs sympy)
"""
from math import comb, gcd
from sympy import factorint


def is_prime_power(n):
    return len(factorint(n)) == 1


def largest_prime_power(n):
    m = n
    while not is_prime_power(m):
        m -= 1
    return m, list(factorint(m))[0]


bad = []
for n in range(3, 1200, 2):
    if is_prime_power(n):
        continue
    pe, p = largest_prime_power(n)
    b = n - pe
    g = 0
    for k in range(b + 1, pe):
        if gcd(k, n) == 1:
            g = gcd(g, comb(n, k))
    if g != n * p:
        bad.append((n, g, n * p))
print("odd non-prime-power n < 1200 with gcd B1(n) != n*p:", bad)

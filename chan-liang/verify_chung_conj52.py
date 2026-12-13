"""
Counterexample to Conjecture 5.2 of C.-L. Chung, "On the greatest common divisor of
central binomial coefficients with coprime lower and upper indices", arXiv:2612.11603v1 (7 Dec 2026).

Conjecture 5.2: for every odd n > 2 that is not a prime power, gcd B1(n) = n*p, where
  p^e = largest prime power <= n,  b(n) = n - p^e,
  B1(n) = { C(n,k) : b(n) < k < n - b(n), gcd(n,k) = 1 }.

Counterexample: n = 3^14 + 6 = 4782975 = 3 * 5^2 * 63773.
  p^e = 3^14 + 2 = 4782971 (prime), b(n) = 4, and gcd B1(n) = 3 * n * p.

This script recomputes gcd B1(n) prime by prime with Legendre's formula, over every k in the band.
Run: python3 verify_chung_conj52.py   (needs numpy and sympy; about a minute)
"""
import numpy as np
from sympy import factorint, isprime, primerange, perfect_power

n = 3**14 + 6
assert n % 2 == 1 and len(factorint(n)) > 1           # odd, not a prime power

def is_prime_power(m):
    if isprime(m):
        return True
    r = perfect_power(m)
    return bool(r) and isprime(r[0])

pe = n
while not is_prime_power(pe):
    pe -= 1
p = list(factorint(pe))[0]
b = n - pe
print(f"n = {n} = {factorint(n)}, p^e = {pe}, p = {p}, b(n) = {b}")

k = np.arange(b + 1, n - b, dtype=np.int64)
coprime = np.ones(len(k), bool)
for q in factorint(n):
    coprime &= (k % q) != 0
k = k[coprime]
print(f"|B1(n)| = {len(k)}")

def v_fact(m, q):                                       # v_q(m!) by Legendre
    s = np.zeros_like(m)
    qq = q
    while qq <= n:
        s += m // qq
        qq *= q
    return s

gcd_fact = {}
nn = np.array([n], dtype=np.int64)
for q in primerange(2, n + 1):
    # quick exit: most primes fail on the first few k
    v = int(v_fact(nn, q)[0]) - v_fact(k[:64], q) - v_fact(n - k[:64], q)
    if v.min() == 0:
        continue
    v = int(v_fact(nn, q)[0]) - v_fact(k, q) - v_fact(n - k, q)
    if v.min() > 0:
        gcd_fact[q] = int(v.min())

print("gcd B1(n) =", gcd_fact)
print("n*p       =", factorint(n * p))
g = 1
for q, e in gcd_fact.items():
    g *= q**e
print("gcd B1(n) / (n*p) =", g // (n * p), " (Conjecture 5.2 predicts 1)")

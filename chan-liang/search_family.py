"""
Targeted search for counterexamples to Chung's Conjecture 5.2 (arXiv:2612.11603).

Family: n = 3^A + 3^C + 3 with A > C >= 1, so n - 1 = 3^A + 3^C + 2 has only three
nonzero base-3 digits. Such an n is a counterexample whenever
  (1) P = 3^A + 2 is a prime power (then p^e = P and p != 3),
  (2) no prime power lies in (P, n],
  (3) gcd(3^A + 1, 3^C + 2) > 1.
See SOLUTION.md for the proof. This script lists the A, C that satisfy (1)-(3).

Note: sympy's isprime is deterministic below 2^64 and a strong probable-prime (BPSW)
test above that, so for large A the primality of 3^A + 2 is "probable" only.
Run: python3 search_family.py   (needs sympy)
"""
from math import gcd
from sympy import isprime, perfect_power


def is_prime_power(m):
    if isprime(m):
        return True
    r = perfect_power(m)
    return bool(r) and isprime(r[0])


hits = []
for A in range(2, 400):
    P = 3**A + 2
    if not is_prime_power(P):
        continue
    for C in range(1, A):
        if gcd(3**A + 1, 3**C + 2) == 1:
            continue
        n = 3**A + 3**C + 3
        if any(is_prime_power(m) for m in range(P + 1, n + 1)):
            continue
        hits.append((A, C, n))
        shown = n if n < 10**20 else f"({len(str(n))} digits)"
        print(f"A={A} C={C} n={shown}")
    if len(hits) >= 6:
        break

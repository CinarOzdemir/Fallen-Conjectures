"""certificate.py -- exact facts about the counterexample to Sun's Conjecture 2.4(ii) at a = -3, n = 754589.
Prints: primality and factorisation of p-1 for p_n = 51459203 and p_{n+1} = 51460433; the order test showing that
-1, -2 are not and -3 is a primitive root; every prime strictly between them with its largest negative primitive root;
the exact comparison p_{n+1}^n versus p_n^(n+1); 50-digit values of p_n^(1+1/n) and of the ratio gap/allowed.
usage: python certificate.py"""
from sympy import isprime, factorint, primerange, is_primitive_root, n_order
import mpmath as mp
mp.mp.dps = 50
n, pn, pn1 = 754589, 51459203, 51460433
for p in (pn, pn1):
    f = factorint(p - 1)
    print(f"p = {p}: prime = {isprime(p)}; p-1 = {f}")
    for b in (1, 2, 3):
        g = p - b
        print(f"   ord(-{b} mod p) = {n_order(g, p)}  (p-1 = {p-1});  checks g^((p-1)/r) mod p for r|p-1:",
              {r: pow(g, (p - 1) // r, p) for r in f})
inside = list(primerange(pn + 1, pn1))
print(f"{len(inside)} primes strictly between p_n and p_(n+1):")
for p in inside:
    b = 1
    while not is_primitive_root(p - b, p): b += 1
    print(f"   {p}: largest negative primitive root = -{b}")
print("exact: p_(n+1)^n >= p_n^(n+1) is", pn1**n >= pn**(n + 1))
bound = mp.power(pn, 1 + mp.mpf(1) / n)
print("p_n^(1+1/n) =", mp.nstr(bound, 20), "; p_(n+1) - p_n^(1+1/n) =", mp.nstr(pn1 - bound, 15))
print("gap =", pn1 - pn, "; allowed p_n(p_n^(1/n)-1) =", mp.nstr(bound - pn, 15), "; ratio =", mp.nstr((pn1 - pn) / (bound - pn), 10))
print("(n+1)*log(p_n) - n*log(p_(n+1)) =", mp.nstr((n + 1) * mp.log(pn) - n * mp.log(pn1), 20))

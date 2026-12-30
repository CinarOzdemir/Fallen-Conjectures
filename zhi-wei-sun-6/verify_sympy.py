"""verify_sympy.py -- independent check of the counterexample m = 488603 to Sun's Conjecture 4.8(ii)
(arXiv:1309.1679): "for m > 2 there is n < 2m with (m+n) | phi(m)*sigma(n)".
Method (independent of scan_conj48ii.c): phi(m) from sympy.totient, sigma(n) from sympy.divisor_sigma
(factorisation based), exact Python integers.  Checks every n = 1..2m-1 and continues to the least n that works.
usage: python verify_sympy.py [m]      (default m = 488603)
"""
import sys, time
from sympy import totient, divisor_sigma, factorint, isprime
m = int(sys.argv[1]) if len(sys.argv) > 1 else 488603
t0 = time.time()
f = int(totient(m))
print(f"m = {m} = {factorint(m)}, isprime(m) = {isprime(m)}")
print(f"phi(m) = {f} = {factorint(f)}")
n = 1
while (f * int(divisor_sigma(n))) % (m + n) != 0:
    n += 1
print(f"least n with (m+n) | phi(m)*sigma(n): n = {n}   (2m = {2*m}; n >= 2m: {n >= 2*m})")
s = int(divisor_sigma(n))
print(f"n = {factorint(n)}, sigma(n) = {s} = {factorint(s)}")
print(f"m+n = {m+n} = {factorint(m+n)}, phi(m)*sigma(n) = {f*s} = (m+n) * {f*s//(m+n)}")
print(f"time {time.time()-t0:.1f} s")

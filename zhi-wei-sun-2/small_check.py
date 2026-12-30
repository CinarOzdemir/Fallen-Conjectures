"""small_check.py: independent exact check of Sun's Conjecture 1.3 for x <= N (default 10^7).

Computes Omega(n) with a smallest-prime-factor sieve (numpy), the Kronecker symbol with sympy
(not with the C code's own routine), and walks S_d(x) for every x <= N. For each d it prints the
LAST x <= N at which the conjectured sign fails, which should be Sun's threshold minus one if the
reading of the statement is right, and S_d at a few checkpoints for cross-checking the C programs.

Run: python small_check.py [N]
"""
import sys
import numpy as np
from sympy.ntheory import legendre_symbol
from sympy import jacobi_symbol

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**7
DS = [-4, -7, -8, 8, 5, -3, -11, 24, 28]   # 8 added: Sun's '-8' looks like a typo for 8
SIGN = {-4: -1, -7: -1, -8: -1, 8: -1, 5: 1, -3: 1, -11: 1, 24: -1, 28: -1}
THR = {-4: 1, -7: 1, -8: 1, 8: 1, 5: 11, -3: 406759, -11: 771862, 24: 90601, 28: 629819}


def kron(a, n):
    """Kronecker symbol (a/n), n >= 1, via sympy's Jacobi symbol plus the rule for 2."""
    r = 1
    while n % 2 == 0:
        n //= 2
        if a % 2 == 0:
            return 0
        if a % 8 in (3, 5):
            r = -r
    if n == 1:
        return r
    return r * jacobi_symbol(a % n, n)


# Omega(n) via smallest prime factor sieve
spf = np.zeros(N + 1, dtype=np.int32)
for p in range(2, int(N**0.5) + 1):
    if spf[p] == 0:
        idx = np.arange(p * p, N + 1, p)
        sel = idx[spf[idx] == 0]
        spf[sel] = p
om = np.zeros(N + 1, dtype=np.int8)
for n in range(2, N + 1):
    p = spf[n]
    om[n] = 1 if p == 0 else om[n // p] + 1
n = np.arange(N + 1, dtype=np.int64)
sgn = np.where(((n - om.astype(np.int64)) % 2) == 0, 1, -1)
sgn[0] = 0
checkpoints = [10, 100, 1000, 10**4, 10**5, 10**6, 10**7, 2 * 10**7, 10**8]
for d in DS:
    q = abs(d)
    table = np.array([kron(d, r if r else q) for r in range(q)], dtype=np.int64)
    chi = table[n % q]
    chi[0] = 0
    S = np.cumsum(sgn * chi)
    bad = (S <= 0) if SIGN[d] > 0 else (S >= 0)
    bad[0] = False
    badx = np.nonzero(bad)[0]
    below = badx[badx < THR[d]]
    above = badx[badx >= THR[d]]
    lastbelow = int(below[-1]) if len(below) else None
    first = int(above[0]) if len(above) else None
    cps = " ".join(f"S({c})={int(S[c])}" for c in checkpoints if c <= N)
    print(f"d={d:4d} threshold={THR[d]:7d} last failure below threshold: {lastbelow}  "
          f"first failure at/after threshold: {first}"
          + (f" (S={int(S[first])}, S(x-1)={int(S[first-1])})" if first else "")
          + f"  #failing x in [threshold, N]: {len(above)}")
    print(f"        {cps}")

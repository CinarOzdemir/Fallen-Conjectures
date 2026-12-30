"""bias_constants.py: the sqrt(x) drift term of S_d(x) for each d in Sun's Conjecture 1.3.

Dirichlet series (proof in SOLUTION.md):
    sum_n (-1)^(n-Omega(n)) chi(n) n^-s = -(1 + 2 chi(2) 2^-s) * zeta(2s) * prod_{p | d} (1 - p^-2s) / L(s, chi),
with chi = (d/.). The pole of zeta(2s) at s = 1/2 gives the drift term B_d * sqrt(x) with
    B_d = -(1 + sqrt(2) chi(2)) * prod_{p | d} (1 - 1/p) / L(1/2, chi).
Prints L(1/2, chi), B_d and, for comparison, the mean of S_d(x)/sqrt(x) over chunk ends in a
chunk-values file from scan_twisted.c (log-weighted: chunk ends are equally spaced in x, so we
weight by 1/x to average over log x).

Run: python bias_constants.py [chunk_values_file]
"""
import sys
import mpmath as mp
from sympy import primefactors
from sympy.functions.combinatorial.numbers import kronecker_symbol as K

mp.mp.dps = 30
DS = [-4, -7, -8, 8, 5, -3, -11, 24, 28]
SUN_SIGN = {-4: -1, -7: -1, -8: -1, 8: -1, 5: 1, -3: 1, -11: 1, 24: -1, 28: -1}
B = {}
for d in DS:
    q = abs(d)
    chi = [int(K(d, r)) for r in range(q)]          # chi[r] = (d/r); chi[0] = 0
    L = mp.dirichlet(mp.mpf(1) / 2, chi)
    c2 = int(K(d, 2))
    prod = mp.mpf(1)
    for p in primefactors(q):
        prod *= (1 - mp.mpf(1) / p)
    B[d] = -(1 + mp.sqrt(2) * c2) * prod / L
    print(f"d={d:4d} chi(2)={c2:+d} L(1/2,chi)={mp.nstr(L, 12):>16}  B_d={mp.nstr(B[d], 10):>14}  "
          f"Sun's sign {SUN_SIGN[d]:+d}  {'agrees' if mp.sign(B[d]) == SUN_SIGN[d] else 'DISAGREES'}")
if len(sys.argv) > 1:
    cols = {d: i + 1 for i, d in enumerate(DS)}
    acc = {d: 0.0 for d in DS}; w = 0.0
    for line in open(sys.argv[1]):
        a = line.split(); x = int(a[0])
        if x < 10**6:
            continue
        wt = 1.0 / x; w += wt
        for d in DS:
            acc[d] += wt * int(a[cols[d]]) / x**0.5
    print("log-averaged S_d(x)/sqrt(x) over chunk ends x >= 1e6 in", sys.argv[1])
    for d in DS:
        print(f"d={d:4d} mean={acc[d] / w: .4f}   B_d={float(B[d]): .4f}")

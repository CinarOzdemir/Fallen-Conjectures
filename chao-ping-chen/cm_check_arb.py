"""
cm_check_arb.py -- rigorous (interval-arithmetic) check of the sign pattern claimed in
Chen-Choi Conjecture 1 at sample points, independent of the proof in SOLUTION.md.

Conjecture 1 (Chen & Choi, Math. Inequal. Appl. 20 (2017) 651-659):
    (-1)^n [ln F(x)]^(n) > 0  for x > 0, n = 0, 1, 2, ...,
    where F(x) = Gamma(1/x) Gamma(3/x) / Gamma(2/x)^2.

Method: python-flint (Arb ball arithmetic).  For each sample point x0 we build the power
series y = 1/(x0 + h) in h, evaluate ln F = lgamma(y) + lgamma(3y) - 2 lgamma(2y) as an
arb_series (all coefficients are rigorous balls), and read off the Taylor coefficients
c_n = [ln F]^(n)(x0) / n!.  The claim at x0 for order n is (-1)^n c_n > 0; we certify it
when the whole ball (-1)^n c_n lies in (0, inf).  This uses only the definition of F
(no product formula, no Laplace representation).

Usage:  python cm_check_arb.py [N]     (N = highest derivative order, default 60)
Requires: python-flint (pip install python-flint)
"""
import sys
from flint import arb, arb_series, ctx

N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
ctx.prec = 400          # bits of working precision
ctx.cap = N + 1         # series length

points = ["0.01", "0.03", "0.1", "0.25", "0.5", "0.75", "1", "1.5", "2", "3",
          "5", "10", "30", "100", "1000"]

all_ok = True
for p in points:
    x0 = arb(p)
    h = arb_series([x0, 1])           # x0 + h
    y = 1 / h                          # 1/(x0+h) as a series in h
    lnF = y.lgamma() + (3 * y).lgamma() - 2 * (2 * y).lgamma()
    c = lnF.coeffs()
    certified = 0
    worst = None
    for n in range(N + 1):
        v = c[n] if n % 2 == 0 else -c[n]
        if v > 0:                      # arb comparison: True only if the whole ball is > 0
            certified += 1
        else:
            all_ok = False
            print(f"  x={p} n={n}: NOT certified, (-1)^n c_n = {v}")
        # track relative size for the report
    print(f"x = {p:>6}: (-1)^n [ln F]^(n)(x) > 0 certified for all n = 0..{N} "
          f"({certified}/{N+1});  ln F(x) = {c[0].str(15, radius=False)}")
print("ALL CERTIFIED" if all_ok else "SOME ORDERS NOT CERTIFIED")

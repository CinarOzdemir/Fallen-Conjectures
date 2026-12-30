"""
interval_proof_middle.py -- computer-assisted step (Step 3) of the proof in SOLUTION.md.

Claim (middle range):  for every u in [1/2, 10],
    T(u) := I_0(u)^2 K_0(u)^2 - (1 - e^{-4u}) / (4 u^2)  >  0.
(The subtracted term equals P_{-1/2}(u) P_{1/2}(u), so T > 0 contradicts log-convexity of
nu -> I_nu(u) K_nu(u) at the midpoint nu = 0 of [-1/2, 1/2].)

Method.  On (0, inf), I_0 is increasing and K_0 is decreasing (from
I_0(u) = (1/pi) int_0^pi cosh(u cos t) dt and K_0(u) = int_0^inf e^{-u cosh t} dt), and
g(u) = (1 - e^{-4u})/(4u^2) = [(1+e^{-2u})/(2u)] [(1-e^{-2u})/(2u)] is decreasing (product
of two positive decreasing factors).  Hence for u in [a, b]:
    I_0(u) K_0(u) >= I_0(a) K_0(b)   and   g(u) <= g(a),
so  I_0(a)^2 K_0(b)^2 - g(a) > 0  implies T > 0 on [a, b].
[1/2, 10] is cut into N equal subintervals and this sufficient condition is certified on each
with Arb ball arithmetic (python-flint) at the exact binary endpoints a, b.

Usage:  python interval_proof_middle.py [N]      (default N = 40000)
Requires: python-flint
"""
import sys
from flint import arb, ctx

ctx.prec = 128
N = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
A, B = arb(1) / 2, arb(10)

bad = []
minmargin = None
for i in range(N):
    a = A + (B - A) * i / N
    b = A + (B - A) * (i + 1) / N
    # a, b are balls of tiny radius; use their lower/upper ends conservatively
    a_lo = arb(a.lower()); b_hi = arb(b.upper())
    lower_P0 = a_lo.bessel_i(0) * b_hi.bessel_k(0)
    g_a = (1 - (-4 * a_lo).exp()) / (4 * a_lo ** 2)
    margin = lower_P0 ** 2 - g_a
    if not (margin > 0):
        bad.append(i)
    else:
        lo = margin.lower()
        if minmargin is None or lo < minmargin[0]:
            minmargin = (lo, i)
print(f"[1/2, 10] split into {N} subintervals of width {9.5/N}")
print(f"certified on {N - len(bad)} of {N}; failures at indices {bad[:10]}")
if minmargin:
    i = minmargin[1]
    print(f"smallest certified margin I0(a)^2 K0(b)^2 - g(a) >= {minmargin[0]} on subinterval {i}: "
          f"[{0.5 + 9.5*i/N}, {0.5 + 9.5*(i+1)/N}]")
print("CERTIFIED: T(u) > 0 for all u in [1/2, 10]" if not bad else "NOT CERTIFIED")

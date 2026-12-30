"""
general_check_arb.py -- rigorous (Arb) sample-point check of the generalisation in
SOLUTION.md: for a_j > 0, real w_j with sum w_j = 0, sum w_j a_j = 0 and
P(s) = sum w_j e^{-a_j s} >= 0 on (0, inf), the function
    x -> sum_j w_j ln Gamma(a_j / x)
is completely monotonic on (0, inf) up to an additive constant (so all derivatives of
order n >= 1 satisfy (-1)^n f^(n) > 0).

Checked instances (derivative orders 1..N at several points):
  * Gurland ratio T(1/x, 5/x)  (kurtosis ratio):  w = (1, 1, -2), a = (1, 5, 3)
  * Gurland ratio T(0.3/x, 7/x):                    w = (1, 1, -2), a = (0.3, 7, 3.65)
  * Gamma(1/x)Gamma(4/x)/(Gamma(2/x)Gamma(3/x)):    w = (1, 1, -1, -1), a = (1, 4, 2, 3)

Usage:  python general_check_arb.py [N]     (default N = 40)
Requires: python-flint
"""
import sys
from flint import arb, arb_series, ctx

N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
ctx.prec = 400
ctx.cap = N + 1

cases = {
    "T(1/x,5/x)": ([1, 1, -2], ["1", "5", "3"]),
    "T(0.3/x,7/x)": ([1, 1, -2], ["0.3", "7", "3.65"]),
    "G(1/x)G(4/x)/(G(2/x)G(3/x))": ([1, 1, -1, -1], ["1", "4", "2", "3"]),
}
ok = True
for name, (w, a) in cases.items():
    for p in ["0.01", "0.1", "0.5", "1", "3", "10", "100"]:
        y = 1 / arb_series([arb(p), 1])
        f = sum((wj * (arb(aj) * y).lgamma() for wj, aj in zip(w, a)), arb_series([0]))
        c = f.coeffs()
        good = all(((c[n] if n % 2 == 0 else -c[n]) > 0) for n in range(1, N + 1))
        ok &= good
        print(f"{name:>28}  x={p:>5}: orders 1..{N} {'certified' if good else 'NOT certified'}")
print("ALL CERTIFIED" if ok else "SOME NOT CERTIFIED")

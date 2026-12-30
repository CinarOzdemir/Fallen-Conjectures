"""
conj2_check_arb.py -- rigorous (Arb ball arithmetic) check of Chen-Choi Conjecture 2 at
sample points:
    [x^(n-1) L(x)]^(n) > 0   for x > 0, n = 0, 1, 2, ...,
    L(x) = ln Gamma(x) + ln Gamma(3x) - 2 ln Gamma(2x) - ln(4/3).
(The paper shows Conjecture 2 is equivalent to Conjecture 1 via its Theorem 3.)

For each x0 and n, the n-th derivative is n! times the coefficient of h^n in
(x0+h)^(n-1) * L(x0+h), computed with python-flint arb_series (rigorous balls).
For n = 0 the quantity is L(x0)/x0.

Usage:  python conj2_check_arb.py [N]      (default N = 40)
Requires: python-flint
"""
import sys
from flint import arb, arb_series, ctx

N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
ctx.prec = 400
ctx.cap = N + 2

ok = True
for p in ["0.001", "0.01", "0.1", "0.3", "1", "2", "5", "20", "100"]:
    x0 = arb(p)
    s = arb_series([x0, 1])
    L = s.lgamma() + (3 * s).lgamma() - 2 * (2 * s).lgamma() - arb(4 / arb(3)).log()
    cnt = 0
    for n in range(N + 1):
        if n == 0:
            v = L.coeffs()[0] / x0
        else:
            pw = arb_series([1])
            for _ in range(n - 1):
                pw = pw * s
            v = (pw * L).coeffs()[n]          # = [x^(n-1) L]^(n)(x0) / n!
        if v > 0:
            cnt += 1
        else:
            ok = False
            print(f"  x={p} n={n}: not certified: {v}")
    print(f"x = {p:>6}: [x^(n-1) L(x)]^(n) > 0 certified for n = 0..{N} ({cnt}/{N+1})")
print("ALL CERTIFIED" if ok else "SOME NOT CERTIFIED")

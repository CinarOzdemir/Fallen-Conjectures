"""
examples.py -- computes the numbers used in the worked examples of CONJECTURE.md and
SOLUTION.md (values and first derivatives of ln F, F(x) = Gamma(1/x)Gamma(3/x)/Gamma(2/x)^2,
and the limiting behaviour), with python-flint ball arithmetic.

Usage:  python examples.py
"""
from flint import arb, arb_series, ctx

ctx.prec = 200
ctx.cap = 4


def lnF_series(x0):
    y = 1 / arb_series([arb(x0), 1])
    return (y.lgamma() + (3 * y).lgamma() - 2 * (2 * y).lgamma()).coeffs()


for x0 in ["1", "2", "0.5", "1000"]:
    c = lnF_series(x0)
    print(f"x = {x0}: lnF = {c[0].str(12)},  F = {c[0].exp().str(12)},  "
          f"-(lnF)' = {(-c[1]).str(12)},  (lnF)'' = {(2*c[2]).str(12)},  -(lnF)''' = {(-6*c[3]).str(12)}")
print("ln(4/3) =", (arb(4) / 3).log().str(15))
print("3 ln 3 - 4 ln 2 =", (3 * arb(3).log() - 4 * arb(2).log()).str(15))
print("1.5 - 2 ln 2 =", (arb(3) / 2 - 2 * arb(2).log()).str(15), "  ln(pi/2) =", (arb.pi() / 2).log().str(15))
# small-x behaviour: x * lnF(x) -> 3 ln 3 - 4 ln 2
for x0 in ["0.01", "0.001"]:
    print(f"x = {x0}: x*lnF(x) = {(arb(x0) * lnF_series(x0)[0]).str(12)}")
# large-x behaviour: x^3 * (-(lnF)'(x)) -> 2 zeta(2) = pi^2/3
for x0 in ["100", "10000"]:
    print(f"x = {x0}: x^3 * (-(lnF)'(x)) = {(-(arb(x0) ** 3) * lnF_series(x0)[1]).str(12)}   pi^2/3 = {(arb.pi()**2/3).str(12)}")

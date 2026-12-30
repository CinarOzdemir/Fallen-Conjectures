"""
turan_check_arb.py -- rigorous (Arb ball arithmetic, python-flint) test of the
Baricz-Ponnusamy conjecture (Proc. AMS 141 (2013) 523-532, closing Conjecture):

    "The function nu -> I_nu(u) K_nu(u) is log-convex on (-1, inf) for all u > 0 fixed."

Log-convexity of nu -> P_nu(u) = I_nu(u) K_nu(u) implies, for every nu and h with
nu - h > -1, the midpoint (Turan-type) inequality

    T(nu, h; u) := P_nu(u)^2 - P_{nu-h}(u) P_{nu+h}(u)  <=  0.

A certified T > 0 is therefore a counterexample.  A certified T < 0 at some point is a
counterexample to the opposite property (log-concavity).

Part (a): nu = 0, h = 1/2, where P_{+-1/2} are elementary:
          P_{-1/2}(u) P_{1/2}(u) = (1 - e^{-4u}) / (4u^2).
Part (b): a grid of (nu, u) with h = 1/4, printing the certified sign of T
          ("?" would mean the enclosure contains 0; none occurs).

Usage:  python turan_check_arb.py
Requires: python-flint
"""
from flint import arb, ctx

ctx.prec = 1024   # 256 bits is not enough for K_0(100): Arb loses ~800 bits to cancellation there


def P(nu, u):
    nu = arb(nu); u = arb(u)
    # scaled versions e^{-u} I_nu(u) and e^{u} K_nu(u): same product, no overflow/underflow
    return u.bessel_i(nu, scaled=True) * u.bessel_k(nu, scaled=True)


def sign(x):
    if x > 0: return "+"
    if x < 0: return "-"
    return "?"


print("(a) nu = 0, h = 1/2:  T = I0(u)^2 K0(u)^2 - (1 - e^{-4u})/(4u^2)")
for u in ["0.5", "1", "1.1", "1.5", "2", "3", "5", "10", "100"]:
    uu = arb(u)
    P0 = P(0, u)
    elem = (1 - (-4 * uu).exp()) / (4 * uu ** 2)
    prod = P("-0.5", u) * P("0.5", u)          # consistency check of the closed form
    T = P0 ** 2 - elem
    print(f"  u={u:>5}: P0={P0.str(12, radius=False)}  P0^2={ (P0**2).str(12, radius=False)}  "
          f"P(-1/2)P(1/2)={elem.str(12, radius=False)} (Bessel: {prod.str(12, radius=False)})  "
          f"T={T.str(6)}  sign {sign(T)}")

print()
print("(b) sign of T(nu, h; u) = P_nu^2 - P_{nu-h} P_{nu+h}   (+ : log-convexity fails, - : log-concavity fails)")
nus = ["-0.5", "-0.25", "0", "0.5", "1", "2", "5", "10"]
us = ["0.001", "0.01", "0.1", "0.3", "0.5", "1", "2", "5", "10", "30"]
h = "0.25"
print("   u \\ nu " + "".join(f"{n:>7}" for n in nus))
for u in us:
    row = []
    for n in nus:
        nu = arb(n); hh = arb(h)
        T = P(nu, u) ** 2 - P(nu - hh, u) * P(nu + hh, u)
        row.append(sign(T))
    print(f"  {u:>7} " + "".join(f"{s:>7}" for s in row))

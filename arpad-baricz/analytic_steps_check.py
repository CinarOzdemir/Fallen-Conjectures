"""
analytic_steps_check.py -- numerical sanity checks (Arb ball arithmetic) of every
elementary inequality used in the hand-proved Steps 2 and 4 of SOLUTION.md.
These checks are not part of the proof; they guard against algebra slips.

Step 2 (0 < u <= 1/2) uses
   I_0(u) <= e^{u^2/4},  K_0(u) <= sqrt(pi/(2u)) e^{-u},  I_1(u) <= (u/2) e^{u^2/4},  u K_1(u) < 1,
   (1+e^{-2u})^2/4 >= (1+e^{-1})^2/4 > R(1/2) >= R(u),  R(u) = (1/2) sqrt(pi/2) u^{3/2} e^{u^2/2-u}.
Step 4 (u >= 10) uses
   K_0(u) >= sqrt(pi/(2u)) e^{-u} (1 - 1/(8u)),
   I_0(u) >= e^u/sqrt(2 pi u) * (1 + 1/(8u) + 9/(128u^2) - eps(u)),
   eps(u) = sqrt(u/pi) (15/32) 2^{3/2} e^{-2u} / (u - 3/4),
   2u I_0(u) K_0(u) > 1.

Usage:  python analytic_steps_check.py
Requires: python-flint
"""
from flint import arb, ctx

ctx.prec = 200
pi = arb.pi()

print("Step 2 checks")
for s_ in ["0.001", "0.01", "0.1", "0.2", "0.3", "0.4", "0.5"]:
    u = arb(s_)
    c1 = u.bessel_i(0) <= (u * u / 4).exp()
    c2 = u.bessel_k(0) <= (pi / (2 * u)).sqrt() * (-u).exp()
    c3 = u.bessel_i(1) <= u / 2 * (u * u / 4).exp()
    c4 = u * u.bessel_k(1) < 1
    R = (pi / 2).sqrt() / 2 * u ** arb(1.5) * (u * u / 2 - u).exp()
    lhs = (1 + (-2 * u).exp()) ** 2 / 4
    true_rhs = u * u * u.bessel_i(1) * u.bessel_k(1) * u.bessel_i(0) * u.bessel_k(0)
    print(f"  u={s_:>5}: I0<=e^(u^2/4) {c1}, K0<=sqrt(pi/2u)e^-u {c2}, I1<=(u/2)e^(u^2/4) {c3}, uK1<1 {c4}; "
          f"(1+e^-2u)^2/4={lhs.str(6, radius=False)} > R(u)={R.str(6, radius=False)} {lhs > R} "
          f"> u^2 P_-1 P_0={true_rhs.str(6, radius=False)} {R > true_rhs}")
half = arb(1) / 2
print("  (1+e^-1)^2/4 =", ((1 + (-1 * arb(1)).exp()) ** 2 / 4).str(8),
      "  R(1/2) =", ((pi / 2).sqrt() / 2 * half ** arb(1.5) * (half * half / 2 - half).exp()).str(8))

print("Step 4 checks")
for s in ["10", "12", "20", "50", "100"]:
    u = arb(s)
    lead_k = (pi / (2 * u)).sqrt() * (-u).exp()
    c1 = u.bessel_k(0) >= lead_k * (1 - 1 / (8 * u))
    eps = (u / pi).sqrt() * arb(15) / 32 * arb(2) ** arb(1.5) * (-2 * u).exp() / (u - arb(3) / 4)
    lowI = u.exp() / (2 * pi * u).sqrt() * (1 + 1 / (8 * u) + arb(9) / (128 * u ** 2) - eps)
    c2 = u.bessel_i(0) >= lowI
    prod = 2 * u * u.bessel_i(0, scaled=True) * u.bessel_k(0, scaled=True)   # scaled: e^-u I0, e^u K0
    bound = 1 + arb(7) / (128 * u ** 2) - arb(9) / (1024 * u ** 3) - eps
    print(f"  u={s:>4}: K0 lower bound {c1}, I0 lower bound {c2}, eps={eps.str(3, radius=False)}, "
          f"2u I0 K0 = {prod.str(12, radius=False)} >= analytic bound {bound.str(12, radius=False)}: {prod >= bound}, >1: {prod > 1}")

"""proof_main_check.py: numbers for the main proof in SOLUTION.md (Axler's Conjecture 3.4 for p_n >= 2*10^10).

Only outside input: Broadbent-Kadiri-Lumley-Ng-Wilk, Math. Comp. 90 (2021), Corollary 11.1:
    theta(x) > x (1 - 0.15/log^3 x)       for x >= 19,035,709,163,
    theta(x) < x (1 + 0.024334/log^3 x)   for x > 1.
With X1 = 2*10^10, L = log x, u = 1/L, Q(L) = L - 1 - 1/L - 3/L^2, the proof shows, for every real x >= X1,
    F(x) := pi(x) Q(L) - theta(x) >= (x/L^4) * H(L),
    H(L) = 13 - 36u - 42u^2 - 72u^3 - 0.024334 (1 + u + 3u^2) - 0.15/(1 - 5/L1) + Q(L) L^4 (C0 - B1)/x,
where C0 = pi(X1) - X1 (1 + 0.024334/L1^3)/L1 <= J(X1) and B1 = X1 (1/L1^2 + 2/L1^3 + 6/L1^4 + 24/L1^5).
Each term of H is non-decreasing in L or (if C0 - B1 < 0) has absolute value decreasing in L, so H(L) >= H(L1)
for all L >= L1. The script prints H(L1) and its pieces, a dense-grid sanity check of H, and checks the
three symbolic identities used in the proof with sympy. (The same chain of inequalities, with other
inputs, is validated against true pi(x), theta(x) in proof_alt_check.py.)

Usage: python proof_main_check.py [pi(2e10)]     (default 882206716, printed by direct_check 20000000000)
"""
import sys
from mpmath import mp, mpf, log, exp
import sympy as sp

mp.dps = 50
M3U = mpf("0.024334")     # upper:  theta(x) < x(1 + M3U/L^3), x > 1
M3L = mpf("0.15")         # lower:  theta(x) > x(1 - M3L/L^3), x >= 19035709163
X1 = mpf(2) * mpf(10) ** 10
PI_X1 = mpf(int(sys.argv[1])) if len(sys.argv) > 1 else mpf(882206716)
L1 = log(X1)

def Q(L): return L - 1 - 1 / L - 3 / L**2
def poly(L):
    u = 1 / L
    return 13 - 36 * u - 42 * u**2 - 72 * u**3

C0 = PI_X1 - X1 * (1 + M3U / L1**3) / L1
B1 = X1 * (1 / L1**2 + 2 / L1**3 + 6 / L1**4 + 24 / L1**5)
D1 = C0 - B1
def H(L):
    u = 1 / L
    x = exp(L)
    return poly(L) - M3U * (1 + u + 3 * u**2) - M3L / (1 - 5 / L1) + Q(L) * L**4 * D1 / x

print("X1 = 2e10, L1 = log X1 = %s, pi(X1) = %s" % (mp.nstr(L1, 12), mp.nstr(PI_X1, 12)))
print("C0 = pi(X1) - X1(1+0.024334/L1^3)/L1 = %s" % mp.nstr(C0, 15))
print("B1 = %s" % mp.nstr(B1, 15))
print("C0 - B1 = %s" % mp.nstr(D1, 10))
t_poly = poly(L1); t_up = M3U * (1 + 1 / L1 + 3 / L1**2); t_E = M3L / (1 - 5 / L1)
t_D = Q(L1) * L1**4 * D1 / X1
print("\nH(L1) pieces: 13-36u-42u^2-72u^3 = %s ; -0.024334(1+u+3u^2) = -%s ; -0.15/(1-5/L1) = -%s ; Q L^4 (C0-B1)/x = %s" %
      (mp.nstr(t_poly, 10), mp.nstr(t_up, 8), mp.nstr(t_E, 8), mp.nstr(t_D, 8)))
h1 = t_poly - t_up - t_E + min(t_D, 0)
print("lower bound for H(L), all L >= L1 (= H(L1), dropping C0-B1 if positive): %s   POSITIVE: %s" % (mp.nstr(h1, 10), h1 > 0))
print("limit of the lower bound as L -> infinity: %s" % mp.nstr(13 - M3U - M3L / (1 - 5 / L1), 10))

# dense grid sanity check of the full H(L) (includes the C0-B1 term)
mn = None
N = 20000
for i in range(N + 1):
    L = mpf(float(L1) * (1e8 / float(L1)) ** (i / N))
    h = H(L)
    if mn is None or h < mn[0]:
        mn = (h, L)
print("\ndense grid, L in [L1, 1e8], %d points: min H = %s at L = %s" % (N + 1, mp.nstr(mn[0], 10), mp.nstr(mn[1], 8)))

# identities used in Step 2
u, t = sp.symbols('u'), sp.symbols('t', positive=True)
Qu = (1 - u - u**2 - 3 * u**3) / u
print("\nidentity 1: Q(L)(u^2+2u^3+6u^4+24u^5) - (u+u^2+3u^3) =",
      sp.expand(Qu * (u**2 + 2 * u**3 + 6 * u**4 + 24 * u**5) - (u + u**2 + 3 * u**3)))
lt = sp.log(t)
f = t / lt**2 + 2 * t / lt**3 + 6 * t / lt**4 + 24 * t / lt**5
print("identity 2: d/dt[t/log^2 t + 2t/log^3 t + 6t/log^4 t + 24t/log^5 t] - (1/log^2 t - 120/log^6 t) =",
      sp.simplify(sp.diff(f, t) - (1 / lt**2 - 120 / lt**6)))
print("identity 3: d/dt[t/log^5 t] - (1 - 5/log t)/log^5 t =", sp.simplify(sp.diff(t / lt**5, t) - (1 - 5 / lt) / lt**5))

"""proof_alt_check.py: second, independent proof route (Section "What the argument also gives" in SOLUTION.md): Axler's Conjecture 3.4 for p_n >= 10^10 from Buthe + Rosser-Schoenfeld + BKLNW tables.

The proof shows F(x) = pi(x)*Q(L) - theta(x) > 0 for all real x >= X1 = 10^10, where L = log x and
Q(L) = L - 1 - 1/L - 3/L^2. It reduces this to positivity of

  H(L) = 13 - 36u - 42u^2 - 72u^3 - eta(x)(L^3 + L^2 + 3L) + Q L^4 (C0 - B1)/x - Q L^4 E(x)/x,  u = 1/L,

with explicit eta (upper error of theta(x)) and E(x) (bound for the integral of the lower error of theta).
Inputs (see SOLUTION.md, "What the argument also gives"): theta(x) < x on (0, 1e19] (Buthe 2018); |psi(x)-x| <= 0.94 sqrt(x) on
[100, 1e19] (Buthe 2018); 0 <= psi - theta < 1.4262 sqrt(x) (Rosser-Schoenfeld 1962, Thm 13);
|theta(x)-x| < 3.79e-5 x/L^2 for x >= 1e19 and < 3.0520 x/L^5 for x >= e^5000 (Broadbent-Kadiri-Lumley-
Ng-Wilk 2021, Tables 15 and 9; a 1.4262 sqrt(x) term is added in case a table entry is for psi).

This script (60-digit mpmath):
  1. computes the constants C0 (lower bound for J(X1)), B1, the three regional lower bounds of H that the
     monotonicity argument in the proof uses, and checks each is positive;
  2. evaluates the full lower bound H(L) on a dense logarithmic grid L in [log 1e10, 1e7] (a sanity check,
     not part of the proof);
  3. validates the chain of inequalities F(x) >= G(x) := x*H(L)/L^4 numerically: it reruns the same bound
     with a smaller seed X1' = 1e6 (pi, theta at X1' taken from direct_check.c output) and compares G(x) with
     the true F(x) at x = 10^7, 10^8, 10^9, 10^10 (true pi, theta from direct_check.c).

Usage: python proof_alt_check.py
"""
from mpmath import mp, mpf, log, sqrt, exp

mp.dps = 60

A_SMALL = mpf("0.94") + mpf("1.4262")       # |theta(t) - t| <= 2.3662 sqrt(t) on [X1, 1e19]  (lower side used)
PSI_THETA = mpf("1.4262")                    # psi - theta < 1.4262 sqrt(x)
A2 = mpf("3.79e-5")                          # BKLNW: |theta - x| < A2 x / L^2, x >= 1e19
A5 = mpf("3.0520")                           # BKLNW Table 9, b = 5000: < A5 x / L^5, x >= e^5000
X19 = mpf(10) ** 19
L19 = log(X19)
B5 = mpf(5000)

def Q(L):
    return L - 1 - 1 / L - 3 / L**2

def poly(L):
    u = 1 / L
    return 13 - 36 * u - 42 * u**2 - 72 * u**3

def eta(L):
    x = exp(L)
    if x <= X19:
        return mpf(0)
    e = A2 / L**2 if L < B5 else min(A2 / L**2, A5 / L**5)
    return e + PSI_THETA / sqrt(x)

def make_E(X1):
    L1 = log(X1)
    k1 = 1 - 4 / L1
    k0 = 1 - 4 / L19
    EA = A_SMALL * 2 * sqrt(X19) / (L19**2 * k1)      # bound for the [X1, 1e19] part, at x = 1e19
    def E(L):
        x = exp(L)
        if x <= X19:
            return A_SMALL * 2 * sqrt(x) / (L**2 * k1)
        s = EA + PSI_THETA * 2 * sqrt(x) / (L**2 * k0)
        if L <= B5:
            return s + A2 * x / (L**4 * k0)
        return s + A2 * exp(B5) / (B5**4 * k0) + A5 * x / (L**7 * (1 - 7 / B5))
    return E

def make_H(X1, piX1):
    L1 = log(X1)
    C0 = piX1 - X1 / L1                                # J(X1) >= pi(X1) - X1/L1 since theta(X1) < X1
    B1 = X1 * (1 / L1**2 + 2 / L1**3 + 6 / L1**4 + 24 / L1**5)
    E = make_E(X1)
    def H(L):
        x = exp(L)
        return poly(L) - eta(L) * (L**3 + L**2 + 3 * L) + Q(L) * L**4 * (C0 - B1) / x - Q(L) * L**4 * E(L) / x
    return H, C0, B1, E

# ---------------------------------------------------------------- 1. the proof's regional bounds
X1 = mpf(10) ** 10
PI_X1 = mpf(455052511)                              # pi(10^10), OEIS A006880; also printed by direct_check.c
H, C0, B1, E = make_H(X1, PI_X1)
L1 = log(X1)
k1 = 1 - 4 / L1; k0 = 1 - 4 / L19
print("X1 = 1e10, L1 = %s" % mp.nstr(L1, 12))
print("C0 >= pi(X1) - X1/L1 = %s" % mp.nstr(C0, 15))
print("B1 = %s" % mp.nstr(B1, 15))
print("C0 - B1 >= %s  (positive: this term only helps and is dropped below)" % mp.nstr(C0 - B1, 10))

# Region 1: L1 <= L <= L19. eta = 0; poly increasing; E-term <= L^3 * 2*A_SMALL*e^{-L/2}/k1 (using Q <= L), decreasing for L > 6.
r1_poly = poly(L1)
r1_E = L1**3 * 2 * A_SMALL * exp(-L1 / 2) / k1
print("\nRegion 1 [1e10, 1e19]: poly(L1) = %s, E-term(L1) <= %s, lower bound = %s" %
      (mp.nstr(r1_poly, 10), mp.nstr(r1_E, 10), mp.nstr(r1_poly - r1_E, 10)))

# Region 2: L19 <= L <= 5000.
# increasing negative terms, evaluated at L = 5000:
#   eta*(L^3+L^2+3L) <= A2 (L + 1 + 3/L) + 1.4262 e^{-L/2} (L^3+L^2+3L)   [the A2 part increases, the e^{-L/2} part decreases]
#   E-term part A2 x/(L^4 k0) * Q L^4/x <= A2 L / k0
# decreasing negative terms, evaluated at L = L19 (using Q <= L):
#   L^5 e^{-L} EA ;  2*1.4262 L^3 e^{-L/2}/k0 ;  1.4262 e^{-L/2}(L^3+L^2+3L)
EA = A_SMALL * 2 * sqrt(X19) / (L19**2 * k1)
r2_inc = A2 * (B5 + 1 + 3 / B5) + A2 * B5 / k0
r2_dec = L19**5 * exp(-L19) * EA + 2 * PSI_THETA * L19**3 * exp(-L19 / 2) / k0 + PSI_THETA * exp(-L19 / 2) * (L19**3 + L19**2 + 3 * L19)
r2 = poly(L19) - r2_inc - r2_dec
print("Region 2 [1e19, e^5000]: poly(L19) = %s, increasing terms at 5000 <= %s, decreasing terms at L19 <= %s, lower bound = %s" %
      (mp.nstr(poly(L19), 10), mp.nstr(r2_inc, 8), mp.nstr(r2_dec, 8), mp.nstr(r2, 10)))

# Region 3: L >= 5000. All negative terms decrease in L (for L > 7), evaluate at L = 5000:
#   eta*(...) <= A5 (1/L^2 + 1/L^3 + 3/L^4) + 1.4262 e^{-L/2}(L^3+L^2+3L)
#   E-term <= L^5 e^{-L} (EA + A2 e^5000/(5000^4 k0)) + A5 L / (L^2 (1-7/5000)) ... = A5/(L^2(1-7/5000))*... (Q<=L)
#            + 2*1.4262 L^3 e^{-L/2}/k0
L = B5
r3_neg = (A5 * (1 / L**2 + 1 / L**3 + 3 / L**4) + PSI_THETA * exp(-L / 2) * (L**3 + L**2 + 3 * L)
          + L**5 * exp(-L) * EA + A2 * L / k0          # = L^5 e^{-L} * A2 e^5000/(5000^4 k0) at L = 5000
          + A5 / (L**2 * (1 - 7 / B5)) + 2 * PSI_THETA * L**3 * exp(-L / 2) / k0)
r3 = poly(B5) - r3_neg
print("Region 3 [e^5000, inf): poly(5000) = %s, negative terms at 5000 <= %s, lower bound = %s" %
      (mp.nstr(poly(B5), 10), mp.nstr(r3_neg, 8), mp.nstr(r3, 10)))
print("ALL REGIONAL BOUNDS POSITIVE:", r1_poly - r1_E > 0 and r2 > 0 and r3 > 0)

# ---------------------------------------------------------------- 2. dense grid (sanity check only)
import math
minH, argH = None, None
N = 20000
a, b = float(L1), 1e7
for i in range(N + 1):
    Lg = mpf(a * (b / a) ** (i / N))
    h = H(Lg)
    if minH is None or h < minH:
        minH, argH = h, Lg
print("\nDense grid: min H(L) over %d log-spaced L in [%.4f, 1e7] = %s at L = %s" % (N + 1, a, mp.nstr(minH, 10), mp.nstr(argH, 8)))

# ---------------------------------------------------------------- 3. validate F(x) >= G(x) on real data
# pi(10^k), theta(10^k) from direct_check.c (direct_1e10_output.txt)
data = {
    6: (78498, mpf("998484.175026")),
    7: (664579, mpf("9995179.317856")),
    8: (5761455, mpf("99987730.018022")),
    9: (50847534, None),
    10: (455052511, None),
}
import re, os
here = os.path.dirname(os.path.abspath(__file__))
try:
    for line in open(os.path.join(here, "direct_1e10_output.txt")):
        m = re.match(r"pi\((\d+)\) = (\d+)\s+theta = ([\d.]+)", line)
        if m:
            k = len(m.group(1)) - 1
            data[k] = (int(m.group(2)), mpf(m.group(3)))
except FileNotFoundError:
    print("(direct_1e10_output.txt not found; using built-in values)")
Hs, C0s, B1s, Es = make_H(mpf(10) ** 6, mpf(data[6][0]))
print("\nChain validation with seed X1' = 1e6 (C0' - B1' = %s):" % mp.nstr(C0s - B1s, 8))
for k in (7, 8, 9, 10):
    pix, th = data[k]
    if th is None:
        continue
    x = mpf(10) ** k; Lx = log(x)
    F = pix * Q(Lx) - th
    G = x * Hs(Lx) / Lx**4
    print("  x = 1e%d: F(x) = %s   G(x) = %s   F >= G: %s   (13x/L^4 = %s)" %
          (k, mp.nstr(F, 10), mp.nstr(G, 10), F >= G, mp.nstr(13 * x / Lx**4, 10)))

# ---------------------------------------------------------------- 4. the two symbolic identities used in Step 2
import sympy as sp
u, t = sp.symbols('u'), sp.symbols('t', positive=True)
Qu = (1 - u - u**2 - 3 * u**3) / u
print("\nQ(L)(u^2+2u^3+6u^4+24u^5) - (u+u^2+3u^3) =", sp.expand(Qu * (u**2 + 2 * u**3 + 6 * u**4 + 24 * u**5) - (u + u**2 + 3 * u**3)))
lt = sp.log(t)
f = t / lt**2 + 2 * t / lt**3 + 6 * t / lt**4 + 24 * t / lt**5
print("d/dt[t/log^2 t + 2t/log^3 t + 6t/log^4 t + 24t/log^5 t] - (1/log^2 t - 120/log^6 t) =", sp.simplify(sp.diff(f, t) - (1 / lt**2 - 120 / lt**6)))

"""zeros_and_prediction.py: explicit-formula model of S_d(x)/sqrt(x), used only to PREDICT where a
sign change might occur (all claimed counterexamples are found and checked by exact computation).

Assuming the generalized Riemann hypothesis and simple zeros for L(s, chi), chi = (d/.),
    S_d(x)/sqrt(x) ~ B_d + 2 * sum_{0 < gamma} Re( c_rho * x^(i gamma) ),
    c_rho = -(1 + 2 chi(2) 2^-rho) zeta(2 rho) prod_{p|d}(1 - p^-2rho) / (rho L'(rho, chi)),
with rho = 1/2 + i gamma running over the zeros of L(s, chi) (see SOLUTION.md for the derivation).

Steps:
  1. find the zeros 0 < gamma <= T of L(s, chi) as sign changes of the real function
     Z(t) = exp(i theta(t)) L(1/2 + it, chi), theta(t) = Im log Gamma((1/2 + it + a)/2) + (t/2) log(q/pi),
     where a = 0 for even chi and 1 for odd chi, then refine each with findroot;
  2. compute c_rho;
  3. evaluate the truncated, Fejer-smoothed sum P(u) at u = log x.

Run: python zeros_and_prediction.py d T  [out.json]
Prints the zero count, the first zeros and the largest |c_rho|, and saves zeros and coefficients.
"""
import sys, json
import mpmath as mp
from sympy import primefactors
from sympy.functions.combinatorial.numbers import kronecker_symbol as K

mp.mp.dps = 20
d = int(sys.argv[1]); T = float(sys.argv[2])
out = sys.argv[3] if len(sys.argv) > 3 else f"zeros_d{d}.json"
q = abs(d)
chi = [int(K(d, r)) for r in range(q)]
a = 0 if int(K(d, q - 1)) == 1 else 1           # chi(-1) = chi(q-1)


def Lf(s):
    return mp.dirichlet(s, chi)


def Z(t):
    t = mp.mpf(t)
    th = mp.im(mp.loggamma((mp.mpf(1) / 2 + 1j * t + a) / 2)) + t / 2 * mp.log(mp.mpf(q) / mp.pi)
    return mp.re(mp.exp(1j * th) * Lf(mp.mpf(1) / 2 + 1j * t))


step = 0.08
zeros = []
t0 = 0.5; z0 = Z(t0)
t = t0
while t < T:
    t1 = t + step; z1 = Z(t1)
    if z0 == 0 or (z0 < 0) != (z1 < 0):
        g = mp.findroot(Z, (t, t1), solver='anderson')
        zeros.append(g)
    t, z0 = t1, z1

# rough check against the zero-counting formula N(T) ~ (T/2pi) log(qT/(2 pi e)) - chi-dependent O(1)
expected = T / (2 * mp.pi) * mp.log(q * T / (2 * mp.pi * mp.e))
c2 = int(K(d, 2))
pf = primefactors(q)
coef = []
for g in zeros:
    rho = mp.mpf(1) / 2 + 1j * g
    Lp = mp.diff(Lf, rho)
    num = -(1 + 2 * c2 * mp.power(2, -rho)) * mp.zeta(2 * rho)
    for p in pf:
        num *= (1 - mp.power(p, -2 * rho))
    coef.append(num / (rho * Lp))
print(f"d={d} q={q} parity a={a}: {len(zeros)} zeros with 0<gamma<={T}  (main term of N(T): {float(expected):.1f})")
print("first zeros:", [mp.nstr(g, 10) for g in zeros[:6]])
big = sorted(range(len(zeros)), key=lambda i: -abs(coef[i]))[:8]
print("largest |c_rho|:", [(mp.nstr(zeros[i], 8), mp.nstr(abs(coef[i]), 5)) for i in big])
print("sum of 2|c_rho| over computed zeros:", mp.nstr(2 * sum(abs(c) for c in coef), 6))
json.dump({"d": d, "T": T, "zeros": [float(g) for g in zeros],
           "c_re": [float(mp.re(c)) for c in coef], "c_im": [float(mp.im(c)) for c in coef]}, open(out, "w"))

"""
counterexample_arb.py -- certify counterexamples to Kalmykov-Karp, Conjecture 1 (arXiv:1611.06724),
with Arb ball arithmetic (python-flint).

Setting (paper's formulas (9), (10)):
    f(mu; x) = sum_n  G(mu+n) x^n / n!,   G(t) = prod_i Gamma(a_i + t) / prod_j Gamma(b_j + t),
    Delta_f(alpha, beta; x) = f(mu+alpha) f(mu+beta) - f(mu) f(mu+alpha+beta) = sum_m delta_m x^m,
    delta_m = sum_{k=0}^m [G(mu+alpha+k) G(mu+beta+m-k) - G(mu+k) G(mu+alpha+beta+m-k)] / (k! (m-k)!).
Theorem 3 (p <= q, conditions (13)): delta_m >= 0 for all m when alpha in N and alpha <= beta+1.
Conjecture 1: the same for all real alpha, beta >= 0 if mu >= 1.

For each witness the script
  * checks p <= q and the chain (13) exactly (rational arithmetic),
  * computes delta_0..delta_M as Arb balls straight from the definition above (Gamma via arb.gamma /
    arb.rgamma, 256-bit precision), and reports whether each ball is certified < 0 or > 0,
  * re-runs the same witness with an integer shift alpha = 1 as a sanity check of Theorem 3.

Usage:  python counterexample_arb.py        (needs python-flint >= 0.5)
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import prod, factorial
from flint import arb, fmpq, ctx

ctx.prec = 256


def esym(v, k):
    if k < 0 or k > len(v):
        return Fr(0)
    return sum((prod(c) for c in combinations(v, k)), Fr(0)) if k > 0 else Fr(1)


def cond13(A, B):
    """p <= q and e_q(b)/e_p(a) <= e_{q-1}(b)/e_{p-1}(a) <= ... <= e_{q-p+1}(b)/e_1(a) <= e_{q-p}(b)."""
    p, q = len(A), len(B)
    if p > q:
        return False, []
    chain = [esym(B, q - j) / esym(A, p - j) for j in range(p)] + [esym(B, q - p)]
    return all(chain[i] <= chain[i + 1] for i in range(len(chain) - 1)), chain


def A_(x):
    return arb(fmpq(x.numerator, x.denominator))


def G(t, A, B):
    r = arb(1)
    for a in A:
        r *= (A_(a) + t).gamma()
    for b in B:
        r *= (A_(b) + t).rgamma()
    return r


def deltas(mu, al, be, A, B, M):
    mu, al, be = A_(mu), A_(al), A_(be)
    out = []
    for m in range(M + 1):
        s = arb(0)
        for k in range(m + 1):
            s += (G(mu + al + k, A, B) * G(mu + be + m - k, A, B)
                  - G(mu + k, A, B) * G(mu + al + be + m - k, A, B)) / (factorial(k) * factorial(m - k))
        out.append(s)
    return out


def sign(x):
    if x < 0:
        return "NEG (certified)"
    if x > 0:
        return "pos (certified)"
    return "undecided"


W = [
    ("W1: p=0, q=3, b=(1/10,1/10,1/10)", [], [Fr(1, 10)] * 3, Fr(1), Fr(1, 10), Fr(1, 10)),
    ("W2: p=1, q=3, a=(3), b=(1/10,1/10,1/10)", [Fr(3)], [Fr(1, 10)] * 3, Fr(1), Fr(1, 10), Fr(1, 10)),
    ("W3: p=q=3, a=(10,10,10), b=(1/10,1/10,1/10)", [Fr(10)] * 3, [Fr(1, 10)] * 3, Fr(1), Fr(1, 100), Fr(1, 100)),
    ("W4: p=1, q=25, a=(1), b=(1/10)^25, mu=10", [Fr(1)], [Fr(1, 10)] * 25, Fr(10), Fr(1, 10), Fr(1, 10)),
]

for name, A, B, mu, al, be in W:
    ok, chain = cond13(A, B)
    print("=" * 78)
    print(name, f" mu={mu}, alpha={al}, beta={be}")
    print("  p <= q and (13) hold:", ok, " chain =", [str(c) if c.denominator < 10**8 else float(c) for c in chain])
    d = deltas(mu, al, be, A, B, 6)
    for m, x in enumerate(d):
        print(f"  delta_{m} = {x.str(12, radius=True)}   {sign(x)}")
    d1 = deltas(mu, Fr(1), be, A, B, 3)
    print("  sanity, alpha=1 (Theorem 3 case):", [sign(x) for x in d1])

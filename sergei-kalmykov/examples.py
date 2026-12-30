"""
examples.py -- supporting computations for the disproof of Kalmykov-Karp Conjecture 1 (arXiv:1611.06724).

Parts
  (a) Theorem 3 sanity check: random parameters with p <= q and (13), integer alpha <= beta+1,
      mu >= 0: every delta_m (m <= 8) is >= 0 (reproduces the paper's theorem numerically).
  (b) The closed form of delta_1 (Gauss recursion G(t+1) = G(t) R(t)) and its small-shift limit
      delta_1(h,h) / (h^2 G(mu) G(mu+1))  ->  Phi = -D^2 - L''(mu) - L''(mu+1),
      D = sum 1/(a_i+mu) - sum 1/(b_j+mu),  L'' = sum psi'(a_i+t) - sum psi'(b_j+t).
  (c) For witness W1 (p=0, q=3, b=1/10, mu=1): the range of equal shifts alpha=beta=h with delta_1 < 0.
  (d) The restriction mu >= 1 cannot help: for p=1, a=1, b_j=1/10 and mu = 1, 2, 5, 10, 20, the least q
      with Phi < 0, and an Arb certificate that delta_1 < 0 at alpha=beta=1/10 for that q (or the next q
      where it holds).
  (e) The three worked examples of CONJECTURE.md (uses deltas() from counterexample_arb.py).
Usage:  python examples.py      (run from this folder; needs mpmath and python-flint)
"""
import random
from fractions import Fraction as Fr
from itertools import combinations
from math import prod, factorial
import mpmath as mp
from flint import arb, fmpq, ctx

mp.mp.dps = 40
ctx.prec = 256


def esym(v, k):
    if k < 0 or k > len(v):
        return Fr(0)
    return sum((prod(c) for c in combinations(v, k)), Fr(0)) if k > 0 else Fr(1)


def cond13(A, B):
    p, q = len(A), len(B)
    if p > q:
        return False
    ch = [esym(B, q - j) / esym(A, p - j) for j in range(p)] + [esym(B, q - p)]
    return all(ch[i] <= ch[i + 1] for i in range(len(ch) - 1))


def lG(t, A, B):
    return mp.fsum(mp.loggamma(a + t) for a in A) - mp.fsum(mp.loggamma(b + t) for b in B)


def delta(m, mu, al, be, A, B):
    G = lambda t: mp.e ** lG(t, A, B)
    return mp.fsum((G(mu + al + k) * G(mu + be + m - k) - G(mu + k) * G(mu + al + be + m - k))
                   / (mp.factorial(k) * mp.factorial(m - k)) for k in range(m + 1))


# ---------------- (a)
random.seed(2026)
cnt = bad = 0
while cnt < 300:
    p = random.randint(0, 3); q = random.randint(max(p, 1), 4)
    A = [Fr(random.randint(1, 400), 20) for _ in range(p)]
    B = [Fr(random.randint(1, 400), 20) for _ in range(q)]
    if not cond13(A, B):
        continue
    cnt += 1
    mu = mp.mpf(random.randint(0, 40)) / 10
    be = mp.mpf(random.randint(1, 40)) / 10   # beta = 0 gives Delta = 0 identically
    al = mp.mpf(random.randint(1, 4))
    if al > be + 1:
        continue                 # Theorem 3's coefficient claim needs alpha <= beta + 1
    Af, Bf = [mp.mpf(x.numerator) / x.denominator for x in A], [mp.mpf(x.numerator) / x.denominator for x in B]
    for m in range(9):
        d = delta(m, mu, al, be, Af, Bf)
        if d < 0:
            bad += 1
print(f"(a) Theorem 3 check: {cnt} random parameter sets (integer alpha <= beta+1), m <= 8: {bad} negative delta_m")

# ---------------- (b)
def Phi(mu, A, B):
    D = mp.fsum(1 / (a + mu) for a in A) - mp.fsum(1 / (b + mu) for b in B)
    L2 = lambda t: mp.fsum(mp.psi(1, a + t) for a in A) - mp.fsum(mp.psi(1, b + t) for b in B)
    return -D**2 - L2(mu) - L2(mu + 1)


print("(b) small-shift limit of delta_1(h,h)/(h^2 G(mu)G(mu+1)) versus Phi")
for name, A, B, mu in [("W1", [], [mp.mpf(1) / 10] * 3, 1), ("W2", [3], [mp.mpf(1) / 10] * 3, 1),
                       ("W3", [10] * 3, [mp.mpf(1) / 10] * 3, 1)]:
    A = [mp.mpf(a) for a in A]; mu = mp.mpf(mu)
    G = lambda t: mp.e ** lG(t, A, B)
    ratios = [delta(1, mu, h, h, A, B) / (h**2 * G(mu) * G(mu + 1)) for h in (mp.mpf("1e-2"), mp.mpf("1e-4"))]
    print(f"    {name}: h=1e-2 -> {mp.nstr(ratios[0], 8)}, h=1e-4 -> {mp.nstr(ratios[1], 8)}, Phi = {mp.nstr(Phi(mu, A, B), 8)}")
c = mp.mpf(11) / 10
print(f"    W1 closed form: Phi = 6*(psi'(c) - 2/c^2) at c = 11/10: psi'(c) = {mp.nstr(mp.psi(1, c), 10)}, 2/c^2 = {mp.nstr(2 / c**2, 10)}")

# ---------------- (c)
A, B, mu = [], [mp.mpf(1) / 10] * 3, mp.mpf(1)
hs = [mp.mpf(k) / 1000 for k in range(1, 1001)]
neg = [h for h in hs if delta(1, mu, h, h, A, B) < 0]
print(f"(c) W1, alpha=beta=h, h in (0,1] step 0.001: delta_1 < 0 (40-digit mpmath) for grid h in [{mp.nstr(min(neg), 4)}, {mp.nstr(max(neg), 4)}]"
      f" ({len(neg)} of {len(hs)} grid points)")
f = lambda h: delta(1, mu, h, h, A, B)
hstar = mp.findroot(f, (max(neg), max(neg) + mp.mpf(1) / 1000), solver="bisect")
print(f"    sign change of delta_1(h,h) at h* = {mp.nstr(hstar, 12)}")


# ---------------- (d)
def arb_delta1(mu, h, A, B):
    q_ = lambda x: arb(fmpq(x.numerator, x.denominator))
    def G(t):
        r = arb(1)
        for a in A: r *= (q_(a) + t).gamma()
        for b in B: r *= (q_(b) + t).rgamma()
        return r
    mu, h = q_(mu), q_(h)
    return G(mu + h) * G(mu + h + 1) * 2 - G(mu) * G(mu + 2 * h + 1) - G(mu + 1) * G(mu + 2 * h)


print("(d) p=1, a=1, b_j=1/10: least q with Phi<0, and Arb certificate of delta_1<0 at alpha=beta=1/10")
for mu in [1, 2, 5, 10, 20]:
    q = 1
    while Phi(mp.mpf(mu), [mp.mpf(1)], [mp.mpf(1) / 10] * q) >= 0:
        q += 1
    qq = q
    while True:
        Afr, Bfr = [Fr(1)], [Fr(1, 10)] * qq
        d1 = arb_delta1(Fr(mu), Fr(1, 10), Afr, Bfr)
        if d1 < 0:
            break
        qq += 1
    print(f"    mu={mu:2d}: least q with Phi<0 is {q}; delta_1(1/10,1/10) < 0 certified for q={qq}"
          f" ((13) holds: {cond13(Afr, Bfr)}), delta_1 = {d1.str(6, radius=False)}")

# ---------------- (e) the worked examples of CONJECTURE.md (Arb, straight from the definition)
exec(open("counterexample_arb.py").read().split("W = [")[0])   # reuse deltas() from the certificate script
print("(e) CONJECTURE.md examples, delta_0, delta_1, delta_2:")
print("    Ex1 p=1,q=3,a=3,b=1/10 x3, mu=1, alpha=1, beta=1/10:",
      [x.str(10) for x in deltas(Fr(1), Fr(1), Fr(1, 10), [Fr(3)], [Fr(1, 10)] * 3, 2)])
print("    Ex2 p=0,q=1,b=1/2, mu=1, alpha=beta=1/10:",
      [x.str(10) for x in deltas(Fr(1), Fr(1, 10), Fr(1, 10), [], [Fr(1, 2)], 2)])
print("    Ex3 p=0,q=3,b=1/10 x3, mu=1, alpha=beta=1/2:",
      [x.str(10) for x in deltas(Fr(1), Fr(1, 2), Fr(1, 2), [], [Fr(1, 10)] * 3, 2)])

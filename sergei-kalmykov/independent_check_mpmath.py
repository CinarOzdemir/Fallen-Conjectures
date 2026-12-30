"""
independent_check_mpmath.py -- second, independent computation of the Taylor coefficients
delta_m of the generalized Turanian of Kalmykov-Karp (arXiv:1611.06724, formulas (9)-(10)).

Method (shares no code with counterexample_arb.py and uses a different algorithm):
  f(mu; x) = [prod Gamma(a+mu) / prod Gamma(b+mu)] * pFq(a+mu; b+mu; x) is evaluated with mpmath.hyper
  (mpmath's generalized hypergeometric routine), Delta(x) = f(mu+al)f(mu+be) - f(mu)f(mu+al+be) is formed
  as a function of complex x, and its Taylor coefficients are extracted by the Cauchy integral
      delta_m = (1/2 pi) int_0^{2 pi} Delta(r e^{it}) r^{-m} e^{-imt} dt
  evaluated with the trapezoidal rule on N points (spectrally accurate for entire functions).
  Two radii r are used; agreement between them bounds the aliasing error.
Also evaluates Delta(x) itself on a grid of x > 0 (the function-level claim Delta >= 0).

Usage:  python independent_check_mpmath.py
"""
import mpmath as mp

mp.mp.dps = 60


def make_f(A, B):
    def f(mu, x):
        pre = mp.fprod(mp.gamma(a + mu) for a in A) / mp.fprod(mp.gamma(b + mu) for b in B)
        return pre * mp.hyper([a + mu for a in A], [b + mu for b in B], x)
    return f


def coeffs(A, B, mu, al, be, M, r, N=64):
    f = make_f(A, B)
    D = lambda x: f(mu + al, x) * f(mu + be, x) - f(mu, x) * f(mu + al + be, x)
    vals = [D(r * mp.expjpi(2 * mp.mpf(j) / N)) for j in range(N)]
    out = []
    for m in range(M + 1):
        s = mp.fsum(vals[j] * mp.expjpi(-2 * mp.mpf(j) * m / N) for j in range(N)) / N
        out.append(mp.re(s) / r**m)
    return out, D


W = [
    ("W1", [], [mp.mpf(1) / 10] * 3, mp.mpf(1), mp.mpf(1) / 10, mp.mpf(1) / 10),
    ("W2", [mp.mpf(3)], [mp.mpf(1) / 10] * 3, mp.mpf(1), mp.mpf(1) / 10, mp.mpf(1) / 10),
    ("W3", [mp.mpf(10)] * 3, [mp.mpf(1) / 10] * 3, mp.mpf(1), mp.mpf(1) / 100, mp.mpf(1) / 100),
    ("W4", [mp.mpf(1)], [mp.mpf(1) / 10] * 25, mp.mpf(10), mp.mpf(1) / 10, mp.mpf(1) / 10),
]

for name, A, B, mu, al, be in W:
    c1, D = coeffs(A, B, mu, al, be, 4, mp.mpf("0.5"))
    c2, _ = coeffs(A, B, mu, al, be, 4, mp.mpf("1.0"))
    print(name)
    for m in range(5):
        print(f"  delta_{m}: r=0.5 -> {mp.nstr(c1[m], 14)}   r=1 -> {mp.nstr(c2[m], 14)}")
    xs = [mp.mpf(t) for t in ("0.01", "0.1", "1", "10", "100")]
    print("  Delta(x) at x=0.01,0.1,1,10,100:", [mp.nstr(D(x), 6) for x in xs])

"""
representation_check.py -- numerical checks of the two identities the proof in SOLUTION.md
rests on, by methods independent of each other and of cm_check_arb.py.

F(x) = Gamma(1/x) Gamma(3/x) / Gamma(2/x)^2,  x > 0.

(A) Product formula:   ln F(x) = ln(4/3) + sum_{n>=1} phi(n x),
        phi(u) = ln[(u+2)^2 / ((u+1)(u+3))] = ln(1 + 1/((u+1)(u+3))).
    The sum is evaluated with mpmath.nsum (Richardson/Euler-Maclaurin acceleration)
    and compared with mpmath.loggamma.

(B) Laplace representation:  for n >= 0,
        (-1)^n [ln F]^(n)(x) = int_0^inf t^n e^{-x t} rho(t) dt     (n >= 1),
        ln F(x) - ln(4/3)    = int_0^inf e^{-x t} rho(t) dt,
        rho(t) = (1/t) sum_{n>=1} e^{-t/n} (1 - e^{-t/n})^2  > 0.
    rho is evaluated by direct summation with a tail bound, the integral by mpmath.quad,
    and the derivatives of ln F by mpmath.diff applied to the loggamma definition.

Usage:  python representation_check.py
Requires: mpmath
"""
import mpmath as mp

mp.mp.dps = 30


def lnF(x):
    return mp.loggamma(1 / x) + mp.loggamma(3 / x) - 2 * mp.loggamma(2 / x)


def phi(u):
    return mp.log1p(1 / ((u + 1) * (u + 3)))


print("(A) product formula  ln F(x) = ln(4/3) + sum phi(n x)")
for x in ["0.05", "0.3", "1", "2.5", "10", "100"]:
    x = mp.mpf(x)
    lhs = lnF(x)
    rhs = mp.log(mp.mpf(4) / 3) + mp.nsum(lambda n: phi(n * x), [1, mp.inf])
    print(f"  x={mp.nstr(x,4):>6}  lnF={mp.nstr(lhs,20)}  product={mp.nstr(rhs,20)}  diff={mp.nstr(lhs-rhs,3)}")


def rho(t):
    # (1/t) sum_{n>=1} f(n), f(u) = e^{-t/u}(1-e^{-t/u})^2 ~ t^2/u^2 for u >> t.
    # Direct sum for n <= M, Euler-Maclaurin tail:
    #   sum_{n>M} f(n) = int_M^inf f - f(M)/2 - f'(M)/12 + O(t^2/M^4),
    # with int_M^inf f(u) du = t * int_0^{t/M} e^{-v}(1-e^{-v})^2 / v^2 dv.
    M = int(200 + 50 * t)
    f = lambda u: mp.exp(-t / u) * (-mp.expm1(-t / u)) ** 2
    S = mp.fsum(f(n) for n in range(1, M + 1))
    tail = t * mp.quad(lambda v: mp.exp(-v) * (-mp.expm1(-v)) ** 2 / v ** 2, [0, t / M]) \
        - f(M) / 2 - mp.diff(f, M) / 12
    return (S + tail) / t


print("(B) Laplace representation, with rho(t) > 0")
for t in ["0.001", "0.1", "1", "10", "100"]:
    print(f"  rho({t}) = {mp.nstr(rho(mp.mpf(t)), 12)}")

mp.mp.dps = 20  # integrals truncated at t = 130: tail < 130^6 e^{-65} < 1e-15 for x >= 0.5, n <= 5
for x in ["0.5", "1", "3"]:
    x = mp.mpf(x)
    I0 = mp.quad(lambda t: mp.exp(-x * t) * rho(t), [0, 1, 10, 40, 130])
    print(f"  x={x}: lnF - ln(4/3) = {mp.nstr(lnF(x) - mp.log(mp.mpf(4)/3), 15)}   integral = {mp.nstr(I0, 15)}")
    for n in [1, 2, 5]:
        d = (-1) ** n * mp.diff(lnF, x, n)
        In = mp.quad(lambda t: t ** n * mp.exp(-x * t) * rho(t), [0, 1, 10, 40, 130])
        print(f"     n={n}: (-1)^n (lnF)^(n) = {mp.nstr(d, 15)}   moment integral = {mp.nstr(In, 15)}")

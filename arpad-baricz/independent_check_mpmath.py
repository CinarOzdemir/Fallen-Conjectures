"""
independent_check_mpmath.py -- second, independent evaluation (different library and
different algorithm: numerical quadrature of integral representations) of the quantities
used in SOLUTION.md, plus a map of where nu -> ln(I_nu(u) K_nu(u)) is convex or concave.

Integral representations (DLMF 10.32.4 and 10.32.9), valid for real nu and u > 0:
    I_nu(u) = (1/pi) int_0^pi e^{u cos t} cos(nu t) dt
              - (sin(nu pi)/pi) int_0^inf e^{-u cosh t - nu t} dt
    K_nu(u) = int_0^inf e^{-u cosh t} cosh(nu t) dt
These are evaluated with mpmath.quad (no use of mpmath's besseli/besselk, nor of Arb).

Part 1: P_nu(u) = I_nu K_nu by quadrature vs mpmath.besseli*besselk at sample points.
Part 2: T(0, 1/2; u) = P_0^2 - (1-e^{-4u})/(4u^2) by quadrature at u = 1, 2, 5, 10;
        S(u) = P_{-1/2}^2 - P_{-1} P_0 at u = 0.01, 0.1, 0.5, 1.
Part 3: sign of d^2/dnu^2 ln P_nu(u) (central finite differences of the quadrature
        values, step 1e-3) on a grid; and, for several nu, the u where it changes sign.

Usage:  python independent_check_mpmath.py
Requires: mpmath
"""
import mpmath as mp

mp.mp.dps = 30


def cut(nu, u):
    """Integration nodes [0, ..., T] for integrands bounded by e^{-u cosh t + |nu| t}.
    T is chosen so that u cosh t - |nu| t - t >= 150 for t >= T; the neglected tail is then
    below int_T^inf e^{-150 - t} dt < e^{-150}, far below the 30-digit working precision
    relative to the values (all >= 1e-6 here).  (Integrating to infinity makes mpmath
    evaluate exp of astronomically large arguments and is very slow.)"""
    T = mp.mpf(1)
    while u * mp.cosh(T) - (abs(nu) + 1) * T < 150:
        T += mp.mpf("0.5")
    return mp.linspace(0, T, int(2 * T) + 2)


def I_q(nu, u):
    a = mp.quad(lambda t: mp.exp(u * mp.cos(t)) * mp.cos(nu * t), [0, mp.pi]) / mp.pi
    s = mp.sin(nu * mp.pi)
    if s != 0:
        a -= s / mp.pi * mp.quad(lambda t: mp.exp(-u * mp.cosh(t) - nu * t), cut(nu, u))
    return a


def K_q(nu, u):
    return mp.quad(lambda t: mp.exp(-u * mp.cosh(t)) * mp.cosh(nu * t), cut(nu, u))


def P_q(nu, u):
    return I_q(nu, u) * K_q(nu, u)


print("Part 1: P_nu(u) by quadrature vs mpmath besseli*besselk")
for nu, u in [(0, 2), (mp.mpf(-0.5), 2), (mp.mpf(0.5), 2), (-1, mp.mpf('0.1')), (mp.mpf(-0.75), 1), (3, 5)]:
    q = P_q(nu, u); r = mp.besseli(nu, u) * mp.besselk(nu, u)
    print(f"  nu={mp.nstr(nu,3):>5} u={mp.nstr(u,3):>4}: quad={mp.nstr(q,20)}  bessel={mp.nstr(r,20)}  rel.diff={mp.nstr((q-r)/r,3)}")

print("Part 2: T(0,1/2;u) = P_0^2 - (1-e^{-4u})/(4u^2)  [>0 refutes log-convexity]")
for u in [1, 2, 5, 10]:
    u = mp.mpf(u)
    T = P_q(0, u) ** 2 - (1 - mp.exp(-4 * u)) / (4 * u ** 2)
    print(f"  u={mp.nstr(u,3):>5}: T = {mp.nstr(T, 12)}")
print("        S(u) = P_{-1/2}^2 - P_{-1} P_0  [>0 refutes log-convexity on (-1, inf)]")
for u in ["0.01", "0.1", "0.5", "1"]:
    u = mp.mpf(u)
    S = P_q(mp.mpf(-0.5), u) ** 2 - P_q(-1, u) * P_q(0, u)
    print(f"  u={mp.nstr(u,3):>5}: S = {mp.nstr(S, 12)}")

print("Part 3: sign of d^2/dnu^2 ln P_nu(u)  (+ convex, - concave)")
mp.mp.dps = 25
h = mp.mpf("1e-3")


def d2(nu, u):
    f = lambda v: mp.log(P_q(v, u))
    return (f(nu + h) - 2 * f(nu) + f(nu - h)) / h ** 2


nus = [mp.mpf(x) for x in ["-0.9", "-0.5", "0", "0.5", "1", "2", "5"]]
us = [mp.mpf(x) for x in ["0.01", "0.1", "0.5", "1", "2", "5", "20"]]
print("   u \\ nu " + "".join(f"{mp.nstr(n,2):>6}" for n in nus))
for u in us:
    print(f"  {mp.nstr(u,3):>6} " + "".join(f"{('+' if d2(n, u) > 0 else '-'):>6}" for n in nus))
print("  crossover u*(nu): convex for u < u*, concave for u > u*")
for n in ["0", "0.5", "1", "2", "5"]:
    n = mp.mpf(n)
    try:
        ustar = mp.findroot(lambda u: d2(n, u), (mp.mpf("0.05"), mp.mpf(3 + 2 * n)), solver="anderson")
        print(f"   nu={mp.nstr(n,3):>4}: u* = {mp.nstr(ustar, 6)}")
    except Exception as e:
        print(f"   nu={mp.nstr(n,3):>4}: no sign change found in bracket ({e.__class__.__name__})")

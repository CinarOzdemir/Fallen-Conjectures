"""
identity22_check.py -- symbolic check (sympy) of the identity used by Chen and Choi
(their Theorem 3, eq. (22)) to show that Conjecture 2 is equivalent to Conjecture 1:

    (-1)^n d^n/dx^n [ f(1/x) ] = y^(n+1) d^n/dy^n [ y^(n-1) f(y) ],   y = 1/x,

for a generic smooth f and n = 1..8.

Usage:  python identity22_check.py
Requires: sympy
"""
import sympy as sp

x, y = sp.symbols('x y', positive=True)
f = sp.Function('f')
for n in range(1, 9):
    lhs = (-1) ** n * sp.diff(f(1 / x), x, n)
    rhs = (y ** (n + 1) * sp.diff(y ** (n - 1) * f(y), y, n)).subs(y, 1 / x)
    print(n, sp.simplify(sp.expand(lhs - rhs.doit())) == 0)

"""
examples.py -- numbers used in the worked examples of CONJECTURE.md (python-flint, Arb).
Usage: python examples.py
"""
from flint import arb, ctx
ctx.prec = 200
P = lambda n, u: arb(u).bessel_i(arb(n)) * arb(u).bessel_k(arb(n))
for u in ["0.5", "0.1"]:
    p0, p1, p2 = P(0, u), P(1, u), P(2, u)
    print(f"u={u}: P0={p0.str(10)} P1={p1.str(10)} P2={p2.str(10)}  P1^2={(p1*p1).str(10)}  P0*P2={(p0*p2).str(10)}  P1^2-P0P2={(p1*p1-p0*p2).str(6)}")
u = "0.5"
print(f"u={u}: P(1/2)={P('0.5',u).str(10)}, P(1)={P(1,u).str(10)}, P(3/2)={P('1.5',u).str(10)}, "
      f"P(1)^2-P(1/2)P(3/2)={(P(1,u)**2-P('0.5',u)*P('1.5',u)).str(6)}")
for u in ["0.5", "1", "2"]:
    print(f"u={u}: I_(-3/2)(u)={arb(u).bessel_i(arb('-1.5')).str(10)}  K_(3/2)(u)={arb(u).bessel_k(arb('1.5')).str(10)}  P_(-3/2)(u)={P('-1.5',u).str(10)}")

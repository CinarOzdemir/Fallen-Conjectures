# c_rho = zeta(2 rho) prod_{p|q}(1-p^{-2 rho}) / (rho L'(rho,chi)) for sum_{n<=x} lambda(n) chi(n), chi=(d/.)
import json, sys, mpmath as mp
from sympy.functions.combinatorial.numbers import kronecker_symbol as K
from sympy import primefactors
mp.mp.dps=20
d=int(sys.argv[1]); q=abs(d); chi=[int(K(d,r)) for r in range(q)]
Z=json.load(open(f"zeros_d{d}.json"))['zeros']
L=lambda s: mp.dirichlet(s,chi)
B=mp.mpf(1)
for p in primefactors(q): B*=(1-mp.mpf(1)/p)
B/=L(mp.mpf(0.5))
out=[]
for g in Z:
    rho=mp.mpf(0.5)+1j*mp.mpf(g)
    # refine zero
    rho=mp.findroot(L,rho)
    num=mp.zeta(2*rho)
    for p in primefactors(q): num*=(1-mp.power(p,-2*rho))
    c=num/(rho*mp.diff(L,rho))
    out.append((float(mp.im(rho)),abs(c),float(mp.re(rho))))
print("d=",d,"B=",B,"zeros:",len(out),"max |Re rho-1/2|:",max(abs(o[2]-0.5) for o in out))
print("sum 2|c|:",sum(2*o[1] for o in out),"sum 2|c|^2:",sum(2*o[1]**2 for o in out))
json.dump({"d":d,"B":float(B),"gamma":[o[0] for o in out],"absc":[float(o[1]) for o in out]},open(f"coef_d{d}.json","w"))

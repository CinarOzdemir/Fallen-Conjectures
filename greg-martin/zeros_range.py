"""zeros_range.py: zeros 1/2+i*gamma of L(s,chi), chi=(d/.) real primitive, with t0 < gamma <= t1, found as sign changes
of Hardy's Z(t) = Re(exp(i*theta(t)) L(1/2+it)), theta(t) = Im logGamma((1/2+it+a)/2) + (t/2) log(q/pi), sampled with
step h and refined by findroot; then the coefficients
   c_rho = zeta(2 rho) prod_{p|q} (1 - p^(-2 rho)) / (rho L'(rho, chi))
of the explicit formula for sum_{n<=x} lambda(n) chi(n).
Run: python zeros_range.py d t0 t1 h out.json"""
import sys, json, mpmath as mp
from sympy.functions.combinatorial.numbers import kronecker_symbol as K
from sympy import primefactors
mp.mp.dps=20
d=int(sys.argv[1]); t0=float(sys.argv[2]); t1=float(sys.argv[3]); h=float(sys.argv[4]); out=sys.argv[5]
q=abs(d); chi=[int(K(d,r)) for r in range(q)]; a=0 if chi[q-1]==1 else 1
L=lambda s: mp.dirichlet(s,chi)
def Z(t):
    t=mp.mpf(t); th=mp.im(mp.loggamma((mp.mpf(1)/2+1j*t+a)/2))+t/2*mp.log(mp.mpf(q)/mp.pi)
    return mp.re(mp.exp(1j*th)*L(mp.mpf(1)/2+1j*t))
res=[]; t=t0; z0=Z(t)
while t<t1:
    tn=min(t+h,t1); z1=Z(tn)
    if (z0<0)!=(z1<0):
        g=mp.findroot(Z,(t,tn),solver='anderson'); rho=mp.mpf(1)/2+1j*g
        num=mp.zeta(2*rho)
        for p in primefactors(q): num*=(1-mp.power(p,-2*rho))
        c=num/(rho*mp.diff(L,rho)); res.append((float(g),float(abs(c))))
    t,z0=tn,z1
json.dump({"d":d,"t0":t0,"t1":t1,"h":h,"gamma":[r[0] for r in res],"absc":[r[1] for r in res]},open(out,"w"))
print(d,t0,t1,len(res))

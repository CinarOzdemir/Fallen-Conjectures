"""density_table.py: GRH+LI logarithmic densities for Shanks' race A_chi(x) = sum_{n<=x} lambda(n) chi(n).
Model: A_chi(x)/sqrt(x) -> B + sum_{gamma>0} 2|c_gamma| cos(theta_gamma) + N(0, Vtail), theta iid uniform
(LI), B = prod_{p|q}(1-1/p)/L(1/2,chi), c from coeffs.py / zeros_range.py, Vtail = model of sum_{gamma>T} 2|c|^2
(= 2k/T with k the slope of sum_{gamma<=t} |c|^2 gamma^2). 1 - delta = P(B + X <= 0) by two methods:
Gil-Pelaez inversion of Phi(t) = prod J0(2|c|t) exp(-Vtail t^2/2) (double precision, reliable down to ~1e-13), and the
Lugannani-Rice saddle-point formula (saddle.py). Vtail is varied by factors 0.5..2 to show the sensitivity.
Run: python density_table.py     (needs coef_d*.json and coef_d-4_T1200.json in the current folder)"""
import json, numpy as np
from scipy.special import j0
from scipy.integrate import quad
from saddle import run
def gp(a,B,vt):
    f=lambda t: np.sin(B*t)*np.prod(j0(2*a*t))*np.exp(-vt*t*t/2)/t
    edges=np.linspace(0,400,4001)
    return 0.5-sum(quad(f,lo,hi,limit=200,epsabs=1e-15,epsrel=1e-12)[0] for lo,hi in zip(edges[:-1],edges[1:]))/np.pi
def tailvar(a,g,lo):
    S=np.cumsum((a*g)**2); h=np.searchsorted(g,lo); k=(S[-1]-S[h])/(g[-1]-g[h]); return 2*k/g[-1], k
for name,lo in [("coef_d-4_T1200.json",600),("coef_d-4.json",200),("coef_d-3.json",200),("coef_d-7.json",200),("coef_d8.json",200),("coef_d5.json",200)]:
    D=json.load(open(name)); a=np.array(D['absc']); g=np.array(D['gamma']); B=D['B']
    vt,k=tailvar(a,g,lo)
    print("%s: d=%d B=%.6f zeros=%d (gamma<=%.0f) sum2|c|=%.4f var=%.5f k=%.4f Vtail=%.3e"%(name,D['d'],B,len(a),g[-1],np.sum(2*a),np.sum(2*a*a),k,vt))
    for f in (0.5,1,2):
        print("   Vtail x%.1f: 1-delta  Gil-Pelaez=%.4e  Lugannani-Rice=%.4e"%(f,gp(a,B,f*vt),run(a,B,f*vt)[0]))

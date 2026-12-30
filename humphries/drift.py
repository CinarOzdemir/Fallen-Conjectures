# drift constants for L(x;5,S) = sum lambda(n;5,S): F(s) = zeta(2s)^(1/2) L(2s,chi5)^(-Re c) L(s,chi)^c L(s,chibar)^cbar H(s)
import mpmath as mp
from sympy import primerange
mp.mp.dps=25
chi={0:0,1:1,2:1j,4:-1,3:-1j}
chi5={0:0,1:1,4:1,2:-1,3:-1}
def Lchi(s,c):  # L(s, chi) with chi values list
    return mp.dirichlet(s,[c[r] for r in range(5)])
def logL_cont(s0, cvals):
    # continuous log of L(sigma) from sigma=4 down to s0 (real)
    sig=mp.linspace(4,s0,400); lg=mp.log(Lchi(sig[0],cvals))
    prev=Lchi(sig[0],cvals)
    for sg in sig[1:]:
        v=Lchi(sg,cvals); lg+=mp.log(v/prev); prev=v
    return lg
chib={r:(mp.conj(chi[r]) if chi[r]!=0 else 0) for r in range(5)}
lL=logL_cont(mp.mpf(0.5),chi); lLb=logL_cont(mp.mpf(0.5),chib)
L1_5=Lchi(1,chi5)
print("L(1/2,chi)=",mp.exp(lL)," log=",lL)
for name,S in [("{1,3}",{1,3}),("{2,4}",{2,4}),("{3,4}",{3,4}),("{1,2}",{1,2}),("{0,1,3}",{0,1,3}),("{0,2,4}",{0,2,4}),("{0,3,4}",{0,3,4}),("{0,1,2}",{0,1,2})]:
    f={r:(-1 if r in S else 1) for r in range(5)}
    c=sum(f[a]*mp.conj(chi[a]) for a in range(1,5))/4
    c0=sum(f[a] for a in range(1,5))/4; cq=sum(f[a]*chi5[a] for a in range(1,5))/4
    assert abs(c0)<1e-12 and abs(cq)<1e-12
    s=mp.mpf(0.5); lH=0
    for p in primerange(2,2000000):
        r=p%5; ps=mp.mpf(p)**(-s)
        t=-mp.log(1-f[r]*ps)+0.5*mp.log(1-ps**2)-mp.re(c)*mp.log(1-chi5[r]*ps**2)+c*mp.log(1-chi[r]*ps)+mp.conj(c)*mp.log(1-chib[r]*ps)
        lH+=t
    lK=-0.5*mp.log(2)-mp.re(c)*mp.log(L1_5)+c*lL+mp.conj(c)*lLb+lH
    K=mp.exp(lK)
    print(name,"c=",mp.nstr(c,5),"H(1/2)=",mp.nstr(mp.exp(lH),8),"K=",mp.nstr(K,8)," drift 2K/sqrt(pi)=",mp.nstr(2*K/mp.sqrt(mp.pi),8))

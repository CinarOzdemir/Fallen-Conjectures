# Leading Selberg-Delange coefficient A_j with T_j(x) = sum_{n<=x} e(j(n-Omega(n))/m) ~ A_j x (log x)^(w-1), w = e(-j/m).
# Run: python leading_term.py   (prints A_1 for several m)
import mpmath as mp, numpy as np, math
mp.mp.dps = 30
def primes_upto(N):
    s = np.ones(N+1, bool); s[:2]=False
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]
PR = primes_upto(2_000_000)
def factor(q):
    f={}; d=2
    while d*d<=q:
        while q%d==0: f[d]=f.get(d,0)+1; q//=d
        d+=1
    if q>1: f[q]=f.get(q,0)+1
    return f
def coeff(m, j):
    """main-term coefficient A_j with S_j(x) ~ A_j x (log x)^(w-1)"""
    g = math.gcd(j, m); q = m//g; jp = j//g
    w = mp.exp(-2j*mp.pi*j/m)
    fq = factor(q)
    phi = 1
    for p,e in fq.items(): phi *= (p-1)*p**(e-1)
    # G_q(1)
    logG = mp.mpc(0)
    for p in PR:
        p = int(p)
        if p in fq: logG += w*mp.log(1-mp.mpf(1)/p)
        else: logG += w*mp.log(1-mp.mpf(1)/p) - mp.log(1-w/p)
    # tail p > 2e6: each term ~ (w - w^2)/(2p^2) ... ignore (O(1e-7))
    loc = mp.mpc(1)
    for p,e in fq.items():
        loc *= w**(e-1)*(w-1)/(1-w/p)
    return mp.exp(logG)/phi*loc/mp.gamma(w), w
if __name__ == "__main__":
    for m in [3,4,5,6,7,8,11,17,19,20]:
        A, w = coeff(m,1)
        print(m, mp.nstr(A,8), 'arg', mp.nstr(mp.arg(A),6), '|A|', mp.nstr(abs(A),6), 'rate', mp.nstr(-mp.im(w),5), 'decay', mp.nstr(mp.re(w)-1,5))

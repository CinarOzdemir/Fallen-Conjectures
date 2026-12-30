# Dead end (side study), step 2: s_a = limsup |W_a(x)| / x^(log2 a) from the exact profile.  Run after wa_profile_prep.py: python wa_limsup.py
import numpy as np, sys
f = np.load('f_s.npy'); e = np.load('e_s.npy')
def s_of(a, n=None):
    ff, ee = (f, e) if n is None else (f[:0], e[:0])
    d = np.where(ee % 2 == 0, 1.0, -1.0) * np.power(float(a), ee.astype(np.float64))
    T = d.sum()
    D = np.cumsum(d)
    # group equal f (only m=1 has f=0 exactly; ties negligible)
    P = np.power(float(a), -f) * (D - T/(1+a))
    j = np.argmax(np.abs(P))
    return P[j], f[j], T
for a in [2,2.01,2.05,2.1,2.2,2.3,2.5,2.75,3,3.5,4,5,6,8,10,15,20,50,100,1000,2000]:
    p,u,T = s_of(a)
    print(f"a={a:8}  s_a~{abs(p):.6f}  sign={'+' if p>0 else '-'} at u={u:.6f} (2^u={2**u:.6f})  T={T:.6f}")

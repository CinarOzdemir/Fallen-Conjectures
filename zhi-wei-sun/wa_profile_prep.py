# Dead end (side study): limiting profile of W_a(x) = sum (-a)^Omega(n), Johnston-Leong-Tudzi Conjectures 1.4 and 5.1.
# Step 1: sort odd m <= M by frac(log2 m) and store Omega(m) - floor(log2 m).  Run: python wa_profile_prep.py 2e7
import numpy as np, sys, math
M = int(float(sys.argv[1])) if len(sys.argv)>1 else 10**7
# Omega sieve
Om = np.zeros(M+1, dtype=np.int8)
spf_lim = int(M**0.5)+1
is_p = np.ones(M+1, dtype=bool); is_p[:2]=False
for i in range(2, spf_lim):
    if is_p[i]: is_p[i*i::i]=False
primes = np.nonzero(is_p)[0]
for p in primes:
    q = int(p)
    while q <= M:
        Om[q::q] += 1
        q *= p
m = np.arange(1, M+1, 2)
om = Om[m].astype(np.int64)
l = np.log2(m.astype(np.float64))
fl = np.floor(l).astype(np.int64)
f = l - fl
order = np.argsort(f, kind='stable')
f_s = f[order]; e_s = (om - fl)[order]
np.save('f_s.npy', f_s); np.save('e_s.npy', e_s)
print("saved", len(m))

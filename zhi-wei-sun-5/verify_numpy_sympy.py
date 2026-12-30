"""verify_numpy_sympy.py -- independent check of the failure of Sun's Conjecture 2.4(ii) (arXiv:1208.2683).
For every prime p <= N (numpy sieve, smallest-prime-factor table for factoring p-1, Python's built-in pow):
  b(p) = least b >= 1 such that -b is a primitive root mod p  (so -b(p) is the largest negative primitive root).
Lists the sequences p_n(a) for a = -2 and a = -3 (and others with b <= BMAX), tests p_{n+1} < p_n^{1+1/n}
by 40-digit mpmath logs, and decides every case with margin < 1e-6 by exact big-integer powers.
usage: python verify_numpy_sympy.py N [BMAX=6]
"""
import sys, numpy as np, mpmath as mp
from sympy.ntheory import is_primitive_root
from sympy import isprime
mp.mp.dps = 40
N = int(sys.argv[1]); BMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 6
spf = np.zeros(N + 1, dtype=np.int32)
for i in range(2, int(N**0.5) + 1):
    if spf[i] == 0:
        blk = spf[i*i::i]; m = blk == 0; blk[m] = i; spf[i*i::i] = blk
primes = np.nonzero(spf[2:] == 0)[0] + 2
spf_l = spf  # numpy array; spf[k]==0 means k prime
def dpf(m):
    fs = []
    while m > 1:
        r = int(spf_l[m]) or m
        fs.append(r)
        while m % r == 0: m //= r
    return fs
seqs = {b: [] for b in range(1, BMAX + 1)}
for p in primes.tolist():
    if p < 3: continue
    fs = dpf(p - 1)
    e = [(p - 1) // r for r in fs]
    b = 1
    while True:
        g = p - b
        if g > 0 and all(pow(g, k, p) != 1 for k in e): break
        b += 1
    if b <= BMAX: seqs[b].append(p)
print("# N =", N, " primes:", len(primes))
for b in range(1, BMAX + 1):
    L = seqs[b]; fails = []
    for n in range(1, len(L)):          # L[n-1] = p_n, L[n] = p_{n+1}
        pn, pn1 = L[n-1], L[n]
        d = (n + 1) * mp.log(pn) - n * mp.log(pn1)   # > 0 iff inequality holds
        if d < mp.mpf('1e-6'):
            exact_fail = pn1**n >= pn**(n + 1)
            fails.append((n, pn, pn1, float(d), exact_fail))
    print("a=-%d count=%d first=%s last=%s" % (b, len(L), L[:5], L[-1] if L else None))
    for f in fails: print("   n=%d p_n=%d p_n+1=%d margin(log)=%.6g exact_fail=%s" % f)
# certificates for the decisive pair
for p in (51459203, 51460433):
    if p <= N:
        print(p, "prime:", isprime(p), " -1,-2,-3 primitive roots:", [is_primitive_root(p - b, p) for b in (1, 2, 3)])

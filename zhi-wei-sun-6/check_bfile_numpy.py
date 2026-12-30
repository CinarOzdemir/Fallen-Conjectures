"""check_bfile_numpy.py -- cross-check of the least-n values against Sun's OEIS b-file b248030.txt (n = 1..10000).
For each m <= 10000 computes a(m) = least n >= 1 with (m+n) | phi(m)*sigma(n), using a numpy divisor-sum sieve
(sigma) and a numpy totient sieve, vectorised over n; compares every value with the b-file and reports the
largest a(m)/m.  Independent of scan_conj48ii.c (different language and code), same definition.
usage: python check_bfile_numpy.py oeis_b248030.txt
"""
import sys, numpy as np
M = 10000; L = 40 * M
sig = np.zeros(L + 1, dtype=np.int64)
for d in range(1, L + 1):
    sig[d::d] += d
phi = np.arange(M + 1, dtype=np.int64)
for p in range(2, M + 1):
    if phi[p] == p:
        phi[p::p] -= phi[p::p] // p
bfile = {}
for line in open(sys.argv[1]):
    if line.strip() and not line.startswith('#'):
        a, b = map(int, line.split()); bfile[a] = b
n = np.arange(1, L + 1, dtype=np.int64)
bad = 0; worst = (0, 0, 0)
for m in range(1, M + 1):
    ok = np.nonzero((phi[m] * (sig[1:] % (m + n))) % (m + n) == 0)[0]
    a = int(n[ok[0]])
    if bfile.get(m) != a: bad += 1; print("MISMATCH", m, a, bfile.get(m))
    if m > 2 and a / m > worst[0]: worst = (a / m, m, a)
print(f"compared {len(bfile)} b-file values, mismatches = {bad}; largest a(m)/m for 2<m<=10000: {worst[0]:.6f} at m={worst[1]} (a={worst[2]})")

"""verify_numpy.py: second, independent implementation of the direct check (compare with direct_check.c).

For every prime p_n <= N (default 1e9) computes m(n) = log p_n - theta(p_n)/n - 1 - 1/L - 3/L^2 with
numpy float64 (segmented sieve by numpy slicing; theta carried across segments as a Python float plus
np.cumsum inside a segment). Reports failures with n >= 264, min m(n) over n >= 264, and min of m(n)*L^3
over p_n >= 1e6, to be compared with `direct_check 1000000000`.

Float error: |error in theta(p_n)| <= n * 2^-52 * theta(p_n) < 6 for p_n <= 1e9, i.e. < 1.2e-7 in m(n),
negligible against the margins (about 1e-3).

Usage: python verify_numpy.py [N]
"""
import sys, math
import numpy as np

N = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**9
r = int(math.isqrt(N)) + 1
small = np.ones(r + 1, dtype=bool); small[:2] = False
for i in range(2, int(r**0.5) + 1):
    if small[i]:
        small[i * i::i] = False
base = np.nonzero(small)[0]
SEG = 10**7
theta = 0.0; count = 0
bad = 0; minm = (1e9, 0); minr = (1e9, 0); lastfail = 0
for lo in range(0, N + 1, SEG):
    hi = min(lo + SEG - 1, N)
    s = np.ones(hi - lo + 1, dtype=bool)
    if lo == 0:
        s[:2] = False
    for p in base:
        if p * p > hi:
            break
        st = max(p * p, (lo + p - 1) // p * p)
        s[st - lo::p] = False
    ps = np.nonzero(s)[0].astype(np.float64) + lo
    if len(ps) == 0:
        continue
    L = np.log(ps)
    th = theta + np.cumsum(L)
    n = count + np.arange(1, len(ps) + 1, dtype=np.float64)
    m = L - th / n - 1 - 1 / L - 3 / L**2
    ok = n >= 264
    f = np.nonzero((~ok) & (m <= 0))[0]
    if len(f):
        lastfail = int(n[f[-1]])
    sel = np.nonzero(ok)[0]
    if len(sel):
        bad += int(np.sum(m[sel] <= 1e-12))
        j = sel[np.argmin(m[sel])]
        if m[j] < minm[0]:
            minm = (float(m[j]), int(n[j]))
        sel2 = sel[ps[sel] >= 1e6]
        if len(sel2):
            rr = m[sel2] * L[sel2]**3
            j = np.argmin(rr)
            if rr[j] < minr[0]:
                minr = (float(rr[j]), int(n[sel2[j]]))
    theta = float(th[-1]); count += len(ps)
print("N = %d  pi(N) = %d  theta(N) = %.6f" % (N, count, theta))
print("largest n < 264 with m(n) <= 0:", lastfail)
print("n >= 264 with m(n) <= 1e-12:", bad)
print("min m(n) over n>=264: %.6e at n=%d" % minm)
print("min m(n)*L^3 over p_n>=1e6: %.6f at n=%d" % minr)

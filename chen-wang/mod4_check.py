# mod4_check.py -- exact check of Wang-Krattenthaler Conjecture 11.3 (arXiv:2201.12415).
# (q;q)_{4n}^d/(q^4;q^4)_n^d = sum_m c_m(n) q^m, degree D = 6 d n^2, d in {1,2,3} (delta in the paper).
# Claims (11.6)-(11.8): c_{4m}>=0, c_{4m+2}<=0 for all m; c_{4m+1}<=0 for 0<=m<=L1, c_{4m+3}>=0 for 0<=m<=L3, with
#   n even: L1 = L3 = (6dn^2-8)/8;  n odd: L1 = (6dn^2-8+2d)/8, L3 = (6dn^2-6d+8[d=3])/8,
# except the two listed coefficients c_71(5) = -1, c_79(5) = 1 for d = 1 (these are reported, not filtered).
# Usage: python mod4_check.py d N0 N1
import sys, time
from flint import fmpz_poly
def poly(n, d):
    fs = [fmpz_poly([1] + [0]*(j-1) + [-1]) for j in range(1, 4*n+1) if j % 4] * d
    while len(fs) > 1:
        fs = [fs[a]*fs[a+1] if a+1 < len(fs) else fs[a] for a in range(0, len(fs), 2)]
    return fs[0]
d = int(sys.argv[1]); t0 = time.time()
for n in range(int(sys.argv[2]), int(sys.argv[3])+1):
    c = [int(x) for x in poly(n, d).coeffs()]
    D = 6*d*n*n; assert len(c) == D+1
    assert all(c[i] == (-1)**(d*n)*c[D-i] for i in range(D+1))   # (skew-)palindromy
    if n % 2 == 0: L1 = L3 = (6*d*n*n-8)/8
    else: L1 = (6*d*n*n-8+2*d)/8; L3 = (6*d*n*n-6*d+8*(d == 3))/8
    bad = []
    for i, x in enumerate(c):
        m, l = divmod(i, 4)
        if (l == 0 and x < 0) or (l == 2 and x > 0) or (l == 1 and m <= L1 and x > 0) or (l == 3 and m <= L3 and x < 0):
            bad.append((i, x))
    print(f"d={d} n={n} violations_in_stated_ranges={bad} count={len(bad)}", flush=True)
print(f"elapsed {time.time()-t0:.1f}s")

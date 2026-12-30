# mod7_check.py -- exact check of Wang-Krattenthaler Conjecture 11.5 (arXiv:2201.12415),
# restated as Conjecture 1.5 by Berkovich-Dhar (Exp. Math., arXiv:2407.13788).
# P_n(q) = (q;q)_{7n}/(q^7;q^7)_n = prod_{1<=j<=7n, 7 does not divide j} (1-q^j) = sum_m d_m(n) q^m.
# Claims: d_{7m}>=0 and d_{7m+1},d_{7m+3},d_{7m+4},d_{7m+6}<=0 for all m,n (11.9);
#         d_{7m+5} >=0 then <=0 with one sign change near m = 3*alpha*n^2, alpha ~ 0.302 (11.10).
# Exact integer polynomial products with python-flint (fmpz_poly), product tree.
# Usage: python mod7_check.py N0 N1      (checks every n in [N0,N1])
# Output per n: violations of (11.9) as (exponent, coefficient), count; for class 5: first sign,
# number of sign changes (zeros ignored), exponent where the change occurs, and alpha(n) estimate.
import sys, time
from flint import fmpz_poly
def poly(n, K=7):
    fs = [fmpz_poly([1] + [0]*(j-1) + [-1]) for j in range(1, K*n+1) if j % K]
    while len(fs) > 1:
        fs = [fs[a]*fs[a+1] if a+1 < len(fs) else fs[a] for a in range(0, len(fs), 2)]
    return fs[0]
t0 = time.time(); total = 0
for n in range(int(sys.argv[1]), int(sys.argv[2])+1):
    c = [int(x) for x in poly(n).coeffs()]
    assert len(c) == 21*n*n + 1 and c == c[::-1]          # degree and palindromy
    bad = [(i, c[i]) for i in range(len(c)) if (i % 7 == 0 and c[i] < 0) or (i % 7 in (1, 3, 4, 6) and c[i] > 0)]
    total += len(bad)
    s = [(i, (c[i] > 0) - (c[i] < 0)) for i in range(5, len(c), 7) if c[i]]
    ch = [s[k+1][0] for k in range(len(s)-1) if s[k][1] != s[k+1][1]]
    alpha = ((ch[0]-5)//7)/(3*n*n) if ch else float('nan')
    print(f"n={n} bad={bad} nbad={len(bad)} class5_first_sign={s[0][1]:+d} class5_changes={len(ch)} at_exp={ch[:3]} alpha~{alpha:.4f}", flush=True)
print(f"total violations {total}; elapsed {time.time()-t0:.1f}s")

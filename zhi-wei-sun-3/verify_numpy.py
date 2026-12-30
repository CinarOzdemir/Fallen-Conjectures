"""Independent check of Sun's Conjecture 1.1 (arXiv:1312.1166) with numpy.

For each modulus m in [1, M] and every a in [0, m) (a^n mod m depends only on a mod m),
compute the residues of a^n + s*n mod m (s = -1 or +1) for n = 1..2p_m - 3 and report
every (m, a) whose residues miss some class.  All a are handled at once as a vector.
Primes come from sympy (not from the C sieve used in search_anmn.c).

usage: python verify_numpy.py M sign        e.g.  python verify_numpy.py 620 -1
"""
import sys
import numpy as np
from sympy import prime

M, s = int(sys.argv[1]), int(sys.argv[2])
fails = []
for m in range(1, M + 1):
    T = 2 * prime(m) - 3
    a = np.arange(m, dtype=np.int64)
    pw = np.ones(m, dtype=np.int64) % m          # a^0
    seen = np.zeros((m, m), dtype=bool)          # seen[a, residue]
    rows = np.arange(m)
    for n in range(1, T + 1):
        pw = (pw * a) % m
        seen[rows, (pw + s * n) % m] = True
        if n % m == 0 and seen.all():
            break
    cnt = seen.sum(axis=1)
    for aa in np.nonzero(cnt < m)[0]:
        missing = np.nonzero(~seen[aa])[0].tolist()
        fails.append((m, int(aa), T, missing))
        print(f"FAIL m={m} a={aa} T={T} missing residues {missing}", flush=True)
print(f"checked m=1..{M}, sign {s:+d}: {len(fails)} failing pairs (m,a)")

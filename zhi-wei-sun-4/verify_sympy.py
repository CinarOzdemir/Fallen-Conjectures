"""Independent check of the first counterexamples to Sun's Conjecture 2.5(ii) (arXiv:1208.2683).

Lists all Proth numbers N = k*2^m + 1 (k odd, 0 < k < 2^m) up to LIMIT by a different
enumeration than proth_scan.c (a set of all (k, m) pairs), tests them with sympy.isprime
(deterministic below 2^64), and then decides the claims with exact integer arithmetic:
  (a) Pr(n+1) < Pr(n)^(1+1/n)  <=>  Pr(n+1)^n < Pr(n)^(n+1).  Every n with float ratio
      R = n*log(Pr(n+1)/Pr(n))/log(Pr(n)) > 0.9 is decided by exact big-integer powers.
  (b) PR(n) < n*Pr(n)/3        <=>  3*PR(n) < n*Pr(n),  PR(n) = Pr(1) + ... + Pr(n)
For every Proth prime used in a counterexample it also prints a Proth certificate: a base a
with a^((N-1)/2) == -1 (mod N), which proves N prime by Proth's theorem.
Optionally compares the list with the OEIS b-file of A080076 (Proth primes).

usage: python verify_sympy.py LIMIT [b080076.txt]      e.g.  python verify_sympy.py 20000000000
"""
import sys
from sympy import isprime

LIMIT = int(sys.argv[1])
proth = set()
m = 1
while (1 << m) + 1 <= LIMIT:
    for k in range(1, 1 << m, 2):
        N = k * (1 << m) + 1
        if N > LIMIT:
            break
        proth.add(N)
    m += 1
P = sorted(N for N in proth if isprime(N))
print(f"Proth numbers <= {LIMIT}: {len(proth)}, Proth primes: {len(P)}")

def cert(N):
    for a in range(2, 200):
        if pow(a, (N - 1) // 2, N) == N - 1:
            return a
    return None

if len(sys.argv) > 2:
    ref = [int(l.split()[1]) for l in open(sys.argv[2]) if l.strip() and not l.startswith('#')]
    L = min(len(ref), len(P))
    print(f"OEIS A080076 b-file: {len(ref)} terms; first {L} agree with this list: {ref[:L] == P[:L]}")

# (a)
from math import log
cand = [n for n in range(1, len(P)) if n * log(P[n] / P[n - 1]) / log(P[n - 1]) > 0.9]  # P[n-1] = Pr(n)
print(f"(a) {len(cand)} indices n with R > 0.9 (decided exactly): {cand}")
fa = [n for n in cand if P[n] ** n >= P[n - 1] ** (n + 1)]
print("(a) n with Pr(n+1) >= Pr(n)^(1+1/n):", fa)
for n in fa:
    if n > 5:
        print(f"    n={n}: Pr(n)={P[n-1]} (Proth cert a={cert(P[n-1])}), Pr(n+1)={P[n]} (cert a={cert(P[n])})")
# (b)
S = 0
fb = []
for n, N in enumerate(P, 1):
    S += N
    if n > 50 and not (3 * S < n * N):
        fb.append(n)
print(f"(b) number of n > 50 with 3*PR(n) >= n*Pr(n): {len(fb)}; first ten: {fb[:10]}")
if fb:
    n = fb[0]
    S = sum(P[:n])
    print(f"    n={n}: Pr(n)={P[n-1]} (Proth cert a={cert(P[n-1])}), PR(n)={S}, 3*PR(n)={3*S}, n*Pr(n)={n*P[n-1]}")

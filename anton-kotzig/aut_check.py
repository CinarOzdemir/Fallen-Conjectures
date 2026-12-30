"""aut_check.py -- enumerate the full automorphism group of a 1-factorization
and test the structure lemmas of SOLUTION.md on it.

usage: python aut_check.py solutions.txt      (same line format as verify_p1f.py)

For each 1-factorization of K_2t it prints |Aut|, and checks
  Lemma 1  (every 2t): an automorphism fixing two factors has no fixed vertex
           and its order divides t or equals 2;
  Theorem  (2t a power of 2): |Aut| divides 2t(2t-1)(2t-2); every element of odd
           prime order p dividing 2t-1 fixes exactly 1 vertex and 0 factors; every
           element of odd prime order dividing t-1 fixes exactly 2 vertices and
           1 factor (containing the edge between them); every involution fixes
           0 vertices, or 2 vertices and exactly 1 factor containing their edge.
  Order-4 facts (2t = 0 mod 4; Ihrig 1986, reproved in SOLUTION.md Step 0):
           no fixed-point-free involution, no element of order divisible by 4,
           the 2-part of |Aut| is at most 2.
  Strong form (2t a power of 2, 2t >= 8): no non-identity element fixes two
           factors, every involution fixes exactly 2 vertices and 1 factor,
           |Aut| divides 2(2t-1)(t-1).
Automorphisms are found by backtracking over vertex images with the induced
factor permutation kept consistent.
"""
import sys
from math import gcd
from verify_p1f import pairs_of, factors_from_starter, factors_from_even


def automorphisms(V, facs):
    """All (sigma, pi): sigma a vertex permutation, pi the induced factor permutation.
    sigma is fixed by sigma(0) and pi; we branch on one vertex image at a time and
    propagate: if pi(i) = j is known and sigma(u) is known, then the i-mate of u
    must go to the j-mate of sigma(u)."""
    n = len(V)
    idx = {v: i for i, v in enumerate(V)}
    nf = len(facs)
    f = [[-1] * n for _ in range(n)]
    mate = [[-1] * n for _ in range(nf)]
    for k, F in enumerate(facs):
        for e in F:
            a, b = (idx[x] for x in e)
            f[a][b] = f[b][a] = k
            mate[k][a] = b
            mate[k][b] = a
    auts = []

    def propagate(sigma, used, pi, piinv, queue):
        while queue:
            w = queue.pop()
            sw = sigma[w]
            for u in range(n):
                su = sigma[u]
                if su < 0 or u == w:
                    continue
                i, j = f[u][w], f[su][sw]
                if pi[i] < 0:
                    if piinv[j] >= 0:
                        return False
                    pi[i] = j
                    piinv[j] = i
                    # every assigned vertex x: mate_i(x) -> mate_j(sigma x)
                    for x in range(n):
                        if sigma[x] >= 0:
                            y, sy = mate[i][x], mate[j][sigma[x]]
                            if sigma[y] < 0:
                                if used[sy]:
                                    return False
                                sigma[y] = sy
                                used[sy] = True
                                queue.append(y)
                            elif sigma[y] != sy:
                                return False
                elif pi[i] != j:
                    return False
            # factors already mapped: images of w's mates are forced
            for i in range(nf):
                if pi[i] >= 0:
                    y, sy = mate[i][w], mate[pi[i]][sw]
                    if sigma[y] < 0:
                        if used[sy]:
                            return False
                        sigma[y] = sy
                        used[sy] = True
                        queue.append(y)
                    elif sigma[y] != sy:
                        return False
        return True

    def rec(sigma, used, pi, piinv):
        try:
            w = sigma.index(-1)
        except ValueError:
            auts.append((tuple(sigma), tuple(pi)))
            return
        for img in range(n):
            if used[img]:
                continue
            s2, u2, p2, q2 = sigma[:], used[:], pi[:], piinv[:]
            s2[w] = img
            u2[img] = True
            if propagate(s2, u2, p2, q2, [w]):
                rec(s2, u2, p2, q2)

    rec([-1] * n, [False] * n, [-1] * nf, [-1] * nf)
    return auts, f


def order(perm):
    n = len(perm)
    seen = [False] * n
    o = 1
    for s in range(n):
        if not seen[s]:
            L = 0
            x = s
            while not seen[x]:
                seen[x] = True
                x = perm[x]
                L += 1
            o = o * L // gcd(o, L)
    return o


def is_pow2(x):
    return x & (x - 1) == 0


def main():
    allok = True
    for line in open(sys.argv[1]):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        tok = line.split()
        prs = pairs_of(line)
        if tok[0] == "starter":
            V, facs = factors_from_starter(int(tok[1]), prs)
        else:
            V, facs = factors_from_even(int(tok[1]), prs, int(tok[-2]), int(tok[-1]))
        n = len(V)
        t = n // 2
        auts, f = automorphisms(V, facs)
        G = len(auts)
        bad = []
        for sigma, pi in auts:
            if all(sigma[i] == i for i in range(n)):
                continue
            fixv = [i for i in range(n) if sigma[i] == i]
            fixf = [k for k in range(len(pi)) if pi[k] == k]
            o = order(sigma)
            if len(fixf) >= 2 and (fixv or not (t % o == 0 or o == 2)):
                bad.append(("Lemma1", o, len(fixv), len(fixf)))
            if is_pow2(n):
                p = o  # test only elements of prime order
                if all(p % d for d in range(2, int(p ** 0.5) + 1)):
                    if p == 2:
                        okp = len(fixv) == 0 or (len(fixv) == 2 and len(fixf) == 1 and f[fixv[0]][fixv[1]] == fixf[0])
                    elif (n - 1) % p == 0:
                        okp = len(fixv) == 1 and len(fixf) == 0
                    elif (t - 1) % p == 0:
                        okp = len(fixv) == 2 and len(fixf) == 1 and f[fixv[0]][fixv[1]] == fixf[0]
                    else:
                        okp = False
                    if not okp:
                        bad.append(("Theorem", p, len(fixv), len(fixf)))
        if n % 4 == 0:
            for sigma, pi in auts:
                o = order(sigma)
                nfix = sum(sigma[i] == i for i in range(n))
                if o == 2 and nfix == 0:
                    bad.append(("Ihrig-T2", o))
                if o % 4 == 0:
                    bad.append(("Ihrig-T3", o))
                if is_pow2(n) and n >= 8 and o > 1 and sum(pi[k] == k for k in range(len(pi))) >= 2:
                    bad.append(("two-factors", o))
            if G % 4 == 0:
                bad.append(("2-part", G))
        div = ""
        if is_pow2(n) and n >= 8:
            B2 = 2 * (n - 1) * (t - 1)
            div += f"; divides 2(2t-1)(t-1)={B2}: {B2 % G == 0}"
            if B2 % G:
                bad.append(("strong-order", G))
        if is_pow2(n):
            B = n * (n - 1) * (n - 2)
            div += f"; divides 2t(2t-1)(2t-2)={B}: {B % G == 0}"
            if B % G:
                bad.append(("order", G))
        allok &= not bad
        print(f"K{n} ({tok[0]} {tok[1]}): |Aut| = {G}{div}; violations: {bad[:3] if bad else 'none'}")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()

"""verify_p1f.py -- independent checker for perfect 1-factorizations built from
starters (Z_m, m odd) or even starters (Z_n, n = 2t-2).

It rebuilds every factor from scratch, checks that the factors partition the
edge set of K_{2t}, and checks that EVERY pair of factors (not only the pairs
the symmetry argument says are enough) forms a single Hamilton cycle.

usage:
  python verify_p1f.py starter M  "{1,6} {2,5} {3,4}"
  python verify_p1f.py even    N  "{0,5} {1,3} ..." A B
  python verify_p1f.py file    PATH      (lines 'starter M ...' or 'even N ... A B')
Shares no code with the C searches.
"""
import re
import sys
from itertools import combinations


def pairs_of(text):
    return [(int(a), int(b)) for a, b in re.findall(r"\{\s*(-?\d+)\s*,\s*(-?\d+)\s*\}", text)]


def factors_from_starter(m, pairs):
    INF = "inf"
    elems = sorted(x for p in pairs for x in p)
    assert elems == list(range(1, m)), "pairs must partition Z_m minus {0}"
    diffs = sorted(min((b - a) % m, (a - b) % m) for a, b in pairs)
    assert diffs == list(range(1, (m - 1) // 2 + 1)), "each difference class must occur once"
    facs = []
    for g in range(m):
        F = [frozenset(((a + g) % m, (b + g) % m)) for a, b in pairs]
        F.append(frozenset((g, INF)))
        facs.append(F)
    return list(range(m)) + [INF], facs


def factors_from_even(n, pairs, a, b):
    assert n % 2 == 0
    I1, I2 = "inf1", "inf2"
    elems = sorted([x for p in pairs for x in p] + [a, b])
    assert elems == list(range(n)), "pairs plus a,b must partition Z_n"
    diffs = sorted(min((y - x) % n, (x - y) % n) for x, y in pairs)
    assert diffs == list(range(1, n // 2)), "each difference class except n/2 must occur once"
    facs = []
    for i in range(n):
        F = [frozenset(((x + i) % n, (y + i) % n)) for x, y in pairs]
        F += [frozenset(((a + i) % n, I1)), frozenset(((b + i) % n, I2))]
        facs.append(F)
    M = [frozenset((x, x + n // 2)) for x in range(n // 2)] + [frozenset((I1, I2))]
    facs.append(M)
    return list(range(n)) + [I1, I2], facs


def check(vertices, facs):
    V = len(vertices)
    assert len(facs) == V - 1, "need 2t-1 factors"
    seen = set()
    for F in facs:
        cover = [v for e in F for v in e]
        assert len(F) == V // 2 and len(set(cover)) == V, "factor is not a perfect matching"
        for e in F:
            assert len(e) == 2 and e not in seen, "edge repeated"
            seen.add(e)
    assert len(seen) == V * (V - 1) // 2, "edges do not cover K_2t"
    mates = []
    for F in facs:
        d = {}
        for e in F:
            x, y = tuple(e)
            d[x] = y
            d[y] = x
        mates.append(d)
    bad = 0
    for i, j in combinations(range(len(facs)), 2):
        A, B = mates[i], mates[j]
        start = vertices[0]
        v, steps, useA = start, 0, True
        while True:
            v = A[v] if useA else B[v]
            useA = not useA
            steps += 1
            if v == start and useA:
                break
        if steps != V:
            bad += 1
    return bad, len(facs) * (len(facs) - 1) // 2


def main():
    mode = sys.argv[1]
    jobs = []
    if mode == "file":
        for line in open(sys.argv[2]):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            tok = line.split()
            if tok[0] == "starter":
                jobs.append(("starter", int(tok[1]), line, None, None))
            elif tok[0] == "even":
                a, b = int(tok[-2]), int(tok[-1])
                jobs.append(("even", int(tok[1]), line, a, b))
    elif mode == "starter":
        jobs.append(("starter", int(sys.argv[2]), sys.argv[3], None, None))
    else:
        jobs.append(("even", int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])))
    allok = True
    for kind, n, text, a, b in jobs:
        prs = pairs_of(text)
        if kind == "starter":
            V, facs = factors_from_starter(n, prs)
        else:
            V, facs = factors_from_even(n, prs, a, b)
        bad, tot = check(V, facs)
        ok = bad == 0
        allok &= ok
        print(f"K{len(V)} ({kind} in Z_{n}): 1-factorization OK; {tot - bad}/{tot} pairs Hamiltonian -> {'PERFECT' if ok else 'NOT perfect'}")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()

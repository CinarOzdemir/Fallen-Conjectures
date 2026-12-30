# |Aut(G)| for the four groups of order 63 (Z63, Z3xZ21, Z3x(Z7:Z3), Z7:Z9), by brute force over generator images.
# Usage: python aut_groups63.py   (a few seconds)
# |Aut(G)| for all four groups of order 63, by brute force on generator images.
# Elements are normal forms; multiplication is done in a faithful permutation representation.
from itertools import product
def perm_group(gens, n):
    idp = tuple(range(n)); seen = {idp}; frontier = [idp]
    mul = lambda p, q: tuple(p[q[i]] for i in range(n))   # p after q
    while frontier:
        nf = []
        for x in frontier:
            for g in gens:
                y = mul(g, x)
                if y not in seen: seen.add(y); nf.append(y)
        frontier = nf
    return sorted(seen), mul
def cyc(n, k, off=0, tot=None):  # n-cycle shift by k on points off..off+n-1
    p = list(range(tot)); 
    for i in range(n): p[off+i] = off + (i+k) % n
    return tuple(p)
def count_aut(gens, n, name):
    G, mul = perm_group(gens, n); idx = {g:i for i,g in enumerate(G)}
    assert len(G) == 63, (name, len(G))
    e = tuple(range(n))
    def order(g):
        k, x = 1, g
        while x != e: x = mul(g, x); k += 1
        return k
    # words: express every element as a word in gens via BFS
    word = {e: []}; frontier = [e]
    while frontier:
        nf = []
        for x in frontier:
            for j, g in enumerate(gens):
                y = mul(g, x)
                if y not in word: word[y] = [j] + word[x]; nf.append(y)
        frontier = nf
    def ev(w, imgs):
        x = e
        for j in reversed(w): x = mul(imgs[j], x)
        return x
    cands = [[h for h in G if order(h) == order(g)] for g in gens]
    cnt = 0
    for imgs in product(*cands):
        # homomorphism test: map is well defined iff for all x and generators, f(g x) = f(g) f(x)
        f = {x: ev(word[x], imgs) for x in G}
        if len(set(f.values())) != 63: continue
        if all(f[mul(g, x)] == mul(imgs[j], f[x]) for j, g in enumerate(gens) for x in G):
            cnt += 1
    print(name, "|Aut| =", cnt)
# Z63
count_aut([cyc(63,1,0,63)], 63, "Z63")
# Z3 x Z21 on 3+21 points
count_aut([cyc(3,1,0,24), cyc(21,1,3,24)], 24, "Z3xZ21")
# F21 = Z7 : Z3 on 7 points (x -> x+1, x -> 2x), times Z3 on 3 extra points
a = tuple([(i+1)%7 for i in range(7)] + [7,8,9]); b = tuple([(2*i)%7 for i in range(7)] + [7,8,9]); c = tuple(list(range(7)) + [8,9,7])
count_aut([a, b, c], 10, "Z3x(Z7:Z3)")
# Z7 : Z9 with kernel Z3: on 7+9 points, generator of Z9 acts as x->2x on Z7 and as a 9-cycle
a2 = tuple([(i+1)%7 for i in range(7)] + list(range(7,16))); b2 = tuple([(2*i)%7 for i in range(7)] + [7+((i+1)%9) for i in range(9)])
count_aut([a2, b2], 16, "Z7:Z9")

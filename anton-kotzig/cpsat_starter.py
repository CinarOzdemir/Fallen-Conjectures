"""CP-SAT search for a perfect starter in Z_m (gives a 1-rotational perfect
1-factorization of K_{m+1}).  Usage: python cpsat_starter.py m timelimit workers
Starter: pairs {x,y} partitioning Z_m minus {0}, each difference +-d used once.
F_0 = S + {0,inf}; F_g = F_0 + g.  Perfect iff F_0 u F_g is a Hamilton cycle
for g = 1..(m-1)/2 (the others follow by translation)."""
import sys, time
from ortools.sat.python import cp_model

m = int(sys.argv[1]); TL = float(sys.argv[2]); W = int(sys.argv[3])
INF = m
md = model = cp_model.CpModel()
pairs = {}
for x in range(1, m):
    for y in range(x + 1, m):
        pairs[(x, y)] = md.NewBoolVar(f"p{x}_{y}")
def P(a, b):
    a %= m; b %= m
    if a == 0 or b == 0 or a == b: return None
    return pairs[(min(a, b), max(a, b))]
for x in range(1, m):
    md.AddExactlyOne([v for (a, b), v in pairs.items() if a == x or b == x])
for d in range(1, (m - 1) // 2 + 1):
    md.AddExactlyOne([v for (a, b), v in pairs.items() if (b - a) % m in (d, m - d)])
for g in range(1, (m - 1) // 2 + 1):
    arcs = []
    # undirected edges among Z_m nodes
    for u in range(m):
        for v in range(u + 1, m):
            contrib = [c for c in (P(u, v), P(u - g, v - g)) if c is not None]
            if not contrib: continue
            a1 = md.NewBoolVar(""); a2 = md.NewBoolVar("")
            md.Add(a1 + a2 == sum(contrib))
            arcs.append((u, v, a1)); arcs.append((v, u, a2))
    for u in (0, g):  # fixed edges {0,inf} in F_0 and {g,inf} in F_g
        a1 = md.NewBoolVar(""); a2 = md.NewBoolVar("")
        md.Add(a1 + a2 == 1)
        arcs.append((u, INF, a1)); arcs.append((INF, u, a2))
    md.AddCircuit(arcs)

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = TL
solver.parameters.num_workers = W
t = time.time()
st = solver.Solve(md)
el = time.time() - t
print(f"m={m} status={solver.StatusName(st)} time={el:.1f}s", flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    S = sorted(k for k, v in pairs.items() if solver.Value(v))
    print("starter:", S)
    # independent check
    def cycles(F, G):
        adjF = {}; adjG = {}
        for a, b in F: adjF[a] = b; adjF[b] = a
        for a, b in G: adjG[a] = b; adjG[b] = a
        seen = set(); cnt = 0
        for s in adjF:
            if s in seen: continue
            cnt += 1; x = s; use = 0
            while True:
                seen.add(x); x = adjF[x] if use == 0 else adjG[x]; use ^= 1
                if x == s and use == 0: break
                if x in seen and use == 0: break
        return cnt
    F0 = S + [(0, INF)]
    sh = lambda F, g: [((a + g) % m if a != INF else INF, (b + g) % m if b != INF else INF) for a, b in F]
    bad = [g for g in range(1, m) if cycles(F0, sh(F0, g)) != 1]
    print("non-Hamiltonian shifts:", bad)

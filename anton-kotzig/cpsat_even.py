"""CP-SAT search for a perfect even starter in Z_{2t-2} (Wolfe/Pike construction),
giving a perfect 1-factorization of K_{2t}.
Usage: python cpsat_even.py 2t timelimit workers [seed]
Even starter: t-2 disjoint pairs in Z_{2t-2}, missing two elements a,b, whose
differences cover each +-d, d in 1..t-2, exactly once (difference t-1 unused).
F_0 = E + {a,inf1} + {b,inf2}; F_i = F_0 + i; M = {x,x+t-1} + {inf1,inf2}.
Perfect iff F_0 u F_i Hamiltonian for i=1..t-1 and M u F_0 Hamiltonian."""
import sys, time
from ortools.sat.python import cp_model

N = int(sys.argv[1]); TL = float(sys.argv[2]); W = int(sys.argv[3])
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
t = N // 2; n = 2 * t - 2; h = t - 1          # group Z_n, half = h
I1, I2 = n, n + 1                              # infinity nodes
md = cp_model.CpModel()
pairs = {}
for x in range(n):
    for y in range(x + 1, n):
        if (y - x) % n != h:
            pairs[(x, y)] = md.NewBoolVar(f"p{x}_{y}")
def P(a, b):
    a %= n; b %= n
    if a == b or (b - a) % n == h: return None
    return pairs[(min(a, b), max(a, b))]
q1 = [md.NewBoolVar(f"q1_{x}") for x in range(n)]
q2 = [md.NewBoolVar(f"q2_{x}") for x in range(n)]
for x in range(n):
    md.Add(sum(v for (a, b), v in pairs.items() if a == x or b == x) + q1[x] + q2[x] == 1)
md.AddExactlyOne(q1); md.AddExactlyOne(q2)
md.Add(q1[0] == 1)                             # translation symmetry: a = 0
for d in range(1, h):
    md.AddExactlyOne([v for (a, b), v in pairs.items() if (b - a) % n in (d, n - d)])
def add_circuit(edge_terms):
    """edge_terms: dict {(u,v) u<v : list of literals (sum must equal arc pair)} or const 1"""
    arcs = []
    for (u, v), terms in edge_terms.items():
        a1 = md.NewBoolVar(""); a2 = md.NewBoolVar("")
        if terms == 1: md.Add(a1 + a2 == 1)
        else: md.Add(a1 + a2 == sum(terms))
        arcs.append((u, v, a1)); arcs.append((v, u, a2))
    md.AddCircuit(arcs)
def F_edges(shift):
    """edges of F_shift as dict (u,v)->list of literals"""
    E = {}
    for (a, b), v in pairs.items():
        u1, v1 = (a + shift) % n, (b + shift) % n
        E.setdefault((min(u1, v1), max(u1, v1)), []).append(v)
    for x in range(n):
        y = (x + shift) % n
        E.setdefault((y, I1), []).append(q1[x])
        E.setdefault((y, I2), []).append(q2[x])
    return E
F0 = F_edges(0)
for i in range(1, h + 1):
    Fi = F_edges(i); U = {}
    for k, l in F0.items(): U.setdefault(k, []).extend(l)
    for k, l in Fi.items(): U.setdefault(k, []).extend(l)
    add_circuit(U)
# M u F_0
U = {k: list(l) for k, l in F0.items()}
for x in range(h):
    k = (x, x + h)
    if k in U: raise SystemExit("M edge clash")
    U[k] = 1
U[(I1, I2)] = 1
add_circuit(U)

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = TL
solver.parameters.num_workers = W
solver.parameters.random_seed = seed
t0 = time.time(); st = solver.Solve(md); el = time.time() - t0
print(f"K_{N} even-starter status={solver.StatusName(st)} time={el:.1f}s", flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    E = sorted(k for k, v in pairs.items() if solver.Value(v))
    a = [x for x in range(n) if solver.Value(q1[x])][0]
    b = [x for x in range(n) if solver.Value(q2[x])][0]
    print("E =", E, "a =", a, "b =", b)

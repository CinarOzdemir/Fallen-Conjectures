"""predict_crossings.py: heuristic location of sign changes of S_d(x) from the zeros of L(s, (d/.)).

Loads the zeros and coefficients saved by zeros_and_prediction.py and evaluates
    P(u) = B_d + 2 * sum_gamma w(gamma) * Re(c_rho * exp(i gamma u)),    u = log x,
with Fejer weights w(gamma) = 1 - gamma/T (they damp the truncation error). P(u) models S_d(x)/sqrt(x).

1. Validation: compares P with the exact S_d(x)/sqrt(x) at chunk ends from scan_twisted.c
   (correlation and RMS difference), so the model is only trusted after it reproduces known data.
2. Prediction: scans u in [u_from, u_to] and reports where Sun's sign is most strongly violated by P,
   and the first u (if any) where it is violated at all. These are guesses that must be checked exactly
   (sublinear_twisted.c); they prove nothing.

Run: python predict_crossings.py zeros_d-4.json chunks.txt [log10_from log10_to]
"""
import sys, json, math
import numpy as np
import mpmath as mp
from sympy import primefactors
from sympy.functions.combinatorial.numbers import kronecker_symbol as K

Z = json.load(open(sys.argv[1]))
d = Z["d"]; T = Z["T"]
g = np.array(Z["zeros"]); c = np.array(Z["c_re"]) + 1j * np.array(Z["c_im"])
w = 1 - g / T
q = abs(d)
chi = [int(K(d, r)) for r in range(q)]
prod = 1.0
for p in primefactors(q):
    prod *= 1 - 1 / p
B = float(-(1 + mp.sqrt(2) * int(K(d, 2))) * prod / mp.dirichlet(0.5, chi))
SIGN = {-4: -1, -7: -1, -8: -1, 8: -1, 5: 1, -3: 1, -11: 1, 24: -1, 28: -1}[d]
COL = {-4: 1, -7: 2, -8: 3, 8: 4, 5: 5, -3: 6, -11: 7, 24: 8, 28: 9}[d]


def P(u):
    u = np.atleast_1d(u)
    out = np.full(u.shape, B)
    for k in range(0, len(u), 20000):
        uu = u[k:k + 20000]
        out[k:k + 20000] += 2 * np.real(np.exp(1j * np.outer(uu, g)) @ (w * c))
    return out


print(f"d={d}: {len(g)} zeros up to T={T}, B_d={B:.4f}, Sun's sign {SIGN:+d}")
# 1. validation against exact data
xs, ys = [], []
for line in open(sys.argv[2]):
    a = line.split(); x = int(a[0])
    if x >= 10**6:
        xs.append(x); ys.append(int(a[COL]) / math.sqrt(x))
xs = np.array(xs, dtype=float); ys = np.array(ys)
sel = np.unique(np.linspace(0, len(xs) - 1, min(len(xs), 4000)).astype(int))
pv = P(np.log(xs[sel]))
print(f"validation on {len(sel)} chunk ends in [{xs[0]:.3g}, {xs[-1]:.3g}]: corr={np.corrcoef(pv, ys[sel])[0, 1]:.3f}  "
      f"rms(P - data)={np.sqrt(np.mean((pv - ys[sel])**2)):.3f}  rms(data - B)={np.sqrt(np.mean((ys[sel] - B)**2)):.3f}")
i = np.argmax(SIGN * -ys)
print(f"data: worst value of S/sqrt(x) at chunk ends = {ys[i]:.4f} at x = {xs[i]:.6g}; model there P = {P(np.log(xs[i]))[0]:.4f}")
# 2. prediction
lo = float(sys.argv[3]) if len(sys.argv) > 3 else 10; hi = float(sys.argv[4]) if len(sys.argv) > 4 else 30
u = np.arange(lo * math.log(10), hi * math.log(10), 0.25 / g.max())
pu = P(u)
viol = SIGN * pu      # > 0 means Sun's sign holds in the model
order = np.argsort(viol)[:1]
print(f"model over x in [1e{lo:g}, 1e{hi:g}]: most violating point x = 1e{u[order[0]] / math.log(10):.4f}, P = {pu[order[0]]:.4f}")
first = np.nonzero(viol < 0)[0]
if len(first):
    print(f"first model crossing at x ~ 1e{u[first[0]] / math.log(10):.4f} (P = {pu[first[0]]:.4f})")
else:
    print("no model crossing in this range; closest approach above")
# list the five deepest local minima of the margin
idx = [k for k in range(1, len(viol) - 1) if viol[k] <= viol[k - 1] and viol[k] <= viol[k + 1]]
idx = sorted(idx, key=lambda k: viol[k])[:6]
for k in sorted(idx):
    print(f"   local closest approach: x = 1e{u[k] / math.log(10):.4f}  P = {pu[k]:.4f}")

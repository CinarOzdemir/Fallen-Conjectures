# Proof of Chen–Choi Conjecture 1 (and the equivalent Conjecture 2)

The statement and definitions are in `CONJECTURE.md`. Short version: for x > 0, the conjecture claims (−1)ⁿ[ln F(x)]⁽ⁿ⁾ > 0 for every n = 0, 1, 2, …, where F(x) = Γ(1/x)Γ(3/x)/Γ(2/x)² is Gurland's ratio T(1/x, 3/x) and Γ is the gamma function. In other words, ln F is strictly completely monotonic on (0, ∞).

## Result

**Theorem.** For every x > 0,

ln F(x) = ln(4/3) + Σ_{n≥1} ln[(nx + 2)² / ((nx + 1)(nx + 3))] = ln(4/3) + ∫₀^∞ e^(−xt) ρ(t) dt,  with ρ(t) = (1/t) Σ_{n≥1} e^(−t/n)(1 − e^(−t/n))² > 0.

Consequently ln F(x) > ln(4/3) > 0, and (−1)ᵐ[ln F]⁽ᵐ⁾(x) = ∫₀^∞ tᵐ e^(−xt) ρ(t) dt > 0 for every m ≥ 1. So ln F is strictly completely monotonic on (0, ∞).

This is exactly Conjecture 1. Conjecture 2 follows from it through the identity (22) that Chen and Choi prove (their Theorem 3).

| part of the statement | how it is settled |
|---|---|
| n = 0: ln F(x) > 0 | product formula, every factor exceeds 1 (Steps 1–2) |
| n ≥ 1: (−1)ⁿ[ln F]⁽ⁿ⁾(x) > 0 | Laplace representation with positive density (Steps 2–3) |
| Conjecture 2, all n | identity (22) of the paper applied to L (Step 4) |

## Proof (by hand)

**Step 1: a product formula for F.**
- Weierstrass's product 1/Γ(z) = z·e^(γz)·Π_{n≥1}(1 + z/n)e^(−z/n) holds for all complex z, with absolute and locally uniform convergence (γ is Euler's constant).
- Apply it to Γ(y)Γ(3y)/Γ(2y)² with y > 0. The prefactors give (2y)²/(y·3y) = 4/3. The factors e^(γz) and e^(−z/n) cancel, because y + 3y − 2·2y = 0. So Γ(y)Γ(3y)/Γ(2y)² = (4/3)·Π_{n≥1}(1 + 2y/n)²/((1 + y/n)(1 + 3y/n)).
- Put y = 1/x and multiply the n-th factor through by n²x²: F(x) = (4/3)·Π_{n≥1}(nx + 2)²/((nx + 1)(nx + 3)).
- So ln F(x) = ln(4/3) + Σ_{n≥1} φ(nx), where φ(u) = ln[(u + 2)²/((u + 1)(u + 3))] = ln[1 + 1/((u + 1)(u + 3))], because (u + 2)² = (u + 1)(u + 3) + 1. In particular 0 < φ(u) < 1/((u + 1)(u + 3)) < 1/u² for u > 0.

**Step 2: φ is a Laplace transform with a positive density.**
- Frullani's integral: for a, b, u > 0, ln[(u + b)/(u + a)] = ∫₀^∞ (e^(−at) − e^(−bt)) e^(−ut) dt/t.
- Write φ(u) = ln[(u + 2)/(u + 1)] − ln[(u + 3)/(u + 2)]. Then φ(u) = ∫₀^∞ e^(−ut) k(t) dt with k(t) = (e^(−t) − 2e^(−2t) + e^(−3t))/t = e^(−t)(1 − e^(−t))²/t.
- k(t) > 0 for t > 0, and k(t) ≤ t, since 1 − e^(−t) ≤ t and e^(−t) ≤ 1.
- Differentiating under the integral sign (dominated by t^(m+1) e^(−u₀t) on u ≥ u₀ > 0): (−1)ᵐ φ⁽ᵐ⁾(u) = ∫₀^∞ tᵐ e^(−ut) k(t) dt > 0, and also (−1)ᵐ φ⁽ᵐ⁾(u) ≤ ∫₀^∞ t^(m+1) e^(−ut) dt = (m + 1)!/u^(m+2).

**Step 3: summing over n.**
- For fixed n, d^m/dx^m φ(nx) = nᵐ φ⁽ᵐ⁾(nx). By Step 2, 0 < (−1)ᵐ nᵐ φ⁽ᵐ⁾(nx) ≤ nᵐ (m + 1)!/(nx)^(m+2) = (m + 1)!/(n² x^(m+2)).
- So for each m ≥ 0 the series Σ_n (d^m/dx^m) φ(nx) converges uniformly on [x₀, ∞) for every x₀ > 0 (Weierstrass M-test with Σ 1/n²). By the theorem on termwise differentiation of uniformly convergent series of derivatives, ln F is C^∞ and [ln F]⁽ᵐ⁾(x) = Σ_n nᵐ φ⁽ᵐ⁾(nx).
- Hence (−1)ᵐ[ln F]⁽ᵐ⁾(x) = Σ_n (−1)ᵐ nᵐ φ⁽ᵐ⁾(nx) > 0 for m ≥ 1, each term being positive. For m = 0, ln F(x) = ln(4/3) + Σ φ(nx) > ln(4/3) > 0.
- Substituting t = ns in φ(nx) = ∫ e^(−nxt) k(t) dt gives φ(nx) = ∫₀^∞ e^(−xs) k(s/n)/n ds, and k(s/n)/n = e^(−s/n)(1 − e^(−s/n))²/s. Summing (Tonelli, all terms ≥ 0) gives the representation with ρ in the Theorem. ρ is finite: ρ(t) ≤ (1/t)[Σ_{n≤t} 1 + Σ_{n>t} t²/n²] ≤ 3 for t ≥ 1, and ρ(t) ≤ t·ζ(2) for t < 1.

**Step 4: Conjecture 2.**
- With L(y) = ln Γ(y) + ln Γ(3y) − 2 ln Γ(2y) − ln(4/3) we have L(1/x) = ln F(x) − ln(4/3).
- Chen and Choi's Theorem 3 (proved there by induction; `identity22_check.py` re-checks it symbolically for n ≤ 8) says (−1)ⁿ dⁿ/dxⁿ [f(1/x)] = y^(n+1) dⁿ/dyⁿ [y^(n−1) f(y)] with y = 1/x, for n ≥ 1.
- With f = L the left side is (−1)ⁿ[ln F]⁽ⁿ⁾(x) > 0 (Step 3), so [y^(n−1)L(y)]⁽ⁿ⁾ > 0 for all y > 0 and n ≥ 1.
- For n = 0, L(y)/y > 0 because L(y) = Σ_n φ(n/y) > 0.

**Conclusion.** Steps 1–3 give (−1)ⁿ[ln F(x)]⁽ⁿ⁾ > 0 for all x > 0 and n ≥ 0, which is Conjecture 1, and Step 4 gives Conjecture 2. ∎

(The proof also gives the exact large-x behaviour: since ρ(t) ~ ζ(2)·t as t → 0, (−1)ⁿ[ln F]⁽ⁿ⁾(x) ~ ζ(2)(n + 1)!/x^(n+2) as x → ∞. For n = 1 this is x³·(−(ln F)′(x)) → π²/3, which `examples.py` confirms: 3.28843 at x = 10⁴ against π²/3 = 3.28987.)

## What the argument also gives

The same argument works for any finite product Π_j Γ(a_j/x)^(w_j) with a_j > 0 and real weights w_j, provided all of these hold:

1. Σ_j w_j = 0 and Σ_j w_j a_j = 0;
2. P(s) = Σ_j w_j e^(−a_j s) ≥ 0 for all s > 0, and P is not identically 0.

Then x ↦ Σ_j w_j ln Γ(a_j/x) + Σ_j w_j ln a_j is strictly completely monotonic on (0, ∞).

**Proof sketch.**
- By Weierstrass's product, Σ_j w_j ln Γ(a_j y) = −Σ_j w_j ln a_j − Σ_n Σ_j w_j ln(1 + a_j y/n). The terms in ln y, γy and y/n vanish by condition (1).
- With y = 1/x, condition (1) again turns −Σ_j w_j ln(1 + a_j/(nx)) into −Σ_j w_j ln(nx + a_j) = ∫₀^∞ e^(−nxt) P(t) dt/t.
- Condition (1) also gives P(0) = P′(0) = 0, so |P(t)| ≤ C·min(t², 1), which gives the same bounds as in Steps 2–3.
- Condition (2) makes every density positive, as in Step 3.

This covers:

- **every Gurland ratio T(p/x, q/x)** with p, q > 0. Here w = (1, 1, −2) and a = (p, q, (p + q)/2), so P(s) = (e^(−ps/2) − e^(−qs/2))² ≥ 0. The kurtosis ratio Γ(1/x)Γ(5/x)/Γ(3/x)² of the generalized Gaussian law is the case p = 1, q = 5.
- **Γ(1/x)Γ(4/x)/(Γ(2/x)Γ(3/x))**, where P(s) = e^(−s)(1 − e^(−s))(1 − e^(−2s)) ≥ 0.

`general_check_arb.py` certifies the alternating signs of orders 1 to 40 for these three instances (T(1/x, 5/x), T(0.3/x, 7/x) and the last product) at seven points each. Condition (2) is sufficient. I did not study whether it is necessary.

## How the solution was found

1. **Choosing the target.**
   - My area was conjectured inequalities and complete monotonicity for special functions. I first screened several candidates numerically.
   - Zhao–Guo–Qi's conjecture on ln Γ(x)/(ln(x² + λ) − ln(x + λ)) turned out to be already disproved (Kupán, Márton and Szász, Acta Univ. Sapientiae Math. 9 (2017), counterexample at λ = 1000; my own check agrees that the threshold is about 212.4).
   - Qi's conjectures on completely monotonic degrees were swept in 2026 (arXiv:2610.33699). Other candidates looked true: Yin–Han–Qi's guess on products of derivatives of xψ′(x) − 1 passed 30 derivative orders, and the monotonicity of the Fisher–Rao beta curvature held on a grid.
   - The Chen–Choi paper was published in 2017 and is cited 8 times. Conjecture 1 was attractive for these reasons:
     - it was supported only by "computer experiments" and three proved orders;
     - the obstacle the authors faced (Laplace transforms naturally live in 1/x, not x) suggested that a representation directly in x was missing, rather than that the claim was false;
     - a quick structural question, namely what the expansion of ln F at x = ∞ looks like, answered itself.
2. **Computer experiments.**
   - A Taylor-composition test in mpmath, and then `cm_check_arb.py` with Arb ball arithmetic, showed the alternating sign pattern for all orders n ≤ 60 at 15 points from x = 0.01 to x = 1000. No sign violation appeared, so I switched to proof mode.
3. **Reasoning.**
   - Expanding ln F(x) in powers of 1/x gives ln(4/3) + Σ_k (−1)^k ζ(k)(1 + 3^k − 2^(k+1)) x^(−k)/k.
   - Its Borel transform, Σ c_k t^(k−1)/(k−1)!, resums by ζ(k) = Σ n^(−k) into (1/t)Σ_n (e^(−t/n) − 2e^(−2t/n) + e^(−3t/n)). This is a sum of squares (1/t)Σ e^(−t/n)(1 − e^(−t/n))², so it is positive.
   - That suggested the Weierstrass product, where the exponential factors cancel exactly because 1 + 3 = 2·2. The rest of the proof (Frullani plus termwise differentiation) is routine.
4. **Independent verification.**
   - `cm_check_arb.py` evaluates the derivatives from the definition of F with rigorous error balls. It uses neither the product formula nor the Laplace representation.
   - `representation_check.py` checks the product formula numerically against mpmath's loggamma, evaluates ρ and checks ρ > 0 at sample points, and compares the Laplace moments ∫ tⁿ e^(−xt) ρ(t) dt by quadrature with numerical derivatives of ln F. The comparison covers n = 0, 1, 2, 5 at x = 0.5, 1, 3.
   - `conj2_check_arb.py` checks Conjecture 2 directly for n ≤ 40 at nine points. `identity22_check.py` re-checks the paper's identity (22) with sympy.

Computation alone could only ever have supported the conjecture at finitely many points and orders. The reasoning gave the proof, the explicit positive Laplace density, the exact asymptotics, and the generalisation to all Gurland ratios T(p/x, q/x).

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `cm_check_arb.py` | Python (python-flint) | rigorous ball-arithmetic Taylor coefficients of ln F at 15 points, x = 0.01 … 1000; certifies (−1)ⁿ[ln F]⁽ⁿ⁾ > 0 for n ≤ N from the definition only | `python cm_check_arb.py 60` | all 15 × 61 signs certified (`cm_check_arb_output.txt`); under 1 s |
| `conj2_check_arb.py` | Python (python-flint) | same for Conjecture 2, [xⁿ⁻¹L(x)]⁽ⁿ⁾ > 0, n ≤ 40, nine points | `python conj2_check_arb.py 40` | all certified (`conj2_check_arb_output.txt`); under 1 s |
| `representation_check.py` | Python (mpmath) | checks the product formula and the Laplace representation (values and moments n = 0, 1, 2, 5) against loggamma and numerical derivatives; prints ρ(t) at sample t | `python representation_check.py` | product formula agrees with loggamma to within 1.5·10⁻²⁹; Laplace values and moments agree to at least 12 significant digits (`representation_check_output.txt`); 449 s |
| `identity22_check.py` | Python (sympy) | symbolic check of the paper's identity (22) for n = 1 … 8 | `python identity22_check.py` | True for all n (`identity22_check_output.txt`) |
| `general_check_arb.py` | Python (python-flint) | rigorous sign check, orders 1 … 40, of the generalisation for T(1/x,5/x), T(0.3/x,7/x), Γ(1/x)Γ(4/x)/(Γ(2/x)Γ(3/x)) | `python general_check_arb.py 40` | all certified (`general_check_arb_output.txt`) |
| `examples.py` | Python (python-flint) | the numbers used in the examples (values, first three derivatives, limits) | `python examples.py` | `examples_output.txt` |

Dependencies: python-flint (`pip install python-flint`, version 0.9.0 was used), mpmath and sympy. The numerical checks support the proof but are not part of it.

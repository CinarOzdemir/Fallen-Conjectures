# Disproof of Kalmykov–Karp Conjecture 1

The statement and definitions are in `CONJECTURE.md`. Short version: for p ≤ q, positive parameters a, b satisfying condition (13), μ ≥ 1 and real shifts α, β ≥ 0, the conjecture claims that every Taylor coefficient δ_m of the generalized Turánian Δ_f(α, β; x) = f(μ+α)f(μ+β) − f(μ)f(μ+α+β) is ≥ 0, where f(μ; x) = Σ G(μ+n)xⁿ/n! and G(t) = ∏Γ(aᵢ+t)/∏Γ(b_j+t).

## Result

**Theorem.** (a) For p = 1, q = 3, a = (3), b = (1/10, 1/10, 1/10), μ = 1 and α = β = 1/10, condition (13) holds and δ₁ = −0.0655408475589… < 0.
(b) For every μ > 0 (in particular every μ ≥ 1) and all a, b > 0, take p = 1, a₁ = a, and q equal denominator parameters b_j = b with q ≥ b/a. Then (13) holds, and for all q large enough δ₁(h, h) < 0 for all sufficiently small h > 0.

Part (a) contradicts Conjecture 1 directly (α = β, so also α ≤ β + 1). Part (b) shows that no lower bound on μ can repair it. Both also contradict the coefficient claim of Conjecture 2 (take its first parameter group empty).

| part of the statement | how it is settled |
|---|---|
| witness (a), sign of δ₁ for small equal shifts | by hand (Steps 1–3) |
| witness (a) at the explicit shift h = 1/10 | computer-assisted: Arb ball arithmetic (`counterexample_arb.py`), confirmed by `independent_check_mpmath.py` |
| every μ (part (b)) | by hand (Step 4); explicit certified instances for μ = 1, 2, 5, 10, 20 (`examples.py` (d)) |

More certified witnesses (`counterexample_arb_output.txt`), all with μ = 1 unless stated:

| witness | p, q | a | b | α = β | δ₁ |
|---|---|---|---|---|---|
| W1 | 0, 3 | – | (1/10)³ | 1/10 | −0.00662276027039 |
| W2 = (a) | 1, 3 | 3 | (1/10)³ | 1/10 | −0.0655408475589 |
| W3 | 3, 3 | (10, 10, 10) | (1/10)³ | 1/100 | −1.40804807140·10³⁸ |
| W4 (μ = 10) | 1, 25 | 1 | (1/10)²⁵ | 1/10 | −1.74699036731·10⁻³⁰¹ |

In each case δ₀ > 0 and the integer shift α = 1 gives positive δ₀, …, δ₃, as Theorem 3 predicts. For W4, δ₃ and δ₅ are negative as well. The function-level claim Δ_f(α, β; x) ≥ 0 survives: Δ_f > 0 at x = 0.01, 0.1, 1, 10, 100 for all four witnesses (`independent_check_mpmath_output.txt`). For W1 the set of equal shifts with δ₁ < 0 is (0, h*) with h* = 0.23871233823 on the grid tested (`examples.py` (c)).

## Proof (by hand)

**Step 1: a closed form for δ₁.**
- Since Γ(z+1) = zΓ(z), G(t+1) = G(t)R(t) with R(t) = ∏(aᵢ+t)/∏(b_j+t), the function R_{p,q} of the paper.
- Putting this into δ₁ = G(μ+α)G(μ+β+1) + G(μ+α+1)G(μ+β) − G(μ)G(μ+α+β+1) − G(μ+1)G(μ+α+β) gives
  δ₁ = G(μ+α)G(μ+β)[R(μ+α) + R(μ+β)] − G(μ)G(μ+α+β)[R(μ) + R(μ+α+β)].
- For α ∈ ℕ the paper only needs R to be decreasing. For small real shifts the *convexity* of R enters, and it can beat the log-concavity of G.

**Step 2: the small-shift limit.**
- Let u = ln G, so u'' = Σψ'(aᵢ+t) − Σψ'(b_j+t), and let D = u'(μ+1) − u'(μ) = Σ1/(aᵢ+μ) − Σ1/(b_j+μ) (because ψ(x+1) − ψ(x) = 1/x).
- With α = β = h, Taylor's theorem gives G(μ)G(μ+2h)/G(μ+h)² = exp(u(μ) + u(μ+2h) − 2u(μ+h)) = 1 + h²u''(μ) + O(h³), and R(μ) + R(μ+2h) = 2R(μ+h) + h²R''(μ) + O(h³).
- Hence δ₁ = G(μ+h)²[2R(μ+h) − (1 + h²u'')(2R(μ+h) + h²R'')] + O(h³) = −h²G(μ)²[2R(μ)u''(μ) + R''(μ)] + O(h³).
- Since ln R(t) = u(t+1) − u(t), R'' = R·(D² + u''(t+1) − u''(t)). So
  **δ₁(h, h) = h²·G(μ)G(μ+1)·Φ + O(h³), with Φ = −D² − u''(μ) − u''(μ+1).**
- So δ₁(h, h) < 0 for all small h > 0 whenever Φ < 0. (`examples.py` (b) checks this numerically: for W2, δ₁/(h²G(μ)G(μ+1)) = −0.52116014 at h = 10⁻⁴, against Φ = −0.52157001.)

**Step 3: witness (a) has Φ < 0.**
- (13) for p = 1, q = 3: e₃(b)/e₁(a) = (1/1000)/3 = 1/3000 ≤ e₂(b) = 3/100. ✓
- D = 1/4 − 3/(11/10) = −109/44, so D² = 11881/1936 > 6.1368.
- Bounds on ψ'(x) = Σ_{n≥0} 1/(x+n)²: since 1/t² is convex, 1/(x+n)² < ∫ from x+n−½ to x+n+½ of dt/t² for n ≥ 1, so ψ'(x) < 1/x² + 1/(x+½). Also 1/(x+n)² > ∫ from x+n to x+n+1 of dt/t², so ψ'(x) > 1/x.
- −u''(1) − u''(2) = 3[ψ'(11/10) + ψ'(21/10)] − [ψ'(4) + ψ'(5)]. Using ψ'(21/10) = ψ'(11/10) − 100/121 gives 3[2ψ'(11/10) − 100/121] < 3[100/121 + 2/(8/5)] = 3·(0.82645 + 1.25) < 6.2294, and ψ'(4) + ψ'(5) > 1/4 + 1/5 = 0.45.
- So Φ < −6.1368 + 6.2294 − 0.45 < −0.35 < 0. The exact value is Φ = −0.52157001.

**Step 4: every μ.**
- Take p = 1, a₁ = a > 0 and b₁ = … = b_q = b > 0. Then (13) reads b^q/a ≤ q·b^{q−1}, that is, q ≥ b/a.
- Φ(q) = −(q/(b+μ) − 1/(a+μ))² + q[ψ'(b+μ) + ψ'(b+μ+1)] − [ψ'(a+μ) + ψ'(a+μ+1)] is a quadratic polynomial in q with leading coefficient −1/(b+μ)² < 0, so Φ(q) < 0 for all large q.
- By Step 2, for such q, δ₁(h, h) < 0 for all small h > 0, at any prescribed μ.

**Conclusion.** Step 3 with Step 2 shows that witness (a) has δ₁(h, h) < 0 for all sufficiently small h > 0, with p ≤ q, (13), μ = 1 and α = β ≤ β + 1. This contradicts Conjecture 1. Step 4 shows the same failure for every μ, so the restriction μ ≥ 1 is not the issue. ∎

(The computer check pins down an explicit shift: at h = 1/10, Arb gives δ₁ = [−0.0655408475589 ± 1.44·10⁻¹⁵].)

## How the solution was found

1. **Choosing the target.**
   - In this round, several candidates (the Karp–Zhang coefficient-wise log-concavity conjectures, Gaunt's Conjecture 2.4, the Krätzel-function Turán conjecture of Baricz–Jankov–Pogány, Qiu–Ma–Xiang's Conjecture 6.2, Yang's Toader–Qi and Neuman–Sándor conjectures) all looked true numerically. Others had been resolved already (Kalmykov–Karp Conjecture 3 by Sokal, JMAA 2022; BPV Question 8 by arXiv:2610.37725).
   - While reading Sokal's paper on Conjecture 3, I went back to the same Kalmykov–Karp paper (arXiv November 2016; Analysis Mathematica 2017; 6 citing papers on Semantic Scholar).
   - Conjecture 1 was attractive for these reasons:
     - the authors themselves had found failures just below the conjectured range (μ < 1), a sign of fragility;
     - a single coefficient δ₁ is an explicit, finite expression in gamma functions;
     - the integer-shift proof uses only the monotonicity of R, so real shifts could expose convexity effects.
2. **Computer experiments.**
   - A random search (p ≤ 3, q ≤ 4, (13) enforced, μ ≥ 1, random real shifts) found δ₁ < 0 within a few thousand samples, at p = 0, q = 4 with small b's.
   - I then checked that integer shifts reproduce Theorem 3 (`examples.py` (a): 300 random parameter sets, no negative δ_m for m ≤ 8).
3. **Reasoning in parallel.**
   - The question was why small denominator parameters break the claim. The closed form of Step 1 shows the competition between log-concavity of G and convexity of R. Expanding in the shift gave the criterion Φ < 0 (Step 2).
   - The criterion predicted the simplest families: p = 0, q = 3, b → 0, μ = 1 gives Φ → 3(π²/3 − 1) − 9 < 0. It also predicted the large-q construction for any μ (Step 4) and the balanced case p = q = 3 (W3), which my first try at h = 1/10 missed. Step 2 showed that h had to be smaller, and h = 1/100 works.
4. **Independent verification.**
   - `counterexample_arb.py` computes δ_m directly from the gamma-ratio definition with Arb balls (256 bits) and checks (13) in exact rational arithmetic.
   - `independent_check_mpmath.py` shares no code: it evaluates f with mpmath's `hyper` (generalized hypergeometric function) and extracts Taylor coefficients by a discretised Cauchy integral on two radii. It agrees with Arb in all printed digits for δ₀–δ₄ of W1–W3 and δ₀–δ₂ of W4. For W4, δ₃ and δ₄ lie below the Cauchy integral's noise floor, and the two radii disagree there, so for those only the Arb values count.
   - Prior-work check (26 December 2026): the 6 papers citing arXiv:1611.06724 on Semantic Scholar (Sokal 2022 treats only Conjecture 3; Karp–Zhang 2023 (arXiv:2305.09029) and the 2024 unimodality-preservation paper (arXiv:2408.01755) do not mention Conjectures 1–2). The authors' later papers (arXiv:1702.03788, 1808.05105) do not revisit it. arXiv searches for "Turánian" and for "Kalmykov Karp" found no resolution, and neither did web searches. I could not read the journal version; the statement used is arXiv v1.

A random search alone found the failure in seconds. The reasoning explained it (convexity of R against log-concavity of G), gave a by-hand proof, and showed that the threshold μ ≥ 1 cannot be repaired.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `counterexample_arb.py` | Python (python-flint) | Arb certificate of δ₀…δ₆ for witnesses W1–W4 from the raw definition (9)–(10); exact check of p ≤ q and (13); integer-shift sanity check | `python counterexample_arb.py` | δ₁ certified negative for W1–W4; 0.43 s; output in `counterexample_arb_output.txt` |
| `independent_check_mpmath.py` | Python (mpmath) | independent δ_m via mpmath `hyper` and a Cauchy integral on radii 0.5 and 1; Δ_f(x) on a grid | `python independent_check_mpmath.py` | agrees with Arb (see above); Δ_f > 0 on the grid; 1.7 s; output in `independent_check_mpmath_output.txt` |
| `examples.py` | Python (mpmath, python-flint) | (a) Theorem 3 sanity check; (b) small-shift limit versus Φ; (c) range of shifts failing for W1; (d) least failing q for μ = 1, 2, 5, 10, 20 with Arb certificates; (e) the worked examples of `CONJECTURE.md` | `python examples.py` (from this folder) | 0 negatives in (a); h* = 0.23871233823; q = 4, 6, 12, 22, 42; 10.5 s; output in `examples_output.txt` |

Dependencies: mpmath and python-flint (version 0.9.0 used). `examples.py` reuses functions from `counterexample_arb.py`, so run it from this folder.

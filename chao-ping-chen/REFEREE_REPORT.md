# Referee report: proof of Chen–Choi Conjecture 1 (complete monotonicity of ln Γ(1/x)Γ(3/x)/Γ(2/x)²)

Files reviewed: `CONJECTURE.md`, `SOLUTION.md`, `representation_check.py` and its output, `cm_check_arb.py`, `identity22_check.py`, plus the other scripts and outputs in this folder. The existing files were not modified. The referee's own scripts are in `C:/Users/OMEN/AppData/Local/Temp/claude/s/498277377804/scratchpad/overnight/referee/scripts/` (`chen_check2.py`, `id22.py` and their outputs).

## Verdict: CORRECT

The proof is short, elementary and complete:

- The Weierstrass product turns ln F(x) − ln(4/3) into Σ_{n≥1} φ(nx), where φ(u) = ln[(u+2)²/((u+1)(u+3))].
- Each φ is the Laplace transform of the positive kernel k(t) = e^(−t)(1 − e^(−t))²/t.
- Termwise differentiation is justified by a uniform M-test bound.

Every step checks out, and the identity holds numerically to about 30 significant digits. The remarks below are about presentation only.

## 1. Derivation of the representation

- **Product formula (Step 1).** From 1/Γ(z) = z e^(γz) Π(1 + z/n)e^(−z/n):
  ln Γ(y) + ln Γ(3y) − 2 ln Γ(2y) = [−ln y − ln 3y + 2 ln 2y] − γ(y + 3y − 4y) − Σ_n [ln(1 + y/n) + ln(1 + 3y/n) − 2 ln(1 + 2y/n) − (y + 3y − 4y)/n].
  - The first bracket is ln(4/3), and the γ and 1/n terms vanish because 1 + 3 = 2·2.
  - Combining the four series termwise is legitimate, since each one converges absolutely.
  - With y = 1/x, the n-th factor equals (nx + 2)²/((nx + 1)(nx + 3)); I checked this with sympy.
  - φ(u) = ln(1 + 1/((u+1)(u+3))) follows from (u+2)² = (u+1)(u+3) + 1, and 0 < φ(u) < 1/u² is correct.
- **Frullani step (Step 2).** φ(u) = ln((u+2)/(u+1)) − ln((u+3)/(u+2)) gives the kernel (e^(−t) − 2e^(−2t) + e^(−3t))/t = e^(−t)(1 − e^(−t))²/t. sympy confirms the factorisation and also evaluates ∫₀^∞ e^(−ut)k(t) dt = ln[(u+2)²/((u+1)(u+3))] in closed form. k > 0 and k(t) ≤ t are correct.
- **Density ρ (Step 3).** The substitution t = s/n gives k(s/n)/n = e^(−s/n)(1 − e^(−s/n))²/s. Summing by Tonelli (all terms ≥ 0) gives ρ(t) = (1/t)Σ_n e^(−t/n)(1 − e^(−t/n))² > 0. This is correct.
- **Bound on ρ.** The stated bound ρ ≤ 3 for t ≥ 1 is right, but it uses Σ_{n>t} 1/n² ≤ 1/⌊t⌋ ≤ 2/t, which is not written out (remark R1). A by-product check: ρ(t) → ∫₀^∞ e^(−a)(1 − e^(−a))²/a² da = 3 ln 3 − 4 ln 2 = 0.5232481437645478… (sympy, 20 digits). This is consistent with ln F(x) ~ (3 ln 3 − 4 ln 2)/x as x → 0⁺ (`CONJECTURE.md`, Example 3) and with the authors' ρ(100) = 0.523248143765.

## 2. Convergence and interchange of limits

- **Differentiation under the integral sign for φ.** The integrand bound t^(m+1) e^(−u₀t) on u ≥ u₀ > 0 is integrable and independent of u, so dominated convergence applies. This gives 0 < (−1)^m φ^(m)(u) ≤ (m+1)!/u^(m+2).
- **Termwise differentiation of Σφ(nx).** |d^m/dx^m φ(nx)| ≤ (m+1)!/(n² x₀^(m+2)) on [x₀, ∞), uniformly. By the M-test, every derived series converges uniformly on [x₀, ∞) for every x₀ > 0, which is exactly the hypothesis of the standard theorem on termwise differentiation. So ln F is C^∞ and [ln F]^(m) = Σ n^m φ^(m)(nx).
- **Laplace form of the derivatives.** The identity (−1)^m[ln F]^(m)(x) = ∫ t^m e^(−xt)ρ(t) dt follows from the termwise formula by the same substitution and Tonelli. Every summand t^m e^(−xt) k(t/n)/n is non-negative, so no domination argument is needed.
- **Strictness.** Each summand (−1)^m n^m φ^(m)(nx) is strictly positive, so the sum is too. For m = 0, ln F > ln(4/3) > 0. The strict inequality (21) of the paper therefore holds for every n ∈ ℕ₀.

## 3. The arguments are 1/x, 2/x, 3/x, not x

This is the crux, and the proof handles it correctly. After the substitution y = 1/x, the product formula gives each factor as a rational function of nx, not of 1/(nx). The proof never composes a function of 1/x with anything. It writes ln F(x) − ln(4/3) directly as Σ φ(nx), with φ completely monotonic in its own variable. Since x ↦ nx is a positive linear rescaling, d^m/dx^m φ(nx) = n^m φ^(m)(nx), so complete monotonicity in x is immediate. The obstacle the paper points to (e^(−t/x) increases in x) never appears: the Laplace variable in the final representation is x itself. I confirmed with independent numerics that the Laplace transform in x reproduces the derivatives of ln F with respect to x, not with respect to 1/x (Section 5).

## 4. Statement and Conjecture 2

I downloaded the paper (files.ele-math.com, MIA 20-43) and compared it with the write-up:

- F(x) = Γ(1/x)Γ(3/x)/Γ²(2/x) is the paper's (5).
- L(x) = ln Γ(x) + ln Γ(3x) − 2 ln Γ(2x) − ln(4/3) is (6), and (7) is L(x) = ln F(1/x) − ln(4/3).
- Conjecture 1 is (21), (−1)^n[ln F(x)]^(n) > 0 for x > 0 and n ∈ ℕ₀.
- Conjecture 2 is (25), [x^(n−1)L(x)]^(n) > 0.
- Theorem 3 is identity (22), stated for n ∈ ℕ.

`CONJECTURE.md` reproduces all of this faithfully.

Step 4 of the solution applies (22) only for n ≥ 1, which is where the paper proves it. It treats n = 0 of Conjecture 2 separately, through L(y)/y > 0 with L(y) = Σφ(n/y) > 0. That is the right treatment. The paper's own chain (24) is slightly loose at n = 0, because ln F(x) > 0 and L(1/x) > 0 differ by ln(4/3); the solution's separate argument avoids this. I re-checked identity (22) symbolically for n = 1…6.

## 5. Numerical verification (independent, high precision)

`chen_check2.py` (mpmath, 30 digits) works as follows:

- It evaluates ρ(t) by summing n ≤ max(40, 6t) directly. The tail Σ_{n>N} g(t/n) is computed exactly, as Σ_k c_k t^k ζ(k, N+1) with c_k the Taylor coefficients of g, so nothing is truncated.
- It tabulates ρ at 960 Gauss–Legendre nodes on [0, 400]. ρ is analytic on (0, ∞), and the cut at 400 costs at most e^(−160).
- It compares the results with the definition through loggamma and with mpmath numerical derivatives.

Results:

- ρ > 0 at all 960 nodes; the minimum is 6.4·10⁻⁵, near t = 0, where ρ ~ ζ(2)t.
- ln F(x) − ln(4/3) agrees with ∫ e^(−xt)ρ dt at x = 0.4, 1, 2.5, 7, 30, with relative differences ≤ 9·10⁻²⁹. It also agrees with the product series Σφ(nx), with differences ≤ 2·10⁻³¹.
- (−1)^m[ln F]^(m)(x) agrees with ∫ t^m e^(−xt)ρ dt for m = 1, 2, 3, 6 at the same five points, with relative differences ≤ 5·10⁻²⁶ (most are 10⁻²⁹ or smaller).
- Spot values: at x = 1, the m = 1 value is exactly 0.5 (this is −(ln F)′(1) = 1/2, from the digamma values), and the m = 2 value is 1.0398681336964528729.

This independently confirms the author's `representation_check_output.txt`, which reports about 12 digits.

## Minor remarks (no effect on correctness)

- **R1 (`SOLUTION.md`, Step 3, last bullet).** "ρ(t) ≤ 3 for t ≥ 1" should show the step Σ_{n>t} t²/n² ≤ t²/⌊t⌋ ≤ 2t. The bound is not needed for the conclusion anyway: Tonelli already gives finiteness of the Laplace integrals for x > 0, since they equal the convergent series.
- **R2 (`SOLUTION.md`, parenthetical after the Conclusion).** The asymptotic (−1)^n[ln F]^(n)(x) ~ ζ(2)(n+1)!/x^(n+2) is stated without proof. It does follow from ρ(t) ~ ζ(2)t as t → 0⁺, which holds by dominated convergence, together with boundedness of ρ and Watson's lemma. One sentence would make this explicit.
- **R3 (`SOLUTION.md`, "What the argument also gives").** I checked the generalisation: Σw_j = Σw_j a_j = 0 and P ≥ 0, P ≢ 0. The algebra, the Frullani form, the O(t²) behaviour of P at 0, and the factorisations P = (e^(−ps/2) − e^(−qs/2))² and P = e^(−s)(1 − e^(−s))(1 − e^(−2s)) are all correct. Strictness needs P ≥ 0 and P ≢ 0, and the latter gives positivity of the integrals because P, an exponential polynomial, has only isolated zeros. That deserves half a sentence.
- **R4 (novelty, outside the scope of correctness).** The argument is classical in spirit (Weierstrass product plus Frullani). The literature check in `CONJECTURE.md` is plausible, but I did not repeat it. The authors may want to search specifically for complete monotonicity of ln T(p/x, q/x) in x, in case the general statement already appears somewhere.

## What I verified and how

| item | method | result |
|---|---|---|
| statement of Conjectures 1–2, (5)–(7), (22) | read the published paper (MIA 20 (2017) 651–659) | matches `CONJECTURE.md` |
| product formula and factor algebra | by hand, plus sympy | correct |
| Frullani kernel and its Laplace transform | sympy closed-form integration | correct |
| termwise differentiation and Tonelli steps | by hand (M-test bound (m+1)!/(n² x₀^(m+2))) | correct |
| complete monotonicity in x despite the 1/x arguments | structural check of the proof, plus numerics | correct |
| identity (22), n = 1…6 | sympy | holds |
| representation and moments at 5 points, m ∈ {0, 1, 2, 3, 6} | 30-digit mpmath with exact tail summation for ρ | agreement to 25–30 digits |
| lim ρ(t) as t → ∞ | sympy numerical integral | 3 ln 3 − 4 ln 2, consistent |

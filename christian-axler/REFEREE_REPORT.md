# Referee report: proof of Axler's Conjecture 3.4

Files reviewed: `CONJECTURE.md`, `SOLUTION.md`, `direct_check.c` and its outputs, `proof_main_check.py`, `proof_alt_check.py`, `small_check.py`, `verify_numpy.py`. The existing files were not modified. The referee's own scripts are in `C:/Users/OMEN/AppData/Local/Temp/claude/s/498277377804/scratchpad/overnight/referee/scripts/` (`axler_algebra.py`, `indep_axler.c` and their outputs).

## Verdict: CORRECT

The analytic argument for x ≥ 2·10¹⁰ is valid. It uses the cited BKLNW bounds only where they hold, and it handles small t through an exact identity, not through the bounds. The algebra and every monotonicity claim check out. An independent program reproduces the computation up to 2·10¹⁰ exactly. The two ranges together cover every n ≥ 264, and n = 263 really fails. Only minor remarks remain, none of which affects correctness.

## 1. The cited bound (BKLNW, Corollary 11.1)

I downloaded arXiv:2002.11068v2 (27 Jan 2021, the latest version; the abstract page lists no erratum) and read Section 3.8. Corollary 11.1 says, in that version:

- (3.37) x(1 − 0.15/(log x)³) < θ(x) **for every x ≥ 19 035 709 163**;
- (3.38) θ(x) < x(1 + 0.024334/(log x)³) **for every x > 1**.

This is exactly what `SOLUTION.md` Step 1 states, with the same ranges. The proof (BKLNW, Section 3.7.4 with X₀ = 19 035 709 163 and X₁ = 1) takes m₃ = 0.15, attained at the prime 19 035 709 163 = p₈₄₁₅₀₈₃₀₂, and M₃ = B_{J,3} = 2.4334·10⁻². The upper bound comes from Büthe's θ(x) < x for x < 10¹⁹ together with BKLNW's Tables 9 and 10 above 10¹⁹. I checked the arXiv version only. I could not open the Math. Comp. 90 (2021) version, so the corollary number and constants in the journal version are unchecked (remark R1).

Uses of the bound in the proof:
- The lower bound (3.37) is applied only to t ∈ [X₁, x] with X₁ = 2·10¹⁰ > 19 035 709 163. Its range is respected.
- The upper bound (3.38) is applied at x ≥ X₁ and at X₁ itself. Its range (x > 1) is respected.

## 2. The integral J(x) = ∫₂^x θ(t)/(t log² t) dt for small t

This is handled correctly. The proof never bounds θ(t) for t < X₁. It splits J(x) = J(X₁) + ∫_{X₁}^x and evaluates J(X₁) through the exact identity J(X₁) = π(X₁) − θ(X₁)/log X₁ (Abel summation, valid for x ≥ 2). Only the upper bound (3.38) at the single point X₁ enters. So C₀ = π(X₁) − X₁(1 + 0.024334/L₁³)/L₁ ≤ J(X₁) is rigorous, given π(X₁).

Two checks:
- With the computed θ(2·10¹⁰) = 19 999 821 762.768, the true J(X₁) = 39 008 294.65 ≥ C₀ = 38 999 242.46, as it must be.
- The only computed input is π(2·10¹⁰) = 882 206 716. My independent sieve reproduces it, and it is the known value. The proof does not depend on it delicately. C₀ − B₁ ≥ 0 holds as long as π(X₁) ≥ 882 197 942.2, and even a negative C₀ − B₁ would cost only 3.6·10⁻⁴ per unit at L₁, against a reserve of about 11.

## 3. Inequality steps and monotonicity

I checked each step by hand and with sympy (`axler_algebra.py`):

- F = π Q − θ = −θ(u + u² + 3u³) + Q J: verified symbolically.
- Signs: Q(L₁) = 22.67 > 0 and Q′(L) = (L³ + L + 6)/L³ > 0, so Q > 0 throughout. This licenses replacing J by a lower bound. The coefficient u + u² + 3u³ is positive, which licenses replacing θ(x) by an upper bound.
- Identity 2 and the step "drop +120∫dt/log⁶t" give a valid lower bound for ∫dt/log²t, with B₁ = G(X₁).
- Identity 3 gives ∫_{X₁}^x dt/log⁵t ≤ (x u⁵ − X₁u₁⁵)/(1 − 5/L₁) ≤ x u⁵/(1 − 5/L₁). This is valid because 1 − 5/log t ≥ 1 − 5/L₁ > 0 for t ≥ X₁.
- I substituted all bounds symbolically into F_lb and confirmed that F_lb·L⁴/x − H(L) = 0 identically, where H is the expression in Step 2. So F(x) ≥ F_lb(x) = x H(L)/L⁴.
- Monotonicity (Step 3):
  - d/dL(13 − 36u − 42u² − 72u³) = 12(3L² + 7L + 18)/L⁴ > 0;
  - 1 + u + 3u² decreases in L;
  - 0 < Q/L < 1;
  - C₀ − B₁ = 8 773.83 > 0, so the last term is positive.
  So H(L) ≥ h₁ for all L ≥ L₁, as claimed.
- Numbers, recomputed in 50-digit mpmath: L₁ = 23.7189981105, C₀ = 38 999 242.4635, B₁ = 38 990 468.6315, h₁ = 11.186623127 > 0. These agree with `proof_main_check_output.txt`.

The bound has a lot of room to spare. For any constants c_U, c_L in place of 0.024334 and 0.15, the argument still works as long as 1.0475·c_U + 1.2671·c_L < 11.402. So a small later correction to BKLNW's constants could not break the proof (remark R2).

## 4. The computation and the overlap

- Overlap: Theorem (a) covers every real x ≥ 2·10¹⁰, hence every prime p_n > 2·10¹⁰ (2·10¹⁰ is not prime). `direct_check.c` covers every prime p_n ≤ 2·10¹⁰, that is n ≤ 882 206 716. Together they cover all n ≥ 264, with no gap.
- Independent re-computation: I wrote `indep_axler.c`. It differs from the author's code in several ways: an odd-only segmented sieve, Neumaier rather than Kahan summation, and a test of the sign of F(p_n) = n·Q(L) − θ(p_n) rather than of D(n) minus the bound. Run to 2·10¹⁰ (2 min 56 s), it gives:
  - π = 882 206 716 and θ(2·10¹⁰) = 19 999 821 762.768212;
  - last failure with n < 264 at n = 263;
  - no n ≥ 264 with margin ≤ 10⁻⁹;
  - minimum margin 1.283057·10⁻³ at n = 881 141 629.
  All of this agrees exactly with `direct_2e10_output.txt`. At 10⁸ it also reproduces θ(10⁸) = 99 987 730.018022.
- The sharpness claim (failure at n = 263, margin −0.00163) is also reproduced by my program (last failure at n = 263).

## 5. Statement checked against the source

I downloaded arXiv:1609.07934v2 (Axler). Inequality (3.7) is D(n) > 1 + 1/log p_n + 3/log² p_n, and Conjecture 3.4 reads "The inequality (3.7) holds for every positive integer n ≥ 264." `CONJECTURE.md` reproduces this faithfully, together with Corollary 3.3 (the range 264 ≤ n ≤ π(10¹⁹), plus n ≥ π(e^{1160159/13}) + 1).

## Minor remarks (no effect on correctness)

- **R1 (`SOLUTION.md`, Step 1, citation).** The corollary number and constants were checked only in arXiv v2. The authors should confirm that the Math. Comp. version numbers it Corollary 11.1 and has the same constants. The arXiv page shows no journal reference.
- **R2 (`SOLUTION.md`, Step 1).** The proof inherits every input of BKLNW: Büthe's θ(x) < x below 10¹⁹, the Platt–Trudgian and Büthe ψ-bounds, and BKLNW's own computations. It would help to state the robustness margin explicitly (1.0475·c_U + 1.2671·c_L < 11.40), which shows the conclusion survives any modest correction of those constants.
- **R3 (`direct_check.c` header and `SOLUTION.md` Step 4, floating point).** The rounding-error claim ("< 10⁻¹⁴") is an estimate, not a proof by interval arithmetic. The comment in `direct_check.c` also covers only p_n ≤ 10¹⁰, while the run goes to 2·10¹⁰. The minimum margin, 1.28·10⁻³, exceeds any plausible long-double error by more than ten orders of magnitude, and two independent programs agree to all printed digits. A fully rigorous write-up would still say so explicitly, or use directed rounding.
- **R4 (`SOLUTION.md`, "What the argument also gives").** The alternative route is supplementary and not needed for the theorem. I checked its citations:
  - BKLNW Table 9 is a bound for |ψ(x) − x|, from Corollary 7.1. So the added 1.4262√x term is required, not merely "in case", and it is included.
  - The 3.79·10⁻⁵/log² x bound for x ≥ 10¹⁹ is quoted in BKLNW Section 1.2 from their extended tables.
  I did not re-derive every regional estimate of that route.
- **R5 (`CONJECTURE.md`, "Later evidence").** I did not verify the literature citations there, including arXiv:2611.32537. They do not affect the proof.

## What I verified and how

| item | method | result |
|---|---|---|
| Corollary 11.1 statement and ranges | read arXiv:2002.11068v2, Section 3.8 and Section 1.2 | matches `SOLUTION.md` exactly |
| conjecture statement | read arXiv:1609.07934v2, Section 3 | matches |
| small-t handling of J | read the proof; numerical check of J(X₁) ≥ C₀ | correct, by an exact identity |
| algebra (F decomposition, F_lb·L⁴/x = H, identities 1 and 2) | sympy (`axler_algebra.py`) | all identities hold |
| monotonicity | symbolic derivatives | all as claimed |
| h₁ and constants | 50-digit mpmath | h₁ = 11.18662313 |
| π(2·10¹⁰), margins for p_n ≤ 2·10¹⁰ | independent C program `indep_axler.c` | identical to the author's output |
| coverage of all n ≥ 264 | comparison of ranges | complete |

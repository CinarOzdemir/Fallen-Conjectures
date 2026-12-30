# Disproof of the Baricz–Ponnusamy Conjecture on I_ν(u)K_ν(u)

The statement and definitions are in `CONJECTURE.md`. Short version: Baricz and Ponnusamy conjecture that for every fixed u > 0 the function ν ↦ P_ν(u) = I_ν(u)K_ν(u) is log-convex on (−1, ∞). Here I_ν and K_ν are the modified Bessel functions of the first and second kind, and log-convex means that ln P_ν(u) is a convex function of ν.

## Result

**Theorem.** For every u > 0, the function ν ↦ I_ν(u)K_ν(u) is not log-convex on (−1, ∞). More precisely:

- (a) for 0 < u ≤ 1/2: P_(−1/2)(u)² > P_(−1)(u)·P_0(u), that is, (1 + e^(−2u))²/(4u²) > I_1(u)K_1(u)·I_0(u)K_0(u);
- (b) for u ≥ 1/2: P_0(u)² > P_(−1/2)(u)·P_(1/2)(u), that is, I_0(u)²K_0(u)² > (1 − e^(−4u))/(4u²).

Either inequality contradicts log-convexity on (−1, ∞) (Step 1). So the conjecture is false, and it fails for **every** u, not just for some.

| part of the statement | how it is settled |
|---|---|
| 0 < u ≤ 1/2 | inequality (a), proved by hand (Step 2) |
| 1/2 ≤ u ≤ 10 | inequality (b), computer-assisted interval arithmetic (Step 3, `interval_proof_middle.py`) |
| u ≥ 10 | inequality (b), proved by hand from explicit bounds on I_0 and K_0 (Step 4) |

A concrete witness: at u = 2, P_0(2) = I_0(2)K_0(2) = 0.259630798346, so P_0(2)² = 0.0674082 > (1 − e^(−8))/16 = 0.0624790. A table of I_0 and K_0 is enough to check this. Equivalently, ln P_ν(2) at ν = 0 lies above the chord joining ν = −1/2 and ν = 1/2.

**Neither convex nor concave.** The opposite property fails as well. With Arb ball arithmetic, P_ν(u)² − P_(ν−1/4)(u)P_(ν+1/4)(u) is certified negative at u = 0.01 for ν = −0.25, 0, 0.5, 1, 2, 5 and 10 (`turan_check_arb.py`, part (b)), so ν ↦ P_ν(u) is not log-concave there either. So the conjecture does not survive with "convex" read as a misprint for "concave". The map below shows where each property holds.

## Proof (by hand, with one computer-assisted range)

**Step 1: what log-convexity would force.**
- If g(ν) = P_ν(u) were log-convex on (−1, ∞), then g(ν)² ≤ g(ν − h)g(ν + h) whenever ν ± h ∈ (−1, ∞).
- Take ν = 0, h = 1/2. This gives P_0² ≤ P_(−1/2)P_(1/2).
- Take ν = −1/2 and let h ↑ 1/2. For fixed u > 0, I_ν(u) and K_ν(u) are entire functions of ν (DLMF §10.25(ii)), so P_ν(u) is continuous in ν on [−1, ∞), and in the limit P_(−1/2)² ≤ P_(−1)P_0. Here P_(−1) = I_(−1)K_(−1) = I_1K_1.
- The elementary formulas I_(±1/2)(u) = √(2/(πu))·(sinh u or cosh u) and K_(1/2)(u) = √(π/(2u))e^(−u) give P_(1/2) = (1 − e^(−2u))/(2u) and P_(−1/2) = (1 + e^(−2u))/(2u). Hence P_(−1/2)P_(1/2) = (1 − e^(−4u))/(4u²) and P_(−1/2)² = (1 + e^(−2u))²/(4u²).
- So it is enough to show that (a) or (b) holds for each u > 0.

**Step 2: small u, inequality (a).**
- I_0(u) = Σ_k (u/2)^(2k)/(k!)² ≤ Σ_k (u²/4)^k/k! = e^(u²/4). In the same way, I_1(u) = Σ_k (u/2)^(2k+1)/(k!(k+1)!) ≤ (u/2)e^(u²/4).
- K_0(u) = ∫₀^∞ e^(−u cosh t) dt. With s = cosh t − 1 this becomes K_0(u) = e^(−u) ∫₀^∞ e^(−us) (s(s + 2))^(−1/2) ds ≤ e^(−u) 2^(−1/2) ∫₀^∞ e^(−us) s^(−1/2) ds = √(π/(2u)) e^(−u).
- u·K_1(u) < 1: (uK_1(u))′ = −uK_0(u) < 0 (DLMF 10.29.4), and uK_1(u) → 1 as u → 0⁺ (DLMF 10.30.2).
- Multiplying the four bounds: u²·P_(−1)P_0 = u²·I_1K_1·I_0K_0 < R(u) := (1/2)√(π/2)·u^(3/2)·e^(u²/2 − u). Multiplying (a) by u², it suffices to show (1 + e^(−2u))²/4 > R(u).
- The left side is decreasing, so on (0, 1/2] it is at least (1 + e^(−1))²/4 = 0.467773…. R is increasing, because (ln R)′ = 3/(2u) + u − 1 > 0 for 0 < u ≤ 1/2. So R(u) ≤ R(1/2) = 0.152273….
- Since 0.467773 > 0.152273, (a) holds for all 0 < u ≤ 1/2.

**Step 3: 1/2 ≤ u ≤ 10, inequality (b), computer-assisted.**
- I_0 is increasing and K_0 is decreasing on (0, ∞), by the series and integral above. g(u) = (1 − e^(−4u))/(4u²) = P_(−1/2)P_(1/2) is decreasing, as the product of the two positive decreasing factors (1 + e^(−2u))/(2u) and (1 − e^(−2u))/(2u). (The second factor is ∫₀¹ e^(−2ux) dx.)
- So on any interval [a, b], I_0(u)K_0(u) ≥ I_0(a)K_0(b) and g(u) ≤ g(a). Hence I_0(a)²K_0(b)² > g(a) implies (b) on all of [a, b].
- `interval_proof_middle.py` splits [1/2, 10] into 40,000 intervals of width 0.0002375. On each it certifies I_0(a)²K_0(b)² − g(a) > 0 with Arb ball arithmetic, which gives rigorous error bounds on I_0, K_0 and exp at the endpoints. All 40,000 intervals are certified. The smallest certified margin is 5.12·10⁻⁶, on the last interval [9.9997625, 10]. (With 4,000 intervals the check fails beyond u ≈ 7.34, because the bracketing is too coarse there.)

**Step 4: u ≥ 10, inequality (b).**
- It is enough to show 2u·I_0(u)K_0(u) > 1, since then P_0² > 1/(4u²) > (1 − e^(−4u))/(4u²).
- *Lower bound for K_0.* In the integral of Step 2 use (s + 2)^(−1/2) = 2^(−1/2)(1 + s/2)^(−1/2) ≥ 2^(−1/2)(1 − s/4), the tangent-line bound for the convex function (1 + x)^(−1/2). This gives K_0(u) ≥ e^(−u) 2^(−1/2) ∫₀^∞ e^(−us)(s^(−1/2) − s^(1/2)/4) ds = √(π/(2u)) e^(−u)(1 − 1/(8u)).
- *Lower bound for I_0.* I_0(u) = (1/π)∫₀^π e^(u cos θ) dθ. With s = 1 − cos θ this is (e^u/π)∫₀² e^(−us)(s(2 − s))^(−1/2) ds. The binomial series of (1 − s/2)^(−1/2) has positive coefficients, so (2 − s)^(−1/2) ≥ 2^(−1/2)(1 + s/4 + 3s²/32) on [0, 2). Therefore I_0(u) ≥ (e^u/(π√2))·(J − E), where:
  - J = ∫₀^∞ e^(−us)(s^(−1/2) + s^(1/2)/4 + 3s^(3/2)/32) ds = √π·u^(−1/2)·(1 + 1/(8u) + 9/(128u²));
  - E is the same integral over [2, ∞). For s ≥ 2 the integrand is at most (15/32)s^(3/2)e^(−us). Also (2 + r)^(3/2) ≤ 2^(3/2)e^(3r/4). Together these give E ≤ (15/32)·2^(3/2)·e^(−2u)/(u − 3/4).
- *Combine.* 2u·I_0K_0 ≥ √(u/π)(J − E)(1 − 1/(8u)) ≥ (1 + 1/(8u) + 9/(128u²) − ε)(1 − 1/(8u)), where ε = √(u/π)·E.
- Expanding, this is at least 1 + 7/(128u²) − 9/(1024u³) − ε.
- For u ≥ 10: 7/(128u²) − 9/(1024u³) ≥ 0.0538/u². Also ε·u² ≤ 0.75·(u/(u − 3/4))·u^(3/2)e^(−2u) ≤ 0.82·10^(3/2)e^(−20) < 10⁻⁷, because u^(3/2)e^(−2u) is decreasing for u > 3/4.
- Hence 2u·I_0(u)K_0(u) > 1 for all u ≥ 10, and (b) holds.

**Conclusion.** Steps 2–4 cover every u > 0 with (a) or (b), and by Step 1 each of them rules out log-convexity of ν ↦ I_ν(u)K_ν(u) on (−1, ∞). The conjecture is false for every fixed u > 0. ∎

(Step 3 is the only computer-assisted step. `analytic_steps_check.py` re-checks every elementary inequality of Steps 2 and 4 numerically at sample points. For example, at u = 1/2 the bound R = 0.152274 lies between the true u²P_(−1)P_0 = 0.104992 and the left side 0.467774. At u = 10 the bound of Step 4 for 2u·I_0K_0 is 1.000538, while the true value is 1.001272.)

## Where ln P_ν(u) is convex in ν (numerical map, not part of the proof)

- For fixed ν and large u, the expansions of I_ν and K_ν (DLMF 10.40.1 and 10.40.2) give I_ν(u)K_ν(u) = (1/(2u))(1 − (4ν² − 1)/(8u²) + O(u⁻⁴)). Hence ln P_ν(u) = −ln(2u) − (4ν² − 1)/(8u²) + O(u⁻⁴), and formally ∂²ln P/∂ν² ≈ −1/u² < 0. So for large u the product is log-*concave* in ν, the opposite of the conjecture.
- For ν > 0 and small u, P_ν(u) → 1/(2ν), whose logarithm is convex in ν.
- `independent_check_mpmath.py` estimates the sign of ∂²ln P_ν(u)/∂ν² from quadrature values by central differences with step 10⁻³ (one implementation, not certified):

| u \ ν | −0.9 | −0.5 | 0 | 0.5 | 1 | 2 | 5 |
|---|---|---|---|---|---|---|---|
| 0.01 | − | − | + | + | + | + | + |
| 0.1 | − | − | + | + | + | + | + |
| 0.5 | − | − | − | + | + | + | + |
| 1 | − | − | − | − | + | + | + |
| 2 | − | − | − | − | − | + | + |
| 5 | − | − | − | − | − | − | + |
| 20 | − | − | − | − | − | − | − |

  (+ convex, − concave.) For each ν ≥ 0 the sign changes once, from convex to concave, at u*(ν). The computed values are u*(0) = 0.34032, u*(0.5) = 0.766483, u*(1) = 1.21639, u*(2) = 2.15287 and u*(5) = 5.07601, so u*(ν) is close to ν for larger ν. Near the left end (ν = −0.9 and ν = −0.5) the function is concave at every u tested. That is why the test at ν = −1/2 in Step 2 works even for tiny u.
- So, numerically, ln P_ν(u) is locally convex in ν only in the region ν ≥ 0, u < u*(ν), which is where the authors' motivating results live. It is concave near ν = −1/2 for every u tested, and concave everywhere tested once u is large.

## How the solution was found

1. **Choosing the target.**
   - My area was conjectured inequalities and log-convexity or complete monotonicity claims for special functions. I had just settled a Chen–Choi conjecture (folder `chao-ping-chen/`) and was screening Bessel-function candidates.
   - The conjecture is in a 2013 Proc. AMS paper and has 12 citations. A 2015 follow-up by the first author calls it an open problem. The authors give no numerical evidence for it.
   - Log-convexity in ν of a product of a log-concave factor (I_ν) and a log-convex factor (K_ν) is a contest between the two factors, which made it a fragile claim.
   - The arXiv version was posted on 16 October 2010, about 16 years before this work.
   - Prior-work check (26 December 2026): I looked through the 12 citing papers on Semantic Scholar, searched arXiv and the web for the conjecture, and read the most relevant follow-ups. Baricz, Jankov Maširević, Ponnusamy and Singh (arXiv:1511.06082) prove a gamma-normalised variant and call the conjecture an open problem. Recent 2026 papers on Bessel products (arXiv:2609.39008, 2612.03642, 2608.03633, 2610.07933) do not mention it. I found no statement that it is false.
   - Caveat: the failure for large u follows from the standard asymptotic expansion. Baricz's later Turán-type bounds for P_ν (Expo. Math. 2015, arXiv:1202.4853, Corollary 2 and Fig. 3) show P_1² > P_0P_2 for larger u, which already contradicts the conjecture, although that paper does not say so. What is new here is the explicit statement and the proof that the conjecture fails for every u > 0, including small u.
2. **Computer experiments.**
   - `turan_check_arb.py` evaluated the midpoint test P_ν² − P_(ν−1/4)P_(ν+1/4) with Arb on a 10 × 8 grid. Violations of log-convexity appeared in the whole column ν = −1/2 and at every ν once u was large. Violations of log-concavity appeared at small u. So the product is neither log-convex nor log-concave.
3. **Reasoning.**
   - The large-u expansion explains the failure: ln P_ν(u) ≈ −ln 2u − (4ν² − 1)/(8u²) is concave in ν.
   - To turn this into a proof valid for *every* u, I looked for midpoint tests where one side is elementary. The orders ±1/2 give closed forms. The test at ν = 0 (against ν = ±1/2) works for u ≥ 1/2, since u*(0) ≈ 0.34. For smaller u it fails, but there the test at ν = −1/2 against the endpoint ν = −1 and ν = 0 works.
   - Elementary series and integral bounds then covered the two ends (u ≤ 1/2 and u ≥ 10), and interval arithmetic covered the middle.
4. **Independent verification.**
   - `independent_check_mpmath.py` recomputes P_ν(u) by numerical quadrature of the integral representations of I_ν and K_ν (DLMF 10.32.4, 10.32.9). It uses neither Arb nor mpmath's Bessel routines. It agrees with mpmath's besseli·besselk to a relative difference of at most 2.1·10⁻²⁹ at six test points. It gives T(2) = 0.00492911786401 (Arb: 0.00492912 ± 2.1·10⁻⁹) and T(10) = 6.36575901775·10⁻⁶ (Arb: 6.36576·10⁻⁶). It also gives S = P_(−1/2)² − P_(−1)P_0 = 9800.61, 81.49, 1.451 and 0.1409 at u = 0.01, 0.1, 0.5 and 1, all positive as Step 2 needs.
   - Dead ends along the way:
     - My first attempt at Step 3 fed Arb a wide ball for u. The enclosure of K_0 on a ball of radius 0.01 around u = 5 was ±0.56, wider than the value, so I replaced it with the monotonicity bracket.
     - A first version of Step 2 on (0, 1] needed the sharp bound I_1K_1 < 1/2. I shortened the range to (0, 1/2] so that crude, fully elementary bounds suffice.
     - Arb at 256 bits could not enclose K_0(100). Scaled functions at 1024 bits fixed this.

Computation alone finds the counterexample in seconds. The reasoning added the explanation (log-concavity at large u), the hand proof that the claim fails for every u, and the map of where the opposite property holds.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `turan_check_arb.py` | Python (python-flint) | (a) certified T = P_0² − (1 − e^(−4u))/(4u²) at u = 0.5, …, 10, 100, with a Bessel-function check of the closed form; (b) certified sign grid of P_ν² − P_(ν−1/4)P_(ν+1/4) | `python turan_check_arb.py` | T > 0 at all nine values of u (T(2) = 0.00492912, T(100) = 6.25109·10⁻¹⁰); both signs occur in (b), with no undecided entries (`turan_check_arb_output.txt`); 0.36 s |
| `interval_proof_middle.py` | Python (python-flint) | Step 3: certifies (b) on all of [1/2, 10] by 40,000 monotonicity-bracketed Arb evaluations | `python interval_proof_middle.py` | all 40,000 certified, minimum margin 5.12·10⁻⁶ (`interval_proof_middle_output.txt`); 4.6 s |
| `analytic_steps_check.py` | Python (python-flint) | numerical sanity check of each elementary inequality in Steps 2 and 4 | `python analytic_steps_check.py` | all True (`analytic_steps_check_output.txt`) |
| `independent_check_mpmath.py` | Python (mpmath) | independent recomputation by quadrature of integral representations; T and S at test points; convexity map and crossover u*(ν) | `python independent_check_mpmath.py` | values and map quoted above (`independent_check_mpmath_output.txt`); 68 s |
| `examples.py` | Python (python-flint) | numbers used in `CONJECTURE.md` | `python examples.py` | `examples_output.txt` |

Dependencies: python-flint (`pip install python-flint`, version 0.9.0 was used) and mpmath.

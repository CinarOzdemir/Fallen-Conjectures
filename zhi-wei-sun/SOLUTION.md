# Disproof of Sun's Conjecture 1.2

The statement and definitions are in `CONJECTURE.md`. Short version: for each m ∈ {3, 4, …, 18, 20}, the conjecture claims that the bias D_m(x) = N_m(x) − x/m has one fixed sign for all x ≥ s(m): negative for m = 4, positive otherwise. Here N_m(x) = #{n ≤ x : m | n − Ω(n)}.

## Result

**Theorem.** For every integer m ≥ 3, as x → ∞,

> D_m(x) = (2|A_m|/m) · x · (log x)^(cos(2π/m) − 1) · [ cos(α_m − sin(2π/m) · log log x) + o(1) ],

where A_m = |A_m|·e^(iα_m) is the explicit nonzero constant of Step 3 below (written A_1 there, the coefficient of the j = 1 term for modulus m). Consequently D_m(x) > 0 for arbitrarily large x and D_m(x) < 0 for arbitrarily large x.

This contradicts the conjecture for all seventeen listed moduli at once: each claim says that D_m keeps one sign forever. The Theorem also answers Sun's Remark 1.7: D₁₉ does change sign infinitely often, but so does every other D_m with m ≥ 3, so m = 19 is not special.

For two moduli the failure is also explicit and well within reach of a computer:

| part of the statement | how it is settled |
|---|---|
| m = 3: N₃(x) > x/3 for all x ≥ 62 | false. **Smallest failure: x = 559,634,345,838 = 2·3⁴·839·4117441**, where N₃(x) = 186,544,781,946 = x/3 exactly (not more). At x + 1 = 559,634,345,839 = 193·2899659823 the count stays the same, so N₃ < x/3 strictly. Much further out, at x = 6·10¹¹: N₃ = 199,987,788,263 < 200,000,000,000 (bias −12,211,736.7). |
| m = 6: N₆(x) > x/6 for all x ≥ 14 | false at x = 1.5625·10¹²: N₆ = 260,408,680,519 < x/6 = 260,416,666,666.7 (bias −7,986,147.7). First sign change lies in (1.546875·10¹², 1.5625·10¹²] |
| m = 4 and m = 5, 7, …, 18, 20 | false by the Theorem; the first failures are far beyond direct computation (see the extrapolation table) |

Exact values of the m = 3 bias, as E(x) = 3·N₃(x) − x (the claim is E(x) > 0):

| x | E(x) |
|---|---|
| 10¹¹ | +173,880,728 |
| 5·10¹¹ | +50,079,079 |
| 5.59375·10¹¹ | +226,736 |
| 559,633,399,808 | +1,813 |
| 559,634,345,837 | +1 |
| **559,634,345,838** | **0** (first failure) |
| 559,634,345,839 | −1 |
| 5.6015625·10¹¹ | −460,059 |
| 6·10¹¹ | −36,635,211 |
| 10¹² | −486,839,335 |
| 10¹³ | −20,348,133,178 |
| 10¹⁴ | −311,075,933,842 |

## Proof (by hand)

Notation: e(t) = e^(2πit). For 1 ≤ j ≤ m − 1, put w_j = e(−j/m) and

> T_j(x) = Σ_{n ≤ x} e(j(n − Ω(n))/m) = Σ_{n ≤ x} e(jn/m) · w_j^Ω(n).

**Step 1: set-up (orthogonality).**
- Summing the roots of unity over j gives 1 exactly when m | n − Ω(n), and 0 otherwise. So N_m(x) = (1/m)(⌊x⌋ + Σ_{j=1}^{m−1} T_j(x)).
- Hence D_m(x) = (1/m) Σ_{j=1}^{m−1} T_j(x) + O(1).
- T_{m−j} is the complex conjugate of T_j. So D_m(x) = (2/m) Re T_1(x) + (1/m) Σ_{j=2}^{m−2} T_j(x) + O(1). For m = 3 the middle sum is empty.

**Step 2: reduce to a multiplicative function on a residue class.**
- Fix j, let g = gcd(j, m), q = m/g, j′ = j/g, and w = w_j. Then e(jn/m) = e(j′n/q) depends only on n mod q, and f(n) = w^Ω(n) is completely multiplicative with |f(n)| = 1.
- Write each n uniquely as n = a·b, where every prime of a divides q and gcd(b, q) = 1. Then T_j(x) = Σ_a f(a) Σ_{b ≤ x/a, (b,q)=1} f(b) · e(j′ab/q).
- On integers b coprime to q, the function b ↦ e(cb/q) (with c = j′a) is a linear combination Σ_χ κ_χ(c)·χ(b) of the Dirichlet characters χ mod q. Its coefficient on the principal character χ₀ is the average (1/φ(q)) Σ_{b mod q, (b,q)=1} e(cb/q) = c_q(c)/φ(q), where c_q is Ramanujan's sum. So the principal character contributes (c_q(j′a)/φ(q)) · Σ_{b ≤ x/a, (b,q)=1} f(b).
- So it is enough to know Σ_{b ≤ y} χ(b) w^Ω(b) for each character χ mod q.

**Step 3: the Selberg–Delange theorem.** (Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, 3rd ed., Theorem II.5.2; the untwisted case is Montgomery–Vaughan, Theorem 7.18, which Sun himself uses as Lemma 2.1.)
- Principal character: Σ_{(b,q)=1} w^Ω(b) b^(−s) = ζ(s)^w · G_q(s), with G_q(s) = Π_{p|q} (1 − p^(−s))^w · Π_{p∤q} (1 − p^(−s))^w (1 − w p^(−s))^(−1).
  - The second product converges absolutely and boundedly for Re s ≥ 2/3, because |w p^(−s)| ≤ 2^(−2/3) < 1. So the hypotheses hold with z = w and |z| = 1, and
  - Σ_{b ≤ y, (b,q)=1} w^Ω(b) = y (log y)^(w−1) · (G_q(1)/Γ(w) + O(1/log y)).
- Non-principal χ: the series is L(s, χ)^w · H(s) with H as above. It is ζ(s)^0 times a function that is holomorphic and of moderate growth in a classical zero-free region of L(s, χ). Since q is fixed, a possible exceptional zero sits at a fixed distance from 1. All main-term coefficients carry 1/Γ(0 − k) = 0, so the sum is O(y·exp(−c√log y)).
- Put this into Step 2. Terms with a > √x contribute O(x^(1/2+ε)), and for a ≤ √x, (log(x/a))^(w−1) = (log x)^(w−1)(1 + O(log a / log x)). This gives T_j(x) = A_j · x (log x)^(w−1) + O(x (log x)^(Re w − 2)), where
  - A_j = G_q(1) / (φ(q) Γ(w)) · Σ_{a | q^∞} w^Ω(a) c_q(j′a)/a.
- The a-sum factors over p^e ∥ q. Because c_{p^e}(n) is 0 if v_p(n) < e − 1, equals −p^(e−1) if v_p(n) = e − 1, and equals p^e − p^(e−1) if v_p(n) ≥ e, the local factor is
  - −w^(e−1) + (1 − 1/p) w^e / (1 − w/p) = w^(e−1)(w − 1)/(1 − w/p).
- So A_j = G_q(1) / (φ(q) Γ(w)) · Π_{p^e ∥ q} w^(e−1)(w − 1)/(1 − w/p).
- If w = −1 (j = m/2), then 1/Γ(−1) = 0 and T_j(x) = O(x·exp(−c√log x)). This term is Sun's S(x), which his Theorem 1.5 shows is o(x).

**Step 4: the j = 1 pair dominates, A_1 ≠ 0, and its phase turns.**
- For j = 1 we have q = m, w = e(−1/m) and Re w − 1 = cos(2π/m) − 1. For 2 ≤ j ≤ m − 2, Re w_j = cos(2πj/m) ≤ cos(4π/m) < cos(2π/m). So every other term is smaller by a power of log x.
- A_1 ≠ 0:
  - Γ has no zeros and no pole at w, so 1/Γ(w) ≠ 0 (w is on the unit circle and w ≠ 1, −1 for m ≥ 3).
  - G_m(1) is a convergent product of nonzero factors, since |w/p| ≤ 1/2.
  - Each local factor w^(e−1)(w − 1)/(1 − w/p) is nonzero because w ≠ 1.
- Write A_1 = |A_1| e^(iα) and (log x)^(w−1) = (log x)^(cos(2π/m) − 1) · e^(−i sin(2π/m) log log x). Then Step 1 gives
  - D_m(x) = (2|A_1|/m) x (log x)^(cos(2π/m) − 1) [cos(α − sin(2π/m) log log x) + O(1/log x) + O((log x)^(cos(4π/m) − cos(2π/m)))].
- Since sin(2π/m) > 0, the angle α − sin(2π/m) log log x decreases without bound. Choose x_k → ∞ with this angle equal to −π − 2πk: then the cosine is −1 and D_m(x_k) < 0 for large k. Choosing the angle −2πk instead gives D_m(x_k) > 0.

**Conclusion.** For every m ≥ 3, D_m(x) takes both signs for arbitrarily large x. The claim "D₄(x) < 0 for all x ≥ s(4)" fails where D₄ > 0, and the claim "D_m(x) > 0 for all x ≥ s(m)" fails for the sixteen other moduli where D_m < 0. ∎

(The computations below confirm the leading term numerically, locate the first sign changes for m = 3 and m = 6, and give explicit counterexamples there.)

## What the argument also gives

The same proof works with any fixed shift. For integers m ≥ 3 and r, #{n ≤ x : n − Ω(n) ≡ r (mod m)} − x/m changes sign infinitely often. Only the phase changes: A_1 is multiplied by e(−r/m).

**Proof sketch.**
- Orthogonality now weights T_j by e(−jr/m). This multiplies the j = 1 coefficient by e(−r/m), which has modulus 1.
- Steps 2–4 are unchanged, so the j = 1 pair still dominates with a nonzero coefficient and a turning phase.

Where the first sign change happens is predicted well by the leading term. Fitting the phase of the exact T₁(x) for x ≤ 10¹⁰ (`extrapolate_phase.py`) predicted the m = 3 sign change at about 10^11.7 ≈ 5·10¹¹ and the m = 6 one at about 10^12.2 ≈ 1.6·10¹². The true values are 5.6·10¹¹ and 1.55·10¹². For the other moduli the turning is slow or other terms still compete at 10¹⁰, and the predicted first failures are far out of reach. A crude linear extrapolation of the phase gives, for example, m = 4 around 10⁹² and m = 19 around 10⁷²²; these are rough guesses, not proven locations. The constants of the leading term:

| m | \|A_m\| | α_m | cos(2π/m) − 1 | sin(2π/m) | D_m(10¹⁰) |
|---|---|---|---|---|---|
| 3 | 1.48 | +1.091 | −1.500 | 0.866 | 16,501,956 |
| 4 | 1.10 | +0.852 | −1.000 | 1.000 | −123,890,734 |
| 5 | 0.374 | +3.030 | −0.691 | 0.951 | 156,242,511 |
| 6 | 0.559 | +1.256 | −0.500 | 0.866 | 75,910,976 |
| 7 | 0.150 | −2.736 | −0.377 | 0.782 | 63,298,784 |
| 8 | 0.191 | +2.112 | −0.293 | 0.707 | 134,268,651 |
| 9 | 0.111 | +3.086 | −0.234 | 0.643 | 54,567,782 |
| 10 | 0.0920 | +1.980 | −0.191 | 0.588 | 134,419,972 |
| 11 | 0.0541 | −2.352 | −0.159 | 0.541 | 2,944,382 |
| 12 | 0.0642 | +1.632 | −0.134 | 0.500 | 65,343,681 |
| 13 | 0.0382 | −2.247 | −0.115 | 0.465 | 545,555 |
| 14 | 0.0317 | +2.283 | −0.099 | 0.434 | 18,317,559 |
| 15 | 0.0208 | +2.336 | −0.086 | 0.407 | 74,949,247 |
| 16 | 0.0470 | +2.971 | −0.076 | 0.383 | 29,911,753 |
| 17 | 0.0222 | −2.104 | −0.068 | 0.361 | 16,291 |
| 18 | 0.0195 | +2.111 | −0.060 | 0.342 | 66,620,122 |
| 19 | 0.0178 | −2.053 | −0.054 | 0.325 | 3,819 |
| 20 | 0.0119 | +2.210 | −0.049 | 0.309 | 41,212,386 |

So the sign change at 1.55·10¹² for m = 6 is proven by exact computation, and the sign changes for every listed modulus are proven by the Theorem. Nothing here depends on unproven hypotheses: no Riemann hypothesis and no linear-independence assumption on zeros.

## How the solution was found

1. **Choosing the target.**
   - The previous conjecture in this folder came from a days-old paper. This time the target had to be cited and credible. A scan of 2024–2026 arXiv titles showed a flood of recent counterexample papers, so I looked for niche statements with real citations that had resisted only numerical checks.
   - The trail started at Johnston–Leong–Tudzi (arXiv:2408.04143, 2024), which studies Sun's bound |Σ_{n≤x} (−2)^Ω(n)| < x. It cites Sun's *On a pair of zeta functions* (IJNT 2016), which Mossinghoff–Trudgian (IJNT 2021), Johnston–Leong–Tudzi (2024) and Manna (arXiv:2607.08318, 2026) all build on.
   - Conjecture 1.2 was attractive for three reasons:
     - it was supported only by computation up to 10¹¹;
     - it asserts a *permanent* sign for sums whose natural tool, Selberg–Delange, produces complex powers (log x)^(w−1), and those rotate;
     - Sun himself suspected that one modulus (19) changes sign, which hinted that the "fixed sign" pattern might be an artefact of small x.
2. **A dead end first: the (−a)^Ω(n) sums.**
   - For W_a(x) = Σ_{n≤x} (−a)^Ω(n) with a ≥ 2, the factor (1 + a·2^(−s))^(−1) gives poles on Re s = log₂ a. Splitting n = 2^k·m with m odd gives the exact limiting profile: limsup |W_a(x)|/x^(log₂ a) = max over j of a^(−f_j)·|Σ_{f_m ≤ f_j} d_m − T/(1+a)|, where f_m = frac(log₂ m), d_m = (−a)^(Ω(m) − ⌊log₂ m⌋) and T = Σ d_m.
   - `wa_profile_prep.py` and `wa_limsup.py` evaluate it. They reproduce the paper's numbers (s₃ ≈ 0.8106, s₁₀ ≈ 0.858, s₁₀₀₀ ≈ 0.998) but give s_a < 1 for each of the 21 values of a tested between 2 and 2000. So Conjecture 1.4 of Johnston–Leong–Tudzi looks **true**. For large a the formula gives s_a ≈ 1 − 2/a, which fits their Conjecture 5.1 (s_a → 1); I did not write out a proof of either. Neither gives a disproof, so I moved on. Sun's |W(x)| < x itself (a = 2) also looks true: the profile maximum is about 0.98.
3. **The bias conjecture.**
   - Writing D_m through the characters e(j(n − Ω(n))/m) shows at once that the j = 1 term behaves like x (log x)^(w−1) with w = e(−1/m). That is, the size decays slowly and the phase *turns* with log log x. If its coefficient is nonzero, no fixed sign can survive. Computing the coefficient (Steps 2–3) showed it never vanishes.
   - I checked the leading term against exact sums. `brute_counts.c` sieves Ω(n) and sums T₁(x) for all eighteen moduli up to 10¹⁰ (about 2.5 minutes). `compare_theory.py` shows T₁(x)/(A₁ x (log x)^(w−1)) → 1. For m = 3 the ratio is 0.978 + 0.352i at 8.4·10⁶ and 0.997 + 0.305i at 10⁸, drifting like 1/log x as Selberg–Delange predicts.
4. **Explicit counterexamples.**
   - Extrapolating the phase put the m = 3 sign change near 5·10¹¹, five times past the 2021 search bound.
   - Brute force there takes hours. Instead, `sublinear_count.c` counts n ≤ x exactly by the pair (Ω(n) mod m, n mod m) in about x^(3/4) time. It combines a Lucy–Hedgehog prime count per residue class with a min_25-style recursion over the completely multiplicative map n ↦ (Ω(n), n mod m).
   - It agrees exactly with `brute_counts.c` at x = 10⁸ (m = 3, 4, 5, 6, 7, 11, 19, 20) and at x = 10¹⁰ and 3,388,997,632 (m = 3, 6, 13, 17).
   - A first version reported a total ≠ x above 4.4·10¹². The cause was a 64-bit overflow in `pe*p ≤ v`, fixed to `pe ≤ v/p`. All values quoted here come from the fixed program, or from below 4.4·10¹² where the total check passed.
   - Bisection gave the sign changes: m = 3 between 5.59375·10¹¹ and 5.6015625·10¹¹; m = 6 between 1.546875·10¹² and 1.5625·10¹².
5. **Independent verification of the smallest m = 3 counterexample.**
   - `scan_m3.c` walked every integer x from 1 to 5.62·10¹¹ with its own segmented sieve, sharing no code with `sublinear_count.c`. It found E(x) = 3N₃(x) − x > 0 for every x from 62 up to the chunk starting at 559,633,399,809, which re-checks Sun's and Mossinghoff–Trudgian's range independently. The minimum over 62 ≤ x ≤ 559,633,399,808 is E = 1, at x = 62.
   - The two programs agree exactly wherever both were run: E(500,002,979,840) = 50,078,719, E(559,633,399,808) = 1,813 and E(562,000,000,000) = −2,083,621.
   - `first_failure_m3.c` starts from E(559,633,399,808) = 1,813 and walks the flagged chunk using plain trial division. The first x with E(x) ≤ 0 is 559,634,345,838. `sublinear_count.c` confirms E = +1, 0, −1 at x − 1, x, x + 1, and sympy's factorisations confirm the two boundary steps: 559,634,345,838 = 2·3⁴·839·4117441 has Ω = 7 and n − Ω ≡ 2 (mod 3), so it is not a hit.
   - So 559,634,345,838 is the smallest x ≥ 62 with N₃(x) ≤ x/3, and 559,634,345,839 is the smallest with N₃(x) < x/3.

Computation alone could not have found these at the conjectured scale: an exhaustive sieve to 5.6·10¹¹ needs about an hour on 16 cores, and nobody had a reason to look there. The analysis gave three things the search cannot: where to look, a proof that every modulus fails (including m = 4, whose first failure is predicted, roughly, near 10⁹²), and the answer to Sun's question about m = 19.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `brute_counts.c` | C (OpenMP) | Segmented sieve of Ω(n); for m = 3…20 prints D_m(x) and T₁(x) at every chunk boundary up to N. Raw definition, no lemmas. | `gcc -O3 -fopenmp -o brute_counts brute_counts.c -lm && ./brute_counts 10000000000 33554432 > out1e10.txt` | the D_m(10¹⁰) column above; 2.5 min on 16 threads |
| `sublinear_count.c` | C | Exact N_m(x) by the Lucy–Hedgehog / min_25 method on (Ω mod m, n mod m); prints the count, m·N_m(x) − x (negative means a counterexample), and a total that must equal x. | `gcc -O2 -o sublinear_count sublinear_count.c -lm && ./sublinear_count 600000000000 3` | m·N − x = −36,635,211 at 6·10¹¹ (m = 3); 17 s for m = 3 at 10¹², 43 s for m = 6 at 1.5625·10¹² |
| `scan_m3.c` | C (OpenMP) | Exhaustive check of every integer x ≤ N for m = 3; reports the running minimum of E(x) = 3N₃(x) − x for x ≥ 62 and the first chunk where E ≤ 0. Independent of `sublinear_count.c`. | `gcc -O3 -fopenmp -o scan_m3 scan_m3.c -lm && ./scan_m3 562000000000` | first failing chunk starts at 559,633,399,809 with E = 1,813 before it; 74 s per 10¹⁰ measured, so about 70 min for the full run (not timed directly) |
| `first_failure_m3.c` | C | Walks one interval [L, R] from a known E(L − 1), with Ω by trial division; prints the first x with E ≤ 0. | `gcc -O2 -o first_failure_m3 first_failure_m3.c -lm && ./first_failure_m3 559633399809 559637593808 1813` | first x with E ≤ 0: 559,634,345,838 (not timed) |
| `leading_term.py` | Python (mpmath) | Computes A_j from the product formula in Step 3 (Euler product over p < 2·10⁶). | `python leading_term.py` | the constants table above |
| `compare_theory.py` | Python | Ratio of exact T₁(x) to A₁ x (log x)^(w−1). | `python compare_theory.py out1e8.txt` | ratios → 1 (see step 3 above) |
| `extrapolate_phase.py` | Python (numpy) | Fits arg T₁(x) against log log x and predicts the next zero of Re T₁. | `python extrapolate_phase.py out1e10.txt` | m = 3: 10^11.7; m = 6: 10^12.2 |
| `wa_profile_prep.py`, `wa_limsup.py` | Python (numpy) | The dead end of step 2: the exact limsup s_a for Σ (−a)^Ω(n). | `python wa_profile_prep.py 2e7 && python wa_limsup.py` | s_a < 1 for all 21 tested a in [2, 2000] (not timed) |
| `scan_m3_output.txt` | text | Raw output of the `scan_m3.c` run to 5.62·10¹¹. | — | the FIRST_FAIL_CHUNK line quoted above |

The Python scripts need `numpy`, `mpmath` and `sympy`. The C programs need only a C compiler with OpenMP (tested with GCC on Windows).

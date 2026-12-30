# Disproof of Sun's Conjecture 1.3

The statement and definitions are in `CONJECTURE.md`. Short version: Sun claims that eight twisted sums S_d(x) = Σ_{n≤x} (−1)^(n−Ω(n))·(d/n) each keep a fixed sign after an explicit point. Here Ω(n) is the number of prime factors of n counted with multiplicity, and (d/n) is the Kronecker symbol. The claims are S_d(x) > 0 for d = 5, −3, −11 (from x = 11, 406759, 771862) and S_d(x) < 0 for d = −4, −7, −8 (from x = 1) and d = 24, 28 (from x = 90601, 629819).

## Result

**Five of the eight sign claims are false. The smallest counterexample to the hardest one is x = 9,849,494,810 = 2·5·59·16694059, where S₋₃(x) = 0 although Sun claims S₋₃(x) > 0 for all x ≥ 406759.**

| claim | smallest x where it fails | S_d there | first x with strict wrong sign | searched |
|---|---|---|---|---|
| S₋₃(x) > 0 for x ≥ 406759 | **9,849,494,810** = 2·5·59·16694059 | 0 | 9,849,494,827 (S = −1) | all x ≤ 10¹² |
| S₋₁₁(x) > 0 for x ≥ 771862 | **3,349,673** (prime) | 0 | 3,349,773 (S = −1) | all x ≤ 10⁷ |
| S₂₄(x) < 0 for x ≥ 90601 | **8,797,853** (prime) | 0 | 8,797,855 (S = +1) | all x ≤ 10⁷ |
| S₂₈(x) < 0 for x ≥ 629819 | **3,120,515** = 5·571·1093 | 0 | 3,120,521 (S = +1) | all x ≤ 10⁷ |
| S₋₈(x) < 0 for x ≥ 1 (as printed) | **3** | 0 | 21 (S = +1) | all x ≤ 10⁷ |

Each of these is the **smallest** counterexample to its claim. Every x from the claim's threshold up to the listed value was checked exhaustively by a sieve walk. The values at x − 1 and x were recomputed by a second program that shares no code with the walk and uses a different algorithm (sublinear counting).

The d = −3 sum does not just touch zero. S₋₃(x) ≤ 0 on a whole stretch after 9,849,494,810: the minimum is S₋₃(9,853,753,144) = −1299. The stretch ends, and S₋₃ is positive again by x = 10¹⁰ (S₋₃(10¹⁰) = 8075).

The claim for d = −8 is almost certainly a misprint for d = 8, since S₋₈ fails at x = 3. Under the intended reading (S₈ < 0), the claim survives, like the claims for d = −4, −7 and 5: the exhaustive walk to 10¹² finds no failure for any of the four, and the end values S_d(10¹²) = −1,173,688 (d = −4), −2,421,731 (−7), −921,196 (8) and +1,572,624 (5) were confirmed by sublinear counting. Their closest approaches to zero, as S_d/√x at chunk ends, are −0.090 (d = −4, x ≈ 9.52·10⁸), −1.145 (−7, x ≈ 1.40·10¹¹), −0.769 (8, x ≈ 7.76·10⁹) and +0.726 (5, x ≈ 1.66·10⁹). Over all x ≤ 10¹², S₋₄ never rises above −1, S₋₇ above −1, S₈ above −1, and S₅ never drops below +1 after x = 10. The drift analysis below indicates that these four also fail eventually, but no counterexample is known. They stay open.

## Proof (by hand)

**Step 1: set-up.**
- S_d is a step function: it is constant on each interval [n, n+1). So "S_d(x) > 0 for all real x ≥ t" is the same as "S_d(n) > 0 for every integer n ≥ t", and similarly for < 0. A counterexample is an integer x ≥ t with S_d(x) ≤ 0 (or ≥ 0 for the negative claims).
- The terms are f_d(n) = (−1)^(n−Ω(n))·(d/n) ∈ {−1, 0, 1}. For the eight d in the conjecture (all fundamental discriminants), (d/n) depends only on n mod |d|. It is +1, −1 or 0 according to the tables in `small_check.py`, which agree with sympy's `kronecker_symbol` for n < 5000.
- Example for d = −8 at x = 3: (−8/1) = 1, (−8/2) = 0, (−8/3) = (1/3) = 1 because −8 ≡ 1 (mod 3). Also Ω(1) = 0, Ω(2) = 1, Ω(3) = 1. So S₋₈(3) = (−1)¹·1 + (−1)¹·0 + (−1)²·1 = 0, which refutes the printed d = −8 claim by hand.

**Step 2: reduction to a finite computation.**
- For each remaining claim, it suffices to exhibit one integer x ≥ threshold with S_d(x) of the wrong sign or zero. Computing S_d(x) exactly is a finite computation: x terms, each from the factorisation of n.
- To certify that x is the *smallest* counterexample, S_d(n) must be computed for every n from the threshold up to x. That is up to 9.85·10⁹ values for d = −3, so this step needs a computer.

**Step 3: two independent exact computations.**
- *Sieve walk* (`scan_twisted.c`, `rescan_twisted.c`, `small_check.py`). A segmented sieve gives Ω(n) for every n, and the running sum is kept exactly in 64-bit integers. `scan_twisted.c` runs in parallel chunks of 2²² numbers and records each chunk's total, minimum and maximum. That is enough to find the first chunk in which the sign fails, since the minimum and maximum are attained. `rescan_twisted.c` then walks that chunk number by number. `small_check.py` is a separate implementation (numpy, smallest-prime-factor sieve, sympy Jacobi symbols) covering every x ≤ 10⁷.
- *Sublinear counting* (`sublinear_twisted.c`). Lemma: with M = lcm(2, |d|), the map n ↦ (Ω(n) mod M, n mod M) is completely multiplicative into a finite monoid, and f_d(n) is a function of it, since M is even and |d| divides M. So S_d(x) is a fixed linear combination of the counts of n ≤ x in each of the M² states. These counts are computed exactly by a Lucy–Hedgehog prime count per residue class and a min_25 recursion, in about x^(3/4) steps. Each run checks that the counts add up to x.
- The two methods share no code. One sieves every n. The other never looks at individual n above √x.

**Step 4: the counterexamples.**
- d = −3: the walk finds no x in [406759, 9,849,494,809] with S₋₃(x) ≤ 0. The sublinear method gives S₋₃(9,849,494,809) = 1 and S₋₃(9,849,494,810) = 0. The step at n = 9,849,494,810 = 2·5·59·16694059 is (−1)^(n−4)·(−3/n) = (+1)·(−1) = −1, since Ω(n) = 4, n is even, and n ≡ 2 (mod 3) (digit sum 56).
- d = −11: S₋₁₁(3,349,672) = 1 and S₋₁₁(3,349,673) = 0. The number 3,349,673 is prime and odd, so n − Ω(n) is even, and the step is (+1)·(−11/3349673) = −1, since 3349673 ≡ 8 (mod 11) and 8 is not a square mod 11.
- d = 24: S₂₄(8,797,852) = −1 and S₂₄(8,797,853) = 0. The number 8,797,853 is prime and odd, and the step is (+1)·(24/8797853) = +1. Here 8797853 ≡ 5 (mod 24), and (24/5) = (4/5)·(6/5) = 1·(1/5) = 1, because 6 ≡ 1 (mod 5).
- d = 28: S₂₈(3,120,514) = −1 and S₂₈(3,120,515) = 0. Here 3,120,515 = 5·571·1093, so Ω = 3 and n is odd. The step is (+1)·(28/3120515) = +1, with 3120515 ≡ 27 (mod 28), i.e. ≡ −1, and (28/−1) = +1 for a positive discriminant.
- In each case both methods give the same values at x − 1 and x, and the walk shows no earlier failure from the threshold on.

**Conclusion.** Each of the five listed claims has a counterexample, so Conjecture 1.3 is false. The d = −3, −11, 24 and 28 failures need the computer, and the d = −8 one is checked by hand above. ∎

(The thresholds are Sun's own last failures plus one. The walk confirms S₋₃(406758) = 0, S₋₁₁(771861) = 0, S₂₄(90600) = 0 and S₂₈(629818) = 0, with no failure after them until the values above. So Sun's search reproduces exactly. It simply stopped too early: about 3·10⁶ for d = −11 and d = 28, and below 10¹⁰ for d = −3.)

## What the argument also gives: why the sums drift and why they cross

**Lemma (Dirichlet series).** Let χ = (d/·). For Re s > 1,
Σ_n (−1)^(n−Ω(n)) χ(n) n^(−s) = −(1 + 2χ(2)·2^(−s)) · ζ(2s) · Π_{p | d}(1 − p^(−2s)) / L(s, χ).

**Proof.**
- Write n = 2^k·m with m odd. Then (−1)^n = −1 if k = 0 and +1 if k ≥ 1. Also λ and χ are completely multiplicative, where λ(n) = (−1)^Ω(n).
- So the series equals G(s)·(−1 + Σ_{k≥1} (−χ(2)2^(−s))^k) = G(s)·(−1 − 2χ(2)2^(−s)) / (1 + χ(2)2^(−s)), where G(s) = Σ_{m odd} λ(m)χ(m)m^(−s).
- Euler products give G(s) = (1 + χ(2)2^(−s)) · Π_p (1 + χ(p)p^(−s))^(−1) = (1 + χ(2)2^(−s)) · L(2s, χ²)/L(s, χ).
- Finally L(2s, χ²) = ζ(2s)·Π_{p|d}(1 − p^(−2s)), because χ² is the principal character mod |d|. ∎

**Consequences.**
- The pole of ζ(2s) at s = ½ gives a drift term B_d·√x, with B_d = −(1 + √2·χ(2))·Π_{p|d}(1 − 1/p) / L(½, χ).
- `bias_constants.py` evaluates these constants. All have Sun's sign, and they match the log-averaged S_d(x)/√x over 10⁶ ≤ x ≤ 10¹⁰:

| d | χ(2) | L(½, χ) | B_d (theory) | mean of S_d/√x (data) |
|---|---|---|---|---|
| −4 | 0 | 0.66769 | −0.749 | −0.733 |
| −7 | +1 | 1.14659 | −1.805 | −1.820 |
| −8 | 0 | 1.10042 | −0.454 | −0.437 |
| 8 | 0 | 0.37369 | −1.338 | −1.354 |
| 5 | −1 | 0.23175 | +1.430 | +1.408 |
| −3 | −1 | 0.48087 | +0.574 | +0.549 |
| −11 | −1 | 0.99158 | +0.380 | +0.319 |
| 24 | 0 | 0.70946 | −0.470 | −0.426 |
| 28 | 0 | 0.82236 | −0.521 | −0.482 |

- Around the drift, the zeros ρ = ½ + iγ of L(s, χ) contribute oscillating terms 2·Re(c_ρ·x^(iγ))·√x. Here c_ρ = −(1 + 2χ(2)2^(−ρ))·ζ(2ρ)·Π_{p|d}(1 − p^(−2ρ)) / (ρ·L′(ρ, χ)), assuming the generalized Riemann hypothesis (GRH) and simple zeros.
- This is the same mechanism as in Pólya's problem for Σλ(n). Assuming in addition that the γ are linearly independent over ℚ (the usual "LI" hypothesis), the normalised sum S_d(x)/√x − B_d takes arbitrarily large values of both signs, because Σ|c_ρ| diverges. So every one of Sun's eight claims is expected to fail eventually.
- When χ(2) = −1 (d = 5, −3, −11), the factor 1 + √2·χ(2) = 1 − √2 ≈ −0.414 shrinks the drift, while the factor |1 + 2χ(2)2^(−ρ)| = |1 − √2·2^(−iγ)| in the oscillating terms can be as large as 2.41. That is why d = −3 and d = −11 crossed early in spite of their positive drift.
- The heuristic part, failure for every d, depends on GRH and LI and is **not** proved here. The five refutations above do not depend on it.

**Where might the four survivors fail? (heuristic, not proved)**
- `zeros_and_prediction.py` computed every zero of L(s, (d/·)) with 0 < γ ≤ 400 for d = −4, −7, 8, 5 and −3. The counts were 289, 325, 333, 303 and 271, and each agrees with the main term of N(T) to within 0.4.
- `predict_crossings.py` evaluates the truncated sum P(u) = B_d + 2Σ(1 − γ/400)·Re(c_ρ·e^(iγu)) at u = log x, using Fejér weights.
- Checked against the exact values S_d(x)/√x at the 2385 chunk ends between 4.2·10⁶ and 10¹⁰, the model has correlation 0.989–0.995 and RMS error 0.027–0.036. For comparison, the data's own spread around B_d is 0.19–0.28.
- Model results for 10⁶ ≤ x ≤ 10³⁰ (raw output in `prediction_output.txt`):

| d | B_d | closest approach of P to 0 | at x ≈ | model crossing in [10⁶, 10³⁰]? | worst exact value of S/√x at a chunk end ≤ 10¹⁰ |
|---|---|---|---|---|---|
| −4 | −0.749 | −0.101 | 10^25.77 | no | −0.090 (x ≈ 9.52·10⁸; model −0.144 there) |
| −7 | −1.805 | −1.073 | 10^12.92 | no | −1.212 |
| 8 | −1.338 | −0.811 | 10^22.06 | no | −0.769 |
| 5 | +1.430 | +0.701 | 10^21.96 | no | +0.726 |
| −3 | +0.574 | −0.087 | 10^22.82 | yes, first at 10^12.37 | −0.0086 (x ≈ 9.85·10⁹; model +0.112 there) |

- The d = −3 row is a test of the model, since its true first crossing is known. The test shows the model's limit: at 9.85·10⁹ it gives +0.11, but the exact value is just below zero. The truncation at T = 400 smooths away narrow excursions of about 0.1 to 0.15, and the d = −4 data at 9.52·10⁸ shows the same size of miss (0.05). It also has a real predictive success. The model's first crossing for d = −3 lies above 10¹², near 10^12.37, where the exact walk never went. I evaluated S₋₃ exactly at the two predicted dips with `sublinear_twisted`: S₋₃(2,383,416,820,673) = −112,434 (S/√x = −0.073; model −0.025) and S₋₃(2,421,029,046,736) = −98,107 (S/√x = −0.063; model −0.034); raw output in `probe_d-3_output.txt`. So the zeros alone located a second, independent region where the d = −3 claim fails, far above the first.
- Conclusion. Even allowing for misses of that size, the claims for d = −7, 8 and 5 are very unlikely to fail below 10³⁰: the model stays 0.7–1.07 away from zero. For d = −4 the closest approach, 0.10 near 10^25.8, is within the model's error, so the model can neither predict nor rule out a failure there. Any failure for these four is expected only at x far beyond direct computation, apart from a single lucky evaluation of the sublinear count near 10^25.8, which is out of reach (sublinear_twisted takes about 4 minutes at 2·10¹²).

## How the solution was found

1. **Choosing the target.**
   - The earlier campaign in this project disproved Sun's Conjecture 1.2 from the same paper. I first looked for a fresh source:
     - Problem 18 of the *Comparative Prime Number Theory Problem List* (arXiv:2407.03530): the sign of Σ χ₋₄(P⁺(n)), where P⁺(n) is the largest prime factor of n. Rough analysis made it look robust: the sum is a broad smoothed average of π(t;4,1) − π(t;4,3), which is reliably negative for small t. I set it aside.
     - The conjecture in Tang Wuji's arXiv:2609.16716 on biases of squarefree numbers. Reading §4 showed that it only concerns the case lᵢ ≤ 2, where the leading exponents are real, so the bias really does stabilise. That was a dead end.
   - Mossinghoff–Trudgian (2021) §6 then pointed back to Sun's paper. They verified Conjecture 1.2 but left Conjecture 1.3 open, with no computation reported. It was attractive for three reasons:
     - the claims are fixed signs with explicit thresholds that looked like "last failure seen";
     - the search bound was unstated;
     - a Pólya-type √x drift suggested that zeros of L-functions could overcome it, especially when χ(2) = −1.
   - The paper (IJNT 2016, arXiv v13 of October 2016) is ten years old. A prior-work search on 25 December 2026 (Semantic Scholar citations, arXiv, web) found nothing on Conjecture 1.3.
2. **Computer experiments.**
   - `small_check.py` (all x ≤ 10⁷) reproduced every one of Sun's thresholds as "last failure + 1". It also showed at once that the d = −11, 24 and 28 claims fail just above 3·10⁶, and that d = −8 fails at x = 3.
   - The parallel walk `scan_twisted.c` to 10¹⁰ then found the d = −3 failure in the chunk starting at 9,848,225,793. `rescan_twisted.c` located it exactly.
   - A run to 10¹² for the four surviving claims: no failure for d = −4, −7, 8 or 5 for any x ≤ 10¹². The same run shows that the global minimum of S₋₃ over x ≤ 10¹² is the −1299 inside the first failing stretch, and that the d = −3 chunk-end values never go negative again below 10¹². The end values S_d(10¹²) were confirmed by `sublinear_twisted`.
3. **Reasoning in parallel.**
   - I asked what drives a sign: the Dirichlet series lemma above. It gives a √x drift with an exactly computable constant, plus oscillation from zeros of L(s, (d/·)).
   - The constants matched the data. They also explained which claims were fragile: d = −3 and −11, through the 1 − √2 factor, and the small drifts of d = 24 and 28.
   - The zeros model (`zeros_and_prediction.py`) and `predict_crossings.py` were used to predict where the four survivors might cross. For d = −7, 8 and 5 the model stays far from zero up to 10³⁰. For d = −4 its closest approach (0.10 near 10^25.8) is within its own error. So no target within computable range turned up.
4. **Independent verification.**
   - `sublinear_twisted.c` recomputes S_d at single points by a different algorithm. It matches the walk exactly at 10⁷ (all nine d), at 10¹⁰ (d = −4, −7, 8, 5, −3), at 10¹² (d = −4, −7, 8, 5), and at the chunk start 9,848,225,792 (S₋₃ = 1696). It also matches at x − 1, x and x + 1 for every counterexample, and its counts always add up to x.
   - `small_check.py` uses sympy's Jacobi symbol rather than the C code's own Kronecker routine. The C tables agree with sympy's `kronecker_symbol` for n < 5000.
   - The boundary numbers were factored with sympy.

Brute force alone finds everything above: the counterexamples are within two minutes' computation. The reasoning added the explanation of why the thresholds were wrong, why d = −3 holds out for so long, and what to expect for the four remaining claims.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `small_check.py` | Python (numpy, sympy) | exact S_d(x) for every x ≤ N, all nine d; last failure below and first failure at or after each threshold | `python small_check.py 10000000` | reproduces Sun's thresholds; first failures 3,349,673 (d = −11), 8,797,853 (24), 3,120,515 (28), 3 (−8); 13.6 s |
| `scan_twisted.c` | C, OpenMP | parallel sieve walk over all x in [2²²+1, N]: exact S_d at chunk ends, global extremes, first failing chunk for each d | `gcc -O3 -march=native -fopenmp -o scan_twisted scan_twisted.c -lm` then `./scan_twisted N [chunks.txt]` | to 10¹⁰: d = −3 fails in chunk 9,848,225,793; 1 min 51 s on 16 threads. To 10¹²: no failure for d = −4, −7, 8, 5; 3 h 23 min wall clock on 16 threads (part of the run shared the CPU with the zero computation, so this is an upper bound) |
| `rescan_twisted.c` | C | sequential exact walk of one d over [L, R] from a known S_d(L − 1); first failure and first strict failure | `gcc -O2 -o rescan_twisted rescan_twisted.c -lm` then `./rescan_twisted L R d S_before sign` | d = −3: first failure 9,849,494,810, first strict failure 9,849,494,827 |
| `sublinear_twisted.c` | C | independent exact S_d(x) at one x, by counting the states (Ω mod M, n mod M) with Lucy–Hedgehog and min_25 | `gcc -O2 -o sublinear_twisted sublinear_twisted.c -lm` then `./sublinear_twisted X d` | matches the walk at every shared point; 1.1 s at x ≈ 9.85·10⁹, d = −3 |
| `bias_constants.py` | Python (mpmath, sympy) | L(½, χ), the drift B_d, and the log-average of S_d/√x from a chunk file | `python bias_constants.py chunks_1e10.txt` | table above |
| `zeros_and_prediction.py` | Python (mpmath, sympy) | zeros of L(s, (d/·)) up to height T (sign changes of the real Z-function, refined by findroot) and their coefficients c_ρ | `python zeros_and_prediction.py d 400 zeros/zeros_d<d>.json` | 289 / 325 / 333 / 303 / 271 zeros for d = −4 / −7 / 8 / 5 / −3, each matching N(T); log in `zeros/zeros_log.txt` |
| `predict_crossings.py` | Python (numpy, mpmath) | Fejér-smoothed explicit-formula model P(log x) of S_d/√x: validation against the chunk file, then the closest approach and first crossing (heuristic only) | `python predict_crossings.py zeros/zeros_d<d>.json chunks_1e10.txt 6 30` | correlation 0.989–0.995 with the data; table above; `prediction_output.txt` |
| `chunks_1e10.txt` | text | S_d(x) for all nine d at every chunk end 2²²·k ≤ 10¹⁰ (written by `scan_twisted`) | n/a | input to `bias_constants.py` and `predict_crossings.py` |
| `zeros/` | JSON | the computed zeros and c_ρ for d = −4, −7, 8, 5, −3 | n/a | input to `predict_crossings.py` |
| `scan_output_1e12.txt` | text | raw output of the 10¹² run | n/a | per-d summary: S_d(10¹²), global extremes with their positions, extreme S_d/√x at chunk ends, first failing chunk |

The Python scripts need numpy, sympy and mpmath. The C programs need only a C compiler; `scan_twisted.c` uses OpenMP.

# Partial resolution of Comparative Prime Number Theory Problem 22 (Shanks' bias for λ(n)χ(n))

The statement and definitions are in `CONJECTURE.md`. Short version: for a quadratic character χ let A_χ(x) = Σ_{n≤x} λ(n)χ(n), with λ the Liouville function. Problem 22 asks, assuming GRH and LI, for the logarithmic density δ(χ) of {x : A_χ(x) > 0} when χ = χ₋₄, and suggests that χ₋₃ is even more biased.

## Result

**Theorem (conditional framework, standard).** Assume GRH and LI for L(s, χ), and that Σ_{0<γ≤T} 1/|L′(ρ, χ)|² ≪ T^θ for some θ < 3 − √3 (the hypothesis used by Humphries–Shekatkar–Wong, Thm 1.6, and Meng for the same kind of sum). Then A_χ(x)/√x has a limiting logarithmic distribution, namely the law of

  Y_χ = B_χ + Σ_{γ>0} 2|c_γ| cos θ_γ,  B_χ = Π_{p|q}(1 − 1/p)/L(½, χ),  c_γ = ζ(2ρ)Π_{p|q}(1 − p^(−2ρ))/(ρ L′(ρ, χ)),

with θ_γ independent and uniform, and δ(χ) = P(Y_χ > 0). (This is the Rubinstein–Sarnak / Humphries argument applied to the Dirichlet series L(2s, χ²)/L(s, χ) = ζ(2s)Π_{p|q}(1 − p^(−2s))/L(s, χ); its only pole on Re s = ½ besides the zeros of L(s, χ) is s = ½, which gives the drift B_χ.)

**Numerical evaluation (not rigorous).**

| χ | B_χ | zeros used | 1 − δ(χ) (tail model ×1) | range for tail model ×½ … ×2 | δ(χ) |
|---|---|---|---|---|---|
| χ₋₄ | 0.748849 | 1077 (γ ≤ 1200) | **4.72·10⁻⁵** | 4.56·10⁻⁵ … 5.04·10⁻⁵ | **0.999953** |
| χ₋₇ | 0.747561 | 325 (γ ≤ 400) | 8.8·10⁻³ | 8.5·10⁻³ … 9.7·10⁻³ | 0.991 |
| χ₋₃ | 1.386383 | 271 (γ ≤ 400) | ≈ 3·10⁻³⁸ | 6·10⁻⁴³ … 2·10⁻³² | 1 − 10^(−38±5) |
| χ₈ | 1.338001 | 333 (γ ≤ 400) | ≈ 5·10⁻³⁸ | 2·10⁻⁴⁰ … 2·10⁻³⁴ | 1 − 10^(−37±3) |
| χ₅ | 3.451982 | 303 (γ ≤ 400) | 0 in double precision (underflow) | — | 1 to all digits |

The χ₋₄ value is the one Problem 22 asks for: the integers with λ(n)χ₋₄(n) = +1 lead on all but about 4.7·10⁻⁵ of the logarithmic scale. The χ₋₃ value confirms the problem's guess that χ₋₃ is "particularly pronounced": its bias is so strong (B/σ ≈ 6 with σ² = Σ 2|c_γ|² ≈ 0.054) that the exceptional set has log density around 10⁻³⁸, and only its order of magnitude is determined. Among the characters tried, χ₋₇ is the least biased (δ ≈ 0.991).

**Still open:** rigorous error bounds. The quoted ranges show the sensitivity to the one modelling step (the contribution of zeros above the computed height is replaced by a Gaussian with a fitted variance); they are not proven error bars. For χ₋₃, χ₈, χ₅ the answer is extremely sensitive to that step, so only orders of magnitude are claimed.

## The computation

**Step 1: zeros and coefficients.** Zeros of L(s, χ) with 0 < γ ≤ 400 come from this project's earlier run (zhi-wei-sun-2/zeros, found as sign changes of Hardy's Z-function and checked against N(T)); `coeffs.py` refines each with mpmath `findroot` (all have Re ρ = ½ to working precision) and computes c_γ for A_χ. `zeros_range.py` extended χ₋₄ to γ ≤ 1200: it found 184, 194, 201, 209 zeros in (400, 600], (600, 800], (800, 1000], (1000, 1200], against 183.2, 194.1, 202.1 and about 209 from the main term of N(T).

**Step 2: the tail model.** With S(t) = Σ_{γ≤t}|c_γ|²γ², S(t)/t is nearly constant (χ₋₄: 0.0734, 0.0840, 0.0788, 0.0759, 0.0752 at t = 400, 600, 800, 1000, 1200), as Gonek–Hejhal heuristics predict. So Σ_{γ>T} 2|c_γ|² ≈ 2k/T with k the slope of S. A test of the model: from the zeros up to 400 it predicts Σ 2|c|² = 3.31·10⁻⁴ for γ > 400; the computed zeros in (400, 1200] contribute 3.06·10⁻⁴, and the model adds 1.10·10⁻⁴ beyond 1200. The resulting change in 1 − δ(χ₋₄) from T = 400 (4.47·10⁻⁵) to T = 1200 (4.72·10⁻⁵) is within the ×½…×2 bracket of either.

**Step 3: the probability, three ways.** For χ₋₄ with T = 1200 and the tail ×1:
- Gil-Pelaez inversion of Φ(t) = Π J0(2|c_γ|t)·exp(−V t²/2): 1 − δ = 4.7179·10⁻⁵;
- Lugannani–Rice saddle point on the cumulant function Σ log I0(2|c_γ|λ) + Vλ²/2: 4.7489·10⁻⁵;
- GPU Monte Carlo with 2.5·10⁸ samples of the random phases (`montecarlo_gpu.py`, seed 12345): 11712 hits, 4.685·10⁻⁵ ± 0.043·10⁻⁵.

The three agree to within 1%. For χ₋₃, χ₈, χ₅ the Gil-Pelaez integral only returns rounding noise (about 10⁻¹⁴), so the saddle-point values are used; they are orders of magnitude only.

**Step 4: consistency with the data.** `scan_shanks.c` gives A_χ₋₄(10⁸) = 6504 and A_χ₋₃(10⁸) = 11135, both ≥ 1 for every x ≤ 10⁸, with min A/√x beyond 10⁴ of 0.183 and 0.799. The project's earlier walk of Sun's S₋₄ = −A_χ₋₄ found A_χ₋₄(x) ≥ 1 for all x ≤ 10¹², and its explicit-formula model put the first possible failure near 10^25.8. A log density of 4.7·10⁻⁵ for negative values, spread over excursions lasting about 0.01 in log x, is consistent with seeing none below 10¹².

## How the solution was found

1. **Choosing the target.** After a partial result on Humphries–Shekatkar–Wong (humphries/), I went through the Comparative Prime Number Theory Problem List. Problem 8 turned out to be trivial as posed (see DEAD_ENDS.md). Problem 22 could reuse this project's zeros of L(s, χ₋₄) and L(s, χ₋₃), and a check of the citing papers (Semantic Scholar, arXiv, web, 26 December 2026) found only Lee's function-field analogue (arXiv:2509.16142), so the ℚ case was open.
2. **Computer experiments.** A first pass with 289 zeros gave 1 − δ(χ₋₄) ≈ 4.5·10⁻⁵ by two methods. Because the tail model changed the answer by about 20%, I computed 788 more zeros (γ ≤ 1200) in four parallel processes, which narrowed the bracket to 4.56–5.04·10⁻⁵.
3. **Reasoning.** The drift B_χ = Π(1 − 1/p)/L(½, χ) explains the sizes: L(½, χ₋₃) = 0.481 and L(½, χ₅) = 0.232 are small, so B is large and the bias overwhelming, while χ₋₇ has B ≈ 0.75 but larger coefficients (σ² = 0.145), hence δ ≈ 0.991.
4. **Independent checks.** The Monte Carlo shares only the coefficient file with the inversion codes; Gil-Pelaez and the saddle point are different numerical methods. The zero counts match N(T).

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `coeffs.py` | Python (mpmath, sympy) | refines zeros γ ≤ 400 (from `../zhi-wei-sun-2/zeros/zeros_d<d>.json`, copy them here first) and computes B_χ and c_γ | `python coeffs.py -4` | `coef_d-4.json` etc. |
| `zeros_range.py` | Python (mpmath) | zeros of L(s, χ_d) in (t0, t1] and their c_γ | `python zeros_range.py -4 400 600 0.04 z.json` | 184/194/201/209 zeros in the four ranges; run in parallel, not timed |
| `density_table.py` | Python (scipy) | the table above: Gil-Pelaez and Lugannani–Rice for each χ and tail factor | `python density_table.py` | `density_table_output.txt` |
| `saddle.py` | Python (scipy) | Lugannani–Rice tail formula (imported by `density_table.py`) | `python saddle.py -4 coef_d-4_T1200.json 0.0001104` | 4.75·10⁻⁵ |
| `montecarlo_gpu.py` | Python (PyTorch, CUDA) | independent Monte Carlo of P(Y ≤ 0) | `python montecarlo_gpu.py coef_d-4_T1200.json 0.0001104 1250 200000` | 4.685·10⁻⁵ ± 0.043·10⁻⁵; 34 s (`montecarlo_output.txt`) |
| `scan_shanks.c` | C, OpenMP | exact walk of A_χ₋₄ and A_χ₋₃ | `gcc -O3 -fopenmp -o scan_shanks scan_shanks.c -lm` then `./scan_shanks 100000000` | `scan_shanks_output.txt` |
| `coef_d*.json` | JSON | γ and |c_γ| (with B) for d = −4 (γ ≤ 400 and γ ≤ 1200), −3, −7, 8, 5 | n/a | inputs to the density codes |

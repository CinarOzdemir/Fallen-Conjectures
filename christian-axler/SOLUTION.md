# Proof of Axler's Conjecture 3.4

The statement and definitions are in `CONJECTURE.md`. Short version: for every n ≥ 264, the conjecture claims D(n) > 1 + 1/log p_n + 3/log² p_n, where p_n is the nth prime, θ(x) = Σ_{p≤x} log p, and D(n) = log p_n − θ(p_n)/n = log(p_n/G_n) with G_n the geometric mean of the first n primes.

## Result

**Theorem.** (a) For every real x ≥ 2·10¹⁰,
  π(x)·(log x − 1 − 1/log x − 3/log² x) > θ(x).
(b) Consequently D(n) > 1 + 1/log p_n + 3/log² p_n for every n ≥ 264, and n = 263 is the largest n for which it fails.

Putting x = p_n in (a) and using π(p_n) = n gives n(L − 1 − 1/L − 3/L²) > θ(p_n), which is exactly D(n) > 1 + 1/L + 3/L² (divide by n). So (a) gives the conjecture for all n with p_n ≥ 2·10¹⁰, and (b) adds the remaining n by computation. This is exactly the conjecture, plus the fact that its threshold 264 is sharp.

| part of the statement | how it is settled |
|---|---|
| n with p_n ≥ 2·10¹⁰ (n ≥ 882,206,717) | Theorem (a), by hand, from one published explicit bound (Broadbent et al. 2021, Corollary 11.1) |
| 264 ≤ n ≤ π(2·10¹⁰) = 882,206,716 | direct computation, `direct_check.c` (cross-checked by `verify_numpy.py` and `small_check.py`) |
| failure at n = 263 | direct computation in 60-digit arithmetic (`small_check.py`): margin −0.00163 |

## Proof (by hand)

Notation: L = log x, u = 1/L, Q(L) = L − 1 − 1/L − 3/L², and F(x) = π(x)Q(L) − θ(x). Fix X₁ = 2·10¹⁰ and L₁ = log X₁ = 23.71899811….

**Step 1: set-up and the one outside input.**
- Broadbent, Kadiri, Lumley, Ng and Wilk, *Sharper bounds for the Chebyshev function θ(x)*, Math. Comp. 90 (2021) 2281–2315, Corollary 11.1 (equations (3.37), (3.38)):
  θ(x) > x(1 − 0.15/L³) for every x ≥ 19,035,709,163, and θ(x) < x(1 + 0.024334/L³) for every x > 1.
  Both hypotheses hold here: every x and every t used below is ≥ X₁ > 19,035,709,163.
- Partial summation (Abel's identity; e.g. Apostol, *Introduction to Analytic Number Theory*, Theorem 4.3) gives, for x ≥ 2,
  π(x) = θ(x)/L + J(x), with J(x) = ∫₂^x θ(t)/(t log² t) dt.
- Then F(x) = θ(x)(Q(L)/L − 1) + Q(L)J(x) = −θ(x)(u + u² + 3u³) + Q(L)J(x). Note Q(L) > 0 and u + u² + 3u³ > 0, and Q(L) < L.
- π(X₁) = 882,206,716 (computed by `direct_check.c`, which reproduces the known values π(10^k), k ≤ 10).
- So F(x) is increasing in J and decreasing in θ(x): we need an upper bound for θ(x) and a lower bound for J(x).

**Step 2: reduction to an explicit function H(L).**
- Upper bound for θ(x): θ(x) < x(1 + 0.024334u³), so −θ(x)(u + u² + 3u³) > −x(u + u² + 3u³) − 0.024334·x·u⁴(1 + u + 3u²).
- Lower bound for J(x): J(x) = J(X₁) + ∫_{X₁}^x θ(t)/(t log² t) dt. First, θ(X₁) < X₁(1 + 0.024334/L₁³) gives J(X₁) = π(X₁) − θ(X₁)/L₁ > C₀ := π(X₁) − X₁(1 + 0.024334/L₁³)/L₁ = 38,999,242.46…. Second, θ(t) > t(1 − 0.15/log³ t) gives ∫_{X₁}^x θ(t)/(t log² t) dt > ∫_{X₁}^x dt/log² t − 0.15∫_{X₁}^x dt/log⁵ t.
- Identity 2 (checked with sympy in `proof_main_check.py`): d/dt[t/log²t + 2t/log³t + 6t/log⁴t + 24t/log⁵t] = 1/log² t − 120/log⁶ t. Hence ∫_{X₁}^x dt/log² t ≥ x(u² + 2u³ + 6u⁴ + 24u⁵) − B₁, with B₁ := X₁(1/L₁² + 2/L₁³ + 6/L₁⁴ + 24/L₁⁵) = 38,990,468.63…, because the dropped term 120∫dt/log⁶ t is positive.
- Identity 3: d/dt[t/log⁵ t] = (1 − 5/log t)/log⁵ t ≥ (1 − 5/L₁)/log⁵ t for t ≥ X₁, so ∫_{X₁}^x dt/log⁵ t ≤ x u⁵/(1 − 5/L₁).
- Identity 1 (sympy): Q(L)(u² + 2u³ + 6u⁴ + 24u⁵) − (u + u² + 3u³) = 13u⁴ − 36u⁵ − 42u⁶ − 72u⁷.
- Putting these together and multiplying by L⁴/x > 0: F(x)·L⁴/x > H(L), where
  H(L) = 13 − 36u − 42u² − 72u³ − 0.024334(1 + u + 3u²) − 0.15·(Q(L)/L)/(1 − 5/L₁) + Q(L)L⁴(C₀ − B₁)/x.
- So it is enough to show H(L) > 0 for every L ≥ L₁. This is only a sufficient condition.

**Step 3: monotonicity of each term of H.**
- 13 − 36u − 42u² − 72u³ increases with L (all coefficients of u are negative).
- −0.024334(1 + u + 3u²) increases with L.
- −0.15(Q(L)/L)/(1 − 5/L₁) ≥ −0.15/(1 − 5/L₁), a constant, because 0 < Q(L) < L.
- C₀ − B₁ = 8,773.83… > 0, so the last term is positive and can be dropped.
- That leaves H(L) > h₁ := [13 − 36u₁ − 42u₁² − 72u₁³] − 0.024334(1 + u₁ + 3u₁²) − 0.15/(1 − 5/L₁) for all L ≥ L₁, with u₁ = 1/L₁.

**Step 4: the numbers.**
- 13 − 36u₁ − 42u₁² − 72u₁³ = 11.40217906…, 0.024334(1 + u₁ + 3u₁²) = 0.02548969…, 0.15/(1 − 5/L₁) = 0.19006625… (`proof_main_check.py`, 50-digit arithmetic).
- So h₁ = 11.18662313… > 0, and therefore F(x) > 0 for every x ≥ 2·10¹⁰. This proves (a).
- Small n: `direct_check.c` evaluates D(n) − (1 + 1/L + 3/L²) for every prime p_n ≤ 2·10¹⁰ (long double, Kahan-summed θ; the rounding error is below 10⁻¹⁴ while the smallest margin for n ≥ 264 is 1.283·10⁻³, at n = 881,141,629). It finds no failure with n ≥ 264, and the largest failing n is 263. The 60-digit run of `small_check.py` confirms the failure at n = 263 (margin −0.00163057) and lists all 163 failures, all with n ≤ 263.

**Conclusion.** Step 4 gives F(p_n) > 0, that is D(n) > 1 + 1/L + 3/L², whenever p_n ≥ 2·10¹⁰, and the computation covers 264 ≤ n ≤ 882,206,716. So the inequality holds for every n ≥ 264 and fails at n = 263. ∎

(The proof leaves a lot of room: the lower bound for H is never below 11.18, against 13 for the main term alone. Axler's asymptotic expansion says the true difference D(n) − (1 + 1/L + 3/L²) is about 13/L³.)

## What the argument also gives

The same argument works for any seed X₁ and any explicit bounds θ(x) < x(1 + η(x)) and θ(t) > t(1 − λ(t)) on [X₁, ∞), provided all of these hold:

1. the function H(L) = 13 − 36u − 42u² − 72u³ − η(x)(L³ + L² + 3L) + Q(L)L⁴(C₀ − B₁)/x − Q(L)L⁴E(x)/x is positive for L ≥ log X₁, where E(x) is an upper bound for ∫_{X₁}^x λ(t)/log² t dt;
2. C₀ ≤ J(X₁) and B₁ is as above.

**Proof sketch.**
- Steps 1–2 go through unchanged with 0.024334u³ replaced by η and 0.15/log³ t by λ.
- As an independent check of the main proof I ran this with different inputs (`proof_alt_check.py`), seed X₁ = 10¹⁰ and π(10¹⁰) = 455,052,511:
  - θ(x) < x for x ≤ 10¹⁹ (Büthe, Math. Comp. 87 (2018), Theorem 2), |ψ(x) − x| ≤ 0.94√x for 100 ≤ x ≤ 10¹⁹ (Büthe, same paper), and 0 ≤ ψ(x) − θ(x) < 1.4262√x (Rosser–Schoenfeld 1962, Theorem 13), so λ(t) = 2.3662/√t below 10¹⁹;
  - |θ(x) − x| < 3.79·10⁻⁵x/log² x for x ≥ 10¹⁹ (Broadbent et al., Section 1.2) and < 3.0520x/log⁵ x for x ≥ e⁵⁰⁰⁰ (their Table 9), each with an extra 1.4262√x in case a table entry is for ψ.
  - Splitting at 10¹⁹ and e⁵⁰⁰⁰ and using monotonicity in each piece gives H > 10.65, 11.76 and 12.78 on the three ranges.
- `proof_alt_check.py` also validates the chain F(x) ≥ x·H(L)/L⁴ on real data: with seed 10⁶ it compares the bound with the true F(x) at x = 10⁷, 10⁸, 10⁹, 10¹⁰, and F ≥ G holds at all four (for example at 10¹⁰: F = 641,415.68, G = 374,133.77).

So the result does not depend on one particular table: two sets of explicit bounds prove (a), the first for x ≥ 2·10¹⁰ and the second for x ≥ 10¹⁰.

## How the solution was found

1. **Choosing the target.**
   - My area was explicit inequalities for primes. I screened more than a dozen candidates: Sondow–Nicholson–Noe's twin Ramanujan prime ratios (checked to 10⁷, no failure, not fragile), the Mitra–Paul–Sarkar conjecture (proved by Das–Paul), Marques–Trojovský's Bonse-type thresholds (resolved by the authors in arXiv:2511.13691), Alzer–Hassani's constant c ≈ 0.76257 (implied by their own Theorem 1.1), Kourbatov's gap conjectures (all "almost always"), Hassani's uncited quadratic-interval conjectures, and others. No good fragile disproof target turned up.
   - Axler's paper was posted in September 2016 and published in 2018. The conjecture was 8 years old when I started.
   - Conjecture 3.4 was attractive for these reasons:
     - the open range (10¹⁹ to e^89243) was a pure gap between computation and the explicit bounds of 2016;
     - Axler's own expansion shows the margin is 13/L³ in D(n), which only needs |θ(x) − x| ≲ x/L³ rather than x/L⁴. I first estimated it wrongly as x/L⁴; redoing it showed that θ(x) enters F(x) only with weight 1/L;
     - Broadbent et al. (2021) published exactly such a bound, with constant 0.024334, after the conjecture was stated.
2. **Computer experiments.**
   - I wrote `direct_check.c` and confirmed that it reproduces the paper: the last failure is n = 263. It also reproduces π(10^k) and θ(10^k) for k ≤ 10 (for example θ(10⁸) = 99,987,730.018, θ(10¹⁰) = 9,999,939,830.658).
   - Up to 2·10¹⁰ the margin times L³ stays above 17.09 once p_n ≥ 10⁶, consistent with the predicted limit 13 approached from above.
3. **Reasoning in parallel.**
   - The question was how much accuracy in θ is needed. Writing F(x) = −θ(x)(u + u² + 3u³) + Q(L)J(x) shows that an error δx in θ(x) costs only δx/L, and an error εt in θ(t) inside J costs about εx/L, against a main term 13x/L⁴.
   - So any bound |θ(x) − x| < c·x/L³ with c well below 13/2 suffices, uniformly for all large x. Broadbent et al.'s c = 0.024334 (upper) and 0.15 (lower, for x ≥ 1.9·10¹⁰) are far smaller.
   - Integrating by parts to the 24/L⁵ term makes the main term come out exactly as 13u⁴ − 36u⁵ − 42u⁶ − 72u⁷, and then every remaining term is monotone, so one evaluation at L₁ finishes the proof.
4. **Independent verification.**
   - `verify_numpy.py` recomputes the margins for all p_n ≤ 10⁹ with numpy, a different sieve and float64. It agrees exactly with `direct_check 1000000000`: minimum margin 1.991949·10⁻³ at n = 50,798,892, and minimum of margin·L³ (p_n ≥ 10⁶) 17.266530 at n = 92,607.
   - `small_check.py` recomputes n ≤ 10⁵ from sympy primes in 60-digit mpmath: the same 163 failures, the last at n = 263, and minimum of margin·L³ equal to 1.312830848 at n = 266, matching the C program's 1.312831.
   - The proof was also checked a second way with different explicit inputs (`proof_alt_check.py`, previous section), including a comparison of the bound with true values of F(x).

Computation alone can only cover a finite range (Axler reached 10¹⁹ with the help of a proven bound for π(x)), and his 2016 explicit bounds only took over at e^89243. The reasoning showed that the needed accuracy is x/L³, not x/L⁴, and then a single published bound closes the whole range in a few lines.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `direct_check.c` | C | every prime p_n ≤ N: margin D(n) − (1 + 1/L + 3/L²) in long double with Kahan-summed θ; lists failures, minima, π and θ at 10^k | `gcc -O3 -march=native -o direct_check direct_check.c -lm`, then `./direct_check 20000000000` | to 2·10¹⁰: π = 882,206,716, no failure with n ≥ 264, last failure n = 263, min margin 1.283057·10⁻³; 4 min 20 s, single thread |
| `direct_1e10_output.txt`, `direct_2e10_output.txt`, `direct_1e9_output.txt` | text | raw output of the runs to 10¹⁰, 2·10¹⁰, 10⁹ | | 10¹⁰ run: same conclusions, min margin 1.408889·10⁻³; 2 min 13 s |
| `verify_numpy.py` | Python | independent recheck of all p_n ≤ 10⁹ (numpy sieve, float64) | `python verify_numpy.py 1e9` | agrees exactly with `direct_check 1e9`; 11.9 s (`verify_numpy_output.txt`) |
| `small_check.py` | Python | raw-definition check, n ≤ 10⁵, sympy primes and 60-digit mpmath; examples of `CONJECTURE.md` | `python small_check.py 100000` | failures exactly n ∈ {1, …, 263} listed, the last at 263; 9.5 s (`small_check_output.txt`) |
| `proof_main_check.py` | Python | the numbers of Steps 2–4 (C₀, B₁, h₁), the three identities (sympy), a dense-grid check of H | `python proof_main_check.py 882206716` | h₁ = 11.18662313 > 0; under 10 s (`proof_main_check_output.txt`) |
| `proof_alt_check.py` | Python | second proof route with Büthe / Rosser–Schoenfeld / BKLNW-table inputs, seed 10¹⁰; validates the chain against true F(x) | `python proof_alt_check.py` | regional bounds 10.65, 11.76, 12.78; F ≥ G at 10⁷…10¹⁰; about 5 s (`proof_alt_check_output.txt`) |

The Python scripts need mpmath; `small_check.py` and `proof_main_check.py` also need sympy, and `verify_numpy.py` needs numpy. `proof_alt_check.py` reads `direct_1e10_output.txt` if present.

# Partial resolution of Humphries–Shekatkar–Wong's question on the mod 5 Liouville sums

The statement and definitions are in `CONJECTURE.md`. Short version: λ(n; 5, S) = (−1)^Ω(n;5,S), where Ω(n; 5, S) counts the prime factors of n (with multiplicity) lying in the residue classes S mod 5, and L(x; 5, S) = Σ_{n≤x} λ(n; 5, S). The authors saw L(x; 5, 1, 3), L(x; 5, 2, 4) and L(x; 5, 3, 4) stay positive up to about 10⁷ and asked whether they eventually change sign.

## Result

**L(x; 5, 1, 3) changes sign. Its first zero is at x = 147,775,662 = 2·3²·17·79·6113, and L(147,775,663; 5, 1, 3) = −1.**

| quantity | value |
|---|---|
| set of classes | S = {1, 3} (mod 5) |
| L(x; 5, 1, 3) for 1 ≤ x ≤ 147,775,661 | ≥ 1 everywhere (L(147,775,661) = 1) |
| first x with L(x) = 0 | **147,775,662** = 2·3²·17·79·6113 |
| first x with L(x) < 0 | **147,775,663** = 7·2161·9769, L = −1 |
| number of x ≤ 10¹⁰ with L(x) ≤ 0 | 685,841, all in [147,775,662, 349,038,962] |
| minimum over x ≤ 10¹⁰ | L(348,980,255) = −359 |
| L at 10⁸, 4·10⁸, 10¹⁰, 10¹¹, 10¹² | 5774, 6426, 22524, 122938, 292678 |

It is the **smallest** such x: the sieve walk computed L(x; 5, 1, 3) at every x ≤ 4·10⁸ (and chunk minima up to 10¹⁰), and the sublinear counter reproduced the values at x − 1, x and x + 1.

**Still open:** whether L(x; 5, 2, 4) or L(x; 5, 3, 4) ever changes sign again. Exhaustively, L(x; 5, 2, 4) ≥ 1 for 452 < x ≤ 10¹⁰ (its last value ≤ 0 is L(452) = 0, its minimum is −2 at x = 112) and L(x; 5, 3, 4) ≥ 1 for all 1 ≤ x ≤ 10¹⁰. The analysis below explains the difference: for {2,4} and {3,4} the zero-driven oscillation decays like 1/log x relative to the drift, so further sign changes are not expected; for {1,3} (and {1,2}) the oscillation has the same size as the drift, so sign changes recur. That analysis is heuristic, not a proof.

## Proof (by hand)

**Step 1: set-up.**
- L(x; 5, S) is an integer step function, constant on each [n, n+1). So a sign change at real x is the same as an integer n with L(n) ≤ 0 (or < 0).
- λ(n; 5, {1,3}) is completely multiplicative, with λ(p) = −1 if p ≡ 1 or 3 (mod 5) and +1 otherwise (including p = 5). So λ(n) is determined by the factorisation of n: for example 147775662 = 2·3²·17·79·6113 has the factors 3, 3, 6113 in the classes {1,3} (2 ≡ 2, 17 ≡ 2, 79 ≡ 4, 6113 ≡ 3), three in all, so λ = −1.

**Step 2: reduction to a finite computation.**
- To show that the sum changes sign it suffices to exhibit one x with L(x) ≤ 0 beyond the authors' range. Computing L(x) exactly is a finite computation, x terms each from a factorisation.
- To certify that 147,775,662 is the first zero, L(n) must be known for every n below it, so this step needs a computer.

**Step 3: two independent exact computations.**
- *Sieve walk* (`scan_mod5.c`, `rescan_mod5.c`). A segmented sieve gives, for each n, the parity of the number of its prime factors in each class mod 5; the cofactor above √N is one prime and its class is read off directly. `rescan_mod5.c` walks one set S number by number in exact 64-bit arithmetic. `scan_mod5.c` does eight sets in parallel chunks of 2²² numbers and records each chunk's total, minimum and maximum; minima and maxima are attained, so "no value ≤ 0 in this chunk" is an exact statement.
- *Sublinear counting* (`sublinear_mod5.c`). It never looks at individual n above √x. It computes π(v; 5, r) for all v = ⌊x/k⌋ by a Lucy–Hedgehog sieve per residue class, then sums the completely multiplicative f = λ(·; 5, S) by the min_25 recursion over smallest prime factors, in about x^(3/4) steps. As a check it prints π(x) (664579 at 10⁷, 5761455 at 10⁸, 455052511 at 10¹⁰, 37607912018 at 10¹², all correct).
- The two methods share no code and use different algorithms. They agree at every point both computed: x = 10⁷, 10⁸, 147,775,661–147,775,663, 348,980,255, 4·10⁸ for S = {1,3}, and x = 10¹⁰ for S = {1,3}, {2,4}, {3,4}, {1,2}, {1,4} (22524, 19164, 53592, 13360, 640184). `small_check.py` (sympy factorisations, no sieve) agrees with the walk for all x ≤ 10⁵.

**Step 4: the sign change.**
- The walk finds L(n; 5, 1, 3) ≥ 1 for 1 ≤ n ≤ 147,775,661. The sublinear method gives L(147,775,661) = 1, L(147,775,662) = 0, L(147,775,663) = −1. The steps are λ(147775662) = −1 (Step 1) and λ(147775663) = −1, since 147775663 = 7·2161·9769 with 7 ≡ 2, 2161 ≡ 1, 9769 ≡ 4 (mod 5): one factor in {1,3}.
- The negative stretch is long: L(348,980,255; 5, 1, 3) = −359 by both methods, and the walk counts 685,841 integers x ≤ 4·10⁸ with L(x) ≤ 0, the last at 349,038,962. The chunk scan finds no value ≤ 0 in (3.5·10⁸, 10¹⁰].

**Conclusion.** L(x; 5, 1, 3) is not eventually of one sign up to 10⁷ only by accident: it is ≤ 0 at x = 147,775,662 and negative on most of [1.48·10⁸, 3.49·10⁸], which answers the authors' question affirmatively for this function. ∎

## What the argument also gives: why {1,3} crosses and {2,4}, {3,4} probably never do

**Dirichlet series (exact identity, Re s > 1).** Let χ be the character mod 5 with χ(2) = i, χ₅ = χ² the Legendre symbol mod 5, and f = λ(·; 5, S) with S one of the four pairs. Write f(p) = cχ(p) + c̄χ̄(p) for p ≠ 5, where c = (1/4)Σ_a f(a)χ̄(a); the principal and quadratic components vanish for these four pairs. Comparing Euler factors gives

  F_S(s) = Σ f(n)n^(−s) = ζ(2s)^(1/2) · L(2s, χ₅)^(−Re c) · L(s, χ)^c · L(s, χ̄)^(c̄) · H_S(s),

with H_S an absolutely convergent Euler product for Re s > 1/3. The values are c = −(1+i)/2 for {1,3}, (1+i)/2 for {2,4}, (1−i)/2 for {3,4} and −(1−i)/2 for {1,2} (`drift.py` prints them).

**Consequences (Selberg–Delange heuristics on Re s = 1/2, assuming GRH for L(s, χ); not proved here).**
- At s = 1/2 the factor ζ(2s)^(1/2) gives a branch point ≈ (2(s − 1/2))^(−1/2) and hence a drift D_S·√x/√(log x) with D_S = 2K_S/√π, K_S = 2^(−1/2) L(1, χ₅)^(−Re c) L(½, χ)^c L(½, χ̄)^(c̄) H_S(½) > 0.
- A zero ρ = ½ + iγ of L(s, χ) gives a branch point (s − ρ)^c, hence a term of size √x·(log x)^(−Re c − 1). For Re c = −1/2 ({1,3}, {1,2}) that is √x/√(log x), the same order as the drift: the normalised sum L·√(log x)/√x behaves like D_S plus an oscillation that does not decay, exactly the Pólya situation, so sign changes should recur. For Re c = +1/2 ({2,4}, {3,4}) it is √x/(log x)^(3/2), smaller than the drift by a factor 1/log x, so the normalised sum should settle at D_S > 0 and sign changes should stop.
- `drift.py` gives D = 1.647 ({1,3}), 1.012 ({2,4}), 2.412 ({3,4}), 0.691 ({1,2}). The observed averages of L·√(log x)/√x at chunk ends over [10⁹, 10¹⁰] are 1.755, 1.055, 2.646, 0.990, and at x = 10¹² the normalised values are 1.54 ({1,3}), 1.14 ({2,4}), 2.53 ({3,4}). The minima of the normalised chunk minima over the decades [10⁷, 10⁸), [10⁸, 10⁹), [10⁹, 10¹⁰] are 0.156, −0.118 (the crossing), 0.089 for {1,3}, but rise steadily for {2,4} (0.421, 0.521, 0.604) and stay near 2 for {3,4} (1.897, 2.178, 2.161), as the analysis predicts.
- The same analysis explains the factor between {1,3} and {1,2}, which have conjugate exponents: the Euler factor at p = 2 is (1 − f(2)/√2)^(−1) at s = ½, which is 3.41 when f(2) = +1 ({1,3}, {3,4}) and 0.59 when f(2) = −1 ({1,2}, {2,4}). The weak drift of {1,2} is why it crosses zero already at x = 11.

So the honest status of the other two functions is: no sign change for 452 < x ≤ 10¹⁰ ({2,4}) and 1 ≤ x ≤ 10¹⁰ ({3,4}), positive values at 10¹¹ and 10¹², and a heuristic that predicts no further sign change. Turning that heuristic into a theorem would need control of the sum over all zeros of L(s, χ) pointwise in x, which I did not attempt.

## How the solution was found

1. **Choosing the target.**
   - My area was comparative prime number theory. Sun's conjectures from arXiv:1204.6689 were already settled in this project, Mossinghoff–Trudgian's targets (arXiv:2007.14537) are resolved, and the Comparative Prime Number Theory Problem List (arXiv:2407.03530) mostly asks for proofs of explicit bounds. Searching the papers that cite these, I found the Humphries–Shekatkar–Wong question (JTNB 2019, cited by five later papers, none answering it).
   - It was attractive because it is a Pólya-type sign question with evidence only to 10⁷, the functions are completely multiplicative (so exact sublinear counting applies), and the authors themselves pointed out that a fourth, closely related sum crosses zero early.
   - The paper was posted in April 2017 and published in 2019; the question had stood for over seven years.
2. **Computer experiments.**
   - `scan_mod5.c` reproduced the paper's picture: up to 10⁸, L(x; 5, 1, 2) oscillates around zero, the character-like sum stays within ±12, the complement {1,4} grows like 6√x, and {1,3}, {2,4}, {3,4} are positive (apart from x ≤ 452 for {2,4}).
   - The run to 10¹⁰ (2 min 39 s, 4 threads) showed a chunk of {1,3} with minimum −359 near 3.49·10⁸; `rescan_mod5.c` then found the first zero at 147,775,662 in 9.2 s.
3. **Reasoning in parallel.**
   - Before the run I wrote the Dirichlet series as a product of complex powers of L(s, χ), to see which sums are of Pólya type. The sign of Re c separates the four sums into two pairs: {1,3}, {1,2} (oscillation comparable to the drift) and {2,4}, {3,4} (oscillation decaying relative to the drift). The computation confirmed the split.
   - The drift constants from `drift.py` match the data to within the expected 1/log x corrections.
4. **Independent verification.**
   - `sublinear_mod5.c` recomputes L(x) at single points by a different algorithm with no sieve over [1, x]; it agrees exactly at all twelve shared points and prints correct values of π(x).
   - `small_check.py` recomputes the sums from sympy factorisations for x ≤ 10⁵, and the factorisations of 147775662 and 147775663 and the signs of λ there.

Computation alone found the crossing in a few minutes; the analysis explains why only one of the three sums crosses and gives a reason to expect the other two never to.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `scan_mod5.c` | C, OpenMP | exhaustive walk of L(x; 5, S) for eight sets S, chunk totals/minima/maxima | `gcc -O3 -march=native -fopenmp -o scan_mod5 scan_mod5.c -lm` then `OMP_NUM_THREADS=4 ./scan_mod5 10000000000 chunks_1e10.txt` | `scan_output_1e10.txt`, `chunks_1e10.txt`; 2 min 39 s |
| `rescan_mod5.c` | C | sequential exact walk for one S: first x with L ≤ 0 and L < 0, count, minimum | `gcc -O3 -o rescan_mod5 rescan_mod5.c -lm` then `./rescan_mod5 10 400000000 2` | first zero 147,775,662, first negative 147,775,663; 9.2 s (`rescan_output.txt`) |
| `sublinear_mod5.c` | C | independent exact L(x; 5, S) at single x by Lucy–Hedgehog + min_25, x^(3/4) time | `gcc -O2 -o sublinear_mod5 sublinear_mod5.c -lm` then `./sublinear_mod5 10 147775662` | agrees at every shared point (`sublinear_output.txt`); under 1 s at 10¹⁰ |
| `small_check.py` | Python, sympy | raw-definition check for x ≤ 10⁵ and the boundary factorisations | `python small_check.py` | agrees with the walk |
| `drift.py` | Python, mpmath | exponents c and drift constants D_S of the heuristic main term | `python drift.py` | `drift_output.txt` |

`small_check.py` needs sympy; `drift.py` needs mpmath and sympy. The C programs need only a C compiler (OpenMP for `scan_mod5.c`).

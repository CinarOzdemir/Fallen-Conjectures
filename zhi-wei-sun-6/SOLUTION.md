# Disproof of Sun's Conjecture 4.8(ii)

The statement and definitions are in `CONJECTURE.md`. Short version: for every m > 2, the conjecture claims that some n < 2m has m + n dividing φ(m)·σ(n), where φ is Euler's totient and σ(n) is the sum of the divisors of n.

## Result

**m = 488603 = 699² + 2 (a prime) is a counterexample: no n < 2m = 977206 works; the least n that works is 1439845 = 5·11·47·557.**

| quantity | value |
|---|---|
| m | 488603 (prime) |
| φ(m) = m − 1 | 488602 = 2·244301 (244301 prime) |
| candidates checked | every n = 1, …, 977205 |
| good n below 2m | none |
| least good n | 1439845, with σ(1439845) = 1928448 = 2⁸·3⁵·31 = m + n |
| bound claimed | n < 2m = 977206 |
| least good n / m | **2.9469** |

It is also the **smallest** one: an exhaustive search over all m with 3 ≤ m ≤ 10⁷ found exactly one m whose least good n is ≥ 2m, namely 488603.

## Proof (by hand, with one computer-checked step)

**Step 1: set-up.**
- 488603 is prime and 488602 = 2·244301 with 244301 prime (`verify_sympy.py` prints both factorisations; each can be checked by trial division up to √488603 < 700).
- So φ(m) = 2q with q = 244301, and the only divisors of φ(m) are 1, 2, q, 2q.

**Step 2: the reduction.**
- Let 1 ≤ n < 2m and d = m + n, so m < d < 3m. Since m ≡ 1 (mod 2q), gcd(d, 2q) = gcd(n + 1, 2q) =: g ∈ {1, 2, q, 2q}.
- d | 2q·σ(n) holds if and only if (d/g) | σ(n), because gcd(d/g, 2q/g) = 1. This is an equivalence.
- So n is good exactly when (d/g) | σ(n).

**Step 3: the four n where g ≥ q.**
- g = 2q means 2q | n + 1, so n = 2q·t − 1 with n < 2m = 4q + 2, i.e. t ∈ {1, 2}; then d/g = t + 1.
- g = q means q | n + 1 with n + 1 odd, so n = q·t − 1 with t odd and t ≤ 4, i.e. t ∈ {1, 3}; then d/g = (2q + 1 + qt − 1)/q = t + 2.
- That leaves four cases: n = 488601 (need 2 | σ(n)), n = 977203 (need 3 | σ(n)), n = 244300 (need 3 | σ(n)), n = 732902 (need 5 | σ(n)).

**Step 4: every remaining case.**
- n = 488601 = 3²·233²: σ(n) = 13·54523 = 708799, odd. Not good.
- n = 977203 (prime): σ(n) = 977204 ≡ 2 (mod 3). Not good.
- n = 244300 = 2²·5²·7·349: σ(n) = 7·31·8·350 = 607600 = 2⁴·5²·7²·31, ≡ 1 (mod 3). Not good.
- n = 732902 = 2·31·11821: σ(n) = 3·32·11822 = 1134912 ≡ 2 (mod 5). Not good.
- g ∈ {1, 2} (all other n < 2m): good would need σ(n) to be a multiple of d/g ≥ (m + 1)/2. This is the computer-checked step: `scan_conj48ii.c` (sieve for σ) and `verify_sympy.py` (sympy factorisation for σ) each test every n < 2m directly and find no good n. (The σ values listed above were also printed by sympy.)

**Conclusion.** No n with 1 ≤ n < 977206 is good for m = 488603, so the bound "n < 2m" of Conjecture 4.8(ii) fails at m = 488603 > 2. ∎

(The computer check also gives the exact least good n, 1439845, for which σ(n) = m + n.)

## What the argument also gives

For any prime m > 3, n = m − 2 gives d = 2(m − 1), so it is good exactly when σ(m − 2) is even, i.e. unless m − 2 (odd) is a square. Hence every prime counterexample has the form m = x² + 2, and if also (m − 1)/2 is prime, Steps 1–3 apply verbatim with only four special n plus the g ∈ {1, 2} search. `family_x2plus2.c` computes the least good n for every prime m = x² + 2 ≤ 5·10⁷ (conclusive for m ≤ 3.3·10⁷, where its search window reaches 2m):

| x | m = x² + 2 | least good n | status |
|---|---|---|---|
| 15 | 227 | 451 = 2m − 3 | holds (barely) |
| 699 | 488603 | 1439845 | **counterexample** |
| 1635 | 2673227 | 5346451 = 2m − 3 | holds (barely) |
| 1935 | 3744227 | 3402781 | holds |

No other prime m = x² + 2 below 3.3·10⁷ has least good n above 0.9m. Composite m are not excluded by this argument, but the exhaustive scan found none up to 10⁷. Whether there are infinitely many counterexamples is open; heuristically each prime x² + 2 fails with small but non-negligible probability.

## How the solution was found

1. **Choosing the target.**
   - Earlier targets in this session (Sun's least-modulus conjectures in arXiv:1202.6589 and 1304.5988, primitive-root claims in arXiv:1405.0290, Conjecture 2.4(iii) and 2.17 of 1208.2683, Conjecture 1.4(i) of 1312.1166) all looked robust under quick scans and heuristics. The rule adopted: prefer explicit bounds supported only by data to 10⁴–10⁵ with a visibly heavy tail.
   - The paper was posted in 2013 (v9 in 2020); the companion bound in A248035 had just fallen (Dec 2026), which suggested Section 4 bounds were checked only to the OEIS b-file range.
   - Conjecture 4.8(ii) was attractive because the evidence stops at 10⁴ (b-file) and 10⁵ (Orr), and a(227) = 451 is within 3 of the bound 2m.
2. **Computer experiments.**
   - A first C program reproduced Orr's list of m with a(m) > m (1, 2, 3, 8, 11, 14, 48, 227, 908, 4478) and found no violation to 2·10⁵.
3. **Reasoning in parallel.**
   - Looking at why a(227) and a(11) are large: for prime m, n = m − 2 works unless m − 2 is a square, and 227 − 2 = 15², 11 − 2 = 3². So failures should sit on primes x² + 2, a sparse subsequence never examined beyond 10⁵.
   - Scanning only those primes found m = 488603 at once (about 18 s up to 5·10⁷).
4. **Independent verification.**
   - `verify_sympy.py` rechecks m = 488603 from scratch with sympy's factorisation-based σ and totient, testing every n up to the first good one: least good n = 1439845 ≥ 2m (134 s).
   - `scan_conj48ii.c` (σ sieve, all m) confirms it is the only counterexample for m ≤ 10⁷ and the smallest; `check_bfile_numpy.py` (numpy sieve) reproduces all 10000 values of Sun's b-file exactly, validating the definition used.

A plain exhaustive scan would have found the counterexample in about 72 s (m ≤ 10⁶); the reasoning told me where to look and explains why it occurs.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `scan_conj48ii.c` | C, OpenMP | for every 3 ≤ m ≤ M, least n ≤ 3m with (m+n) \| φ(m)σ(n); prints counterexamples and records | `gcc -O3 -march=native -fopenmp scan_conj48ii.c -o scan_conj48ii`; `OMP_NUM_THREADS=4 ./scan_conj48ii 10000000` | one counterexample, m = 488603 (n = 1439845); 100 min 8 s (`scan_M1e7_output.txt`); M = 10⁶ took 1 min 12 s |
| `check_bfile_numpy.py` | Python, numpy | recomputes a(m) for m ≤ 10000 and compares with Sun's b-file | `python check_bfile_numpy.py oeis_b248030.txt` | 0 mismatches; max a(m)/m = 1.986784 at m = 227 (`check_bfile_numpy_output.txt`) |
| `family_x2plus2.c` | C | least good n for primes m = x² + 2 ≤ P | `gcc -O2 family_x2plus2.c -o family_x2plus2`; `./family_x2plus2 50000000` | only 488603 exceeds 2m; 18.5 s (`family_x2plus2_P5e7_output.txt`) |
| `verify_sympy.py` | Python, sympy | independent check of m = 488603, all n up to the first good one | `python verify_sympy.py 488603` | least n = 1439845 ≥ 977206; 133.6 s (`verify_sympy_output.txt`) |

The C programs need gcc (OpenMP for the scanner). The Python scripts need sympy or numpy. `oeis_b248030.txt` is Sun's b-file downloaded from OEIS.

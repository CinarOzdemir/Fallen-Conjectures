# Disproof of Sun's Conjecture 2.4(ii) (primes with largest negative primitive root a)

The statement and definitions are in `CONJECTURE.md`. Short version: for a < 0 not a perfect power, let p₁(a) < p₂(a) < ⋯ be the primes whose largest negative primitive root is a, that is, a is a primitive root and a+1, …, −1 are not. Part (ii) claims pₙ₊₁(a) < pₙ(a)^(1+1/n) for all n ≥ 1 and all such a, except for a = −2, n = 13.

## Result

**a = −3, n = 754589 is a counterexample: p₇₅₄₅₉₀(−3) = 51,460,433 exceeds p₇₅₄₅₈₉(−3)^(1+1/754589) ≈ 51,460,413.905.**

| quantity | value |
|---|---|
| a | −3 (not a perfect power) |
| n | 754589 |
| pₙ(−3) | 51,459,203 = 2·25,729,601 + 1 |
| pₙ₊₁(−3) | 51,460,433 = 2⁴·3,216,277 + 1 |
| primes strictly between them | 43, none with largest negative primitive root −3 |
| what the conjecture says | pₙ₊₁ < pₙ^(1+1/n) ≈ 51,460,413.905 |
| actual pₙ₊₁ − pₙ^(1+1/n) | **+19.09** |
| gap / allowed gap, i.e. (pₙ₊₁ − pₙ)/(pₙ(pₙ^(1/n) − 1)) | 1230 / 1210.905 = **1.01577** |

Within the range searched it is the only new counterexample. `primroot_firoozbakht.c` computed the least positive and the largest negative primitive root of every prime 3 ≤ p ≤ 4,294,000,000. Over all sequences (every a, both signs) it found exactly two failures of the inequality: Sun's exception a = −2, n = 13, and a = −3, n = 754589. So this is the counterexample with the smallest pₙ₊₁. Part (i) (a > 0) has no failure in this range; the largest ratio is 0.9708 (a = 2, n = 2). Part (iii) was not tested.

## Proof (by hand, with one finite computation)

**Step 1: the two primes have largest negative primitive root −3.**
- 51,459,203 and 51,460,433 are prime (sympy `isprime`, deterministic in this range).
- For 51,459,203: p − 1 = 2·25,729,601 with 25,729,601 prime. Then (−1)^((p−1)/25729601) = (−1)² = 1, so −1 is not a primitive root. (−2)^((p−1)/2) ≡ 1, so −2 is not one either. (−3)^((p−1)/2) ≡ −1 and (−3)^2 ≡ 9 ≢ 1, so −3 is a primitive root. The orders are 2, 25,729,601 and p − 1.
- For 51,460,433: p − 1 = 2⁴·3,216,277 with 3,216,277 prime. (−1)^((p−1)/2) ≡ 1 and (−2)^((p−1)/2) ≡ 1, so neither is a primitive root. (−3)^((p−1)/2) ≡ −1 and (−3)^16 = 43,046,721 ≢ 1, so −3 is a primitive root. `certificate.py` prints all of these residues.

**Step 2: they are consecutive terms, with index 754589 (computer step).**
- The 43 primes strictly between them all have largest negative primitive root −2, −4, −5, −6, −7, −9, −10, −11, −22 or −29, never −3 (listed in `certificate_output.txt`).
- Exactly 754,588 primes below 51,459,203 have largest negative primitive root −3. Two programs with no shared code agree on this:
  - `primroot_firoozbakht.c`: segmented sieve factorisation of p − 1, 64-bit modular powers, every prime up to 4.294·10⁹;
  - `verify_numpy_sympy.py`: numpy smallest-prime-factor table, Python's built-in `pow`, every prime up to 5.15·10⁷.
- So pₙ(−3) = 51,459,203 and pₙ₊₁(−3) = 51,460,433 with n = 754589.

**Step 3: the inequality fails.**
- pₙ₊₁ < pₙ^(1+1/n) is equivalent to pₙ₊₁ⁿ < pₙⁿ⁺¹.
- `verify_numpy_sympy.py` and `certificate.py` evaluate both sides as exact Python integers and find 51,460,433^754589 ≥ 51,459,203^754590.
- With 50-digit logarithms, (n+1)·log pₙ − n·log pₙ₊₁ = −0.27999535527720313…, which is negative with a large margin, and pₙ^(1+1/n) = 51,460,413.905261609519…

**Conclusion.** For a = −3, which is not a perfect power, the inequality pₙ₊₁(a) < pₙ(a)^(1+1/n) fails at n = 754589. This is not the allowed exception (a = −2, n = 13), so Conjecture 2.4(ii) is false. ∎

## How the solution was found

1. **Choosing the target.**
   - An earlier agent disproved Conjecture 2.5(ii) of the same paper (Proth primes, `zhi-wei-sun-4/`). Its conjecture list contains several Firoozbakht-type claims for subsequences of the primes.
   - Conjecture 2.4 was attractive because:
     - it quantifies over infinitely many a with a single allowed exception, and no verification bound is stated;
     - the exception at a = −2 shows that such failures occur, and the rarer sequences start late and are irregular;
     - least primitive roots of all primes below 2³² can be computed in minutes.
2. **Computer experiments.**
   - First I tested Conjecture 2.3 (the same inequality for primes in progressions a mod q, with Sun's claim n₀ = 2 for all q ≤ 45) with `conj23_ap_firoozbakht.c`. It reproduces Sun's q = 46 exception (n = 4, 197 → 887), but for q ≤ 44 it found no failure below 10¹¹. The largest ratio was 0.959 (q = 32, a = 9, n = 48881), and no near miss appeared between 10¹⁰ and 10¹¹. Kourbatov's OEIS record-gap tables for eleven classes mod 4, 6, 8 and 10 (up to 2.9·10¹³) give ratios of at most 0.93, with the index n approximated by li(p)/φ(q). I set 2.3 aside.
   - `primroot_firoozbakht.c` reproduces Sun's exception a = −2, n = 13. `remark_check.py` reproduces both examples of Remark 2.4. A run to 10⁸ (11 s) already showed the failure at a = −3, n = 754589. The full run to 4.294·10⁹ (7 min 8 s, 4 threads) found nothing else.
3. **Reasoning.**
   - The allowed jump pₙ(pₙ^(1/n) − 1) is about log p average gaps, as for Firoozbakht's conjecture, so a failure is a single unusually long gap. Here the gap is 1230 against an average gap of pₙ/n ≈ 68.2, that is 18.0 average gaps against an allowed 17.76.
   - I expected the sparse sequences (large |a|) to fail first, but they did not: their largest ratios stay below 0.95. The failure came in a dense sequence (−3 is the largest negative primitive root of 24.5% of the primes below 5.1·10⁷).
4. **Independent verification.**
   - `verify_numpy_sympy.py` recomputes the largest negative primitive root of every prime up to 5.15·10⁷ with a different factorisation method and different modular arithmetic. It finds the same two failures for a = −2 and a = −3 with b ≤ 6, at the same indices, decided by exact integer powers.
   - `certificate.py` gives the order certificates, the 43 intermediate primes and the exact comparison.

Brute force alone found the counterexample within seconds of choosing the target. The analysis contributed the target choice and the check that the failure is a genuine gap, not a floating-point artefact.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `primroot_firoozbakht.c` | C, OpenMP | least positive and largest negative primitive root of every prime ≤ X < 2³², sequences for all a with \|a\| < 4096, tests every inequality of (i) and (ii) | `gcc -O3 -march=native -fopenmp primroot_firoozbakht.c -o primroot_firoozbakht -lm`; `OMP_NUM_THREADS=4 ./primroot_firoozbakht 4294000000 0.97` | 2 failures: (−2, 13), (−3, 754589); none for a > 0; 7 min 8 s (`primroot_scan_X4294000000_output.txt`) |
| `verify_numpy_sympy.py` | Python, numpy, sympy, mpmath | independent recomputation up to N for b ≤ 6, exact big-integer decision | `python verify_numpy_sympy.py 51500000 6` | same failures and indices; 3 min 6 s (`verify_numpy_sympy_output.txt`) |
| `certificate.py` | Python, sympy, mpmath | primitive-root certificates, primes in the gap, exact comparison, 50-digit values | `python certificate.py` | as in Proof; 15 s (`certificate_output.txt`) |
| `remark_check.py` | Python, sympy | reproduces Sun's Remark 2.4 examples from the raw definition | `python remark_check.py` | 533821, …, 1035301 and 7841, 16061 (`remark_check_output.txt`) |
| `conj23_ap_firoozbakht.c` | C, OpenMP | dead end: Conjecture 2.3 for all even q ≤ 46, every gap tested with exact index | `gcc -O3 -march=native -fopenmp conj23_ap_firoozbakht.c -o conj23 -lm`; `OMP_NUM_THREADS=4 ./conj23 100000000000 46 0.93` | only Sun's q = 46 exception below 10¹¹; 7 min 43 s (`conj23_ap_firoozbakht_X1e11_output.txt`) |

The Python scripts need numpy, sympy and mpmath. The C programs need gcc with OpenMP.

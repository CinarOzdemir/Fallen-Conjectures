# Disproof of Sun's Conjecture 1.1 in "On aⁿ + bn modulo m"

The statement and definitions are in `CONJECTURE.md`. Short version: for all integers a and m > 0, the conjecture claims that {aⁿ − n : 1 ≤ n ≤ 2pₘ − 3} contains every residue class modulo m, and likewise {aⁿ + n : 1 ≤ n ≤ 2pₘ − 3}, where pₘ is the m-th prime.

## Result

**m = 619, a = 184 is a counterexample to the aⁿ − n form, and m = 479, a = 47 is a counterexample to the aⁿ + n form.**

| quantity | aⁿ − n form | aⁿ + n form |
|---|---|---|
| modulus m | 619 (prime) | 479 (prime) |
| base a | 184 (a primitive root mod 619) | 47 (a primitive root mod 479) |
| pₘ | p₆₁₉ = 4567 | p₄₇₉ = 3407 |
| window end 2pₘ − 3 | 9131 | 6811 |
| classes hit in the window | 618 of 619 | 478 of 479 |
| missing class | 336 | 90 |
| first n hitting the missing class | 9141 | 6944 |

Both are the **smallest** counterexamples: an exhaustive search over every m ≤ 2000 and every base a mod m (all integers a reduce to these) found, for aⁿ − n, failures exactly at m = 619, 829, 1447, 1739, 1909 (7 pairs (m, a)), and for aⁿ + n, failures exactly at m = 479, 1447, 1739, 1909 (6 pairs). The full lists are in the two `search_*_output.txt` files. For aⁿ + n, m = 479 also fails with a = 265 (class 135 first appears at n = 6974).

## Proof (by hand, with one finite computation)

**Step 1: set-up.**
- 619 is prime and p₆₁₉ = 4567, so the window is n = 1, …, 9131.
- 184 is a primitive root mod 619: 618 = 2·3·103, and 184^309 ≡ 618, 184^206 ≡ 366, 184^6 ≡ 164 (mod 619), none of them 1. So ord₆₁₉(184) = 618.
- So the claim is that 184ⁿ − n ≡ 336 (mod 619) has no solution with 1 ≤ n ≤ 9131.

**Step 2: reduction by the Chinese remainder theorem.**
- 184ⁿ depends only on n mod 618. Write n ≡ t (mod 618) with 0 ≤ t < 618.
- Then 184ⁿ − n ≡ 336 (mod 619) is equivalent to the pair n ≡ t (mod 618) and n ≡ 184ᵗ − 336 (mod 619).
- Because gcd(618, 619) = 1, each t gives exactly one solution n_t in [1, 619·618], and every solution is congruent to one n_t modulo 619·618 = 382,542.
- So the first n with 184ⁿ − n ≡ 336 is min over t of n_t. This is an equivalence, not just a sufficient condition.

**Step 3: the 618 candidates (computer step, `crt_first_hit.py`).**
- Computing all 618 values n_t gives minimum n = 9141, attained at t = 489. The next ones are 9157 (t = 505), 9572, 9637 and 10900.
- Check by hand: 9141 = 14·618 + 489 and 9141 = 14·619 + 475, and 184^9141 ≡ 192 (mod 619), so 184^9141 − 9141 ≡ 192 − 475 ≡ 336 (mod 619).
- Since 9141 > 9131, the class 336 does not occur in the window.

**Step 4: the aⁿ + n form.**
- 479 is prime, p₄₇₉ = 3407, window n ≤ 6811. 478 = 2·239, and 47^239 ≡ 478, 47² ≡ 293 (mod 479), so 47 is a primitive root.
- The same reduction (n ≡ t mod 478, n ≡ 90 − 47ᵗ mod 479) gives first solution n = 6944 (t = 252). Check: 47^6944 ≡ 331 and 6944 ≡ 238 (mod 479), and 331 + 238 = 569 ≡ 90.
- 6944 > 6811, so the class 90 does not occur among 47ⁿ + n in the window.

**Conclusion.** For (m, a) = (619, 184) the set {aⁿ − n : n ≤ 2pₘ − 3} misses the class 336, and for (479, 47) the set {aⁿ + n : n ≤ 2pₘ − 3} misses the class 90. Both forms of Conjecture 1.1 are false. ∎

(The computer search below also shows these are the smallest m for each form, and that failures keep appearing up to m = 2000.)

## What the argument also gives

The reduction in Step 2 works for every prime m and every base a coprime to m: the first n with aⁿ ∓ n ≡ r is the minimum of ord_m(a) CRT solutions. For a primitive root a, each class occurs exactly m − 1 times in every block of m(m − 1) consecutive n, so the first-hit times behave like the minimum of m − 1 roughly uniform points in [1, m(m − 1)], with mean about m. The time until all m classes are hit then behaves like the maximum of m such minima, which is about m·ln m with an exponential tail. The window 2pₘ − 3 ≈ 2m·ln m is only about twice that, and there are about φ(m − 1) primitive roots to try for each prime m. So failures should keep occurring for infinitely many m. The search shows them at 5 moduli up to 2000 for aⁿ − n and at 4 for aⁿ + n. This is a heuristic explanation, not a proof that there are infinitely many failures.

## How the solution was found

1. **Choosing the target.**
   - I was looking through Zhi-Wei Sun's papers for explicit claims that a computer can test cheaply. Bounds like "n ≤ 2pₘ − 3" are good targets because they read like the largest value the author happened to see.
   - The paper was posted in December 2013 (v3 February 2014) and has stayed a preprint. It is cited only by Sun's own later papers, so it is a credible but lightly cited target.
   - Conjecture 1.1 was attractive for these reasons:
     - a single explicit window, testable for each m in about m²·ln m steps;
     - the only evidence given is one example (m = 29);
     - a coupon-collector estimate suggests the window leaves little margin for bases of large order.
2. **Brute-force search.**
   - I wrote `search_anmn.c`, which walks every pair (m, a) with a < m. It reproduces Sun's example: for m = 29, a = 2 all classes of 2ⁿ − n appear by n = 195 ≤ 215.
   - It found no failure up to m = 300, then failures at m = 619 (aⁿ − n) and m = 479 (aⁿ + n). The run to m = 2000 took 49 s and 48 s with 4 threads.
3. **Reasoning in parallel.**
   - The question was why a bound twice the coupon-collector time could fail. For prime m and a primitive root a, the CRT shows the sequence is exactly balanced over each period m(m − 1). It is still not faster than random at covering all classes, and with about φ(m − 1) bases per m, the unlucky tail is reached.
   - The CRT reduction also gives the exact first-hit time of the missing class, which turns "missing in the window" into the single number 9141 (or 6944) that can be compared with the bound.
4. **Independent verification.**
   - `verify_numpy.py` repeats the whole search for m ≤ 620 (aⁿ − n) and m ≤ 480 (aⁿ + n) with a vectorised numpy walk and with primes from sympy rather than the C sieve. It found exactly the same failing pairs (619, 184) and (479, 47), (479, 265), with the same missing classes, and nothing smaller.
   - `crt_first_hit.py` computes the first hit by the CRT, using sympy's `n_order` and `crt`, and checks it against a direct iteration. They agree (9141, 6944, 6974).
   - The hand checks in Steps 1, 3 and 4 use modular powers that anyone can recompute.

Computation alone found the counterexamples within a minute. The reasoning gave the CRT certificate (an exact first-hit time instead of "missing up to the bound") and an explanation of why the conjecture should fail infinitely often.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `search_anmn.c` | C, OpenMP (4 threads) | exhaustive walk over all m ≤ M and a < m, n ≤ 2pₘ − 3; prints every (m, a) that misses a class | `gcc -O3 -march=native -fopenmp search_anmn.c -o search_anmn` then `./search_anmn 2000 -1` and `./search_anmn 2000 1` | 7 failing pairs for aⁿ − n, 6 for aⁿ + n, smallest m = 619 and 479; 49 s and 48 s (`search_minus_M2000_output.txt`, `search_plus_M2000_output.txt`) |
| `verify_numpy.py` | Python, numpy, sympy | independent vectorised walk over all a at once, primes from sympy | `python verify_numpy.py 620 -1` and `python verify_numpy.py 480 1` | the same failures and nothing smaller; 27 s and 15 s (`verify_numpy_minus_output.txt`, `verify_numpy_plus_output.txt`) |
| `crt_first_hit.py` | Python, sympy | multiplicative order, exact first hit of a class via the CRT, cross-checked by direct iteration | `python crt_first_hit.py 619 184 -1 336` | first hits 9141 > 9131, 6944 > 6811, 6974 > 6811 (`crt_first_hit_output.txt`) |

The Python scripts need numpy and sympy. The C program needs only a C compiler with OpenMP.

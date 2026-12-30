# Disproof of Sun's Conjecture 2.5(ii) (Proth primes)

The statement and definitions are in `CONJECTURE.md`. Short version: with Pr(n) the n-th Proth prime (a prime k·2ᵐ + 1 with k odd, k < 2ᵐ) and PR(n) = Pr(1) + ⋯ + Pr(n), the conjecture claims (a) Pr(n+1) < Pr(n)^(1+1/n) for all n except 2, 4, 5; (b) PR(n) < n·Pr(n)/3 for all n > 50; (c) PR(n+1)^(1/(n+1))/PR(n)^(1/n) is strictly increasing for n ≥ 34.

## Result

**n = 9831 is a counterexample to claim (a), and n = 9716 is a counterexample to claim (b).**

| quantity | claim (a) | claim (b) |
|---|---|---|
| n | 9831 | 9716 |
| Pr(n) | 4,374,528,001 = 33375·2¹⁷ + 1 | 4,247,584,769 = 64813·2¹⁶ + 1 |
| other value | Pr(n+1) = 4,385,538,049 = 33459·2¹⁷ + 1 | PR(n) = 13,757,877,741,982 |
| conjecture says | Pr(n+1) < Pr(n)^(1+1/n) ≈ 4,384,417,142.8 | 3·PR(n) < n·Pr(n) |
| actual | Pr(n+1) exceeds it by about 1.12·10⁶ | 3·PR(n) = 41,273,633,225,946 > n·Pr(n) = 41,269,533,615,604 |

Both are the **smallest** counterexamples: all Proth primes below 2⁵⁴ were generated and tested in order. Below 2⁵⁴, claim (a) fails exactly at n = 2, 4, 5 (Sun's exceptions) and at n = 9831, 18298, 18727, 39078, 254387, 3296543, 6067977, 6205514; claim (b) fails at 2,156,748 values of n, the first being 9716. Claim (c) has no failure below 2⁵⁴ (11,378,400 Proth primes).

**Still open:** claim (c). It holds for all n with Pr(n+2) < 2⁵⁴. Since claims (a) and (b) are false, Conjecture 2.5(ii) as stated is false.

## Proof (by hand, with one finite computation)

**Step 1: set-up.**
- A Proth number is k·2ᵐ + 1 with k odd and 0 < k < 2ᵐ. Pr(n) is the n-th prime among them, in increasing order.
- The decisive Proth primes are 4,374,528,001 = 33375·2¹⁷ + 1 (33375 < 2¹⁷), 4,385,538,049 = 33459·2¹⁷ + 1 (33459 < 2¹⁷) and 4,247,584,769 = 64813·2¹⁶ + 1 (64813 < 2¹⁶).
- Each is proved prime by Proth's theorem: a Proth number N is prime if a^((N−1)/2) ≡ −1 (mod N) for some a. The witnesses are a = 11, 11 and 3 respectively (`verify_sympy.py` prints them).

**Step 2: reduction to exact integer inequalities.**
- Claim (a) at n says Pr(n+1) < Pr(n)^(1+1/n), which is equivalent to Pr(n+1)ⁿ < Pr(n)ⁿ⁺¹ (raise both sides to the power n).
- Claim (b) at n says 3·PR(n) < n·Pr(n).
- Both are integer comparisons, so they can be decided exactly once the list Pr(1), …, Pr(n+1) is known.

**Step 3: the list of Proth primes (computer step).**
- Pr(9831) and Pr(9832) are consecutive Proth primes with index 9831: the 83 Proth numbers strictly between them (from 4,374,659,073 to 4,385,406,977) are all composite, and exactly 9830 Proth primes lie below 4,374,528,001.
- This index comes from three independent sources that agree term by term: `proth_scan.c` (Miller–Rabin with the 12 prime bases up to 37, deterministic below 3.3·10²⁴), `verify_sympy.py` (a separate enumeration with sympy's `isprime`, deterministic below 2⁶⁴), and the OEIS b-file of A080076, which lists Pr(1), …, Pr(10000).

**Step 4: the two comparisons.**
- Claim (a), n = 9831: 9831·ln(4,385,538,049) = 218263.71486… and 9832·ln(4,374,528,001) = 218261.20182… (30-digit mpmath values). The first is larger, so Pr(9832)^9831 > Pr(9831)^9832. `verify_sympy.py` also checks this with exact big-integer powers. So Pr(9832) > Pr(9831)^(1+1/9831) ≈ 4,384,417,142.8.
- Claim (b), n = 9716: the sum of the first 9716 Proth primes is PR(9716) = 13,757,877,741,982. Then 3·PR(9716) = 41,273,633,225,946 > 9716·4,247,584,769 = 41,269,533,615,604.

**Conclusion.** Claim (a) fails at n = 9831 and claim (b) fails at n = 9716 > 50, so Conjecture 2.5(ii) is false. ∎

(The computer search also shows that both failures recur many times below 2⁵⁴, as listed in the Result.)

## Why the failures happen: the density of Proth numbers jumps at powers of 4

Proth numbers are not spread evenly. For x = 4ʲ·u with 1 ≤ u < 4:

1. **Counting.** The number of Proth numbers up to x is very close to P(x) = √x·(1 + u/2)/√u. A direct count matches this to within 0.002% at j = 16 and j = 20 for u = 1, 1.5, 2, 3, 3.99. The ratio P(x)/√x moves between √2 and 1.5 as u varies.
2. **Local density.** Near x the Proth numbers k·2ᵐ + 1 that exist are those with 2ᵐ > √x. The progressions with m ≥ j + 1 (spacing 2ᵐ⁺¹ each) give total local density about Σ_{m ≥ j+1} 2^(−m−1) = 1/2ʲ⁺¹ = √u/(2√x). Just above a power of 4 (u = 1) this is half its value just below (u → 4), because the progression with m = j, k < 2ʲ, ends at 4ʲ.
3. **Effect on claim (a).** Heuristically each Proth number is prime with probability about 2/log x. The inequality fails when the gap after Pr(n) exceeds x·log x/n, with n ≈ 2P(x)/log x. The expected number of Proth primes in such a gap is (x·log x/n)·(√u/(2√x))·(2/log x) = log x · u/(2 + u). Just above a power of 4 this is only (1/3)·log x. So the chance of a failing gap there is about x^(−1/3), while about √x/log x Proth primes lie in that stretch. Under this heuristic the expected number of failures grows without bound, like x^(1/6)/log x per power of 4.
4. **The data agree.** Every failure of claim (a) found lies just above a power of 4: Pr(n)/4ʲ = 1.0185 (n = 9831), 1.0015, 1.0833, 1.4449, 1.2995, 1.2176, 1.0777, 1.1517.
5. **Effect on claim (b).** Just below a power of 4 the Proth primes are densest, so Pr(n) grows slowest and is smallest compared with the average of the earlier ones. The first failure of (b), n = 9716, has Pr(n)/4¹⁵ = 3.9559, just below 4¹⁶. The same sawtooth also means that the count in Conjecture 2.5(i) times log x/√x should oscillate rather than converge. That part is an asymptotic statement and is not settled here.

This explanation is a heuristic. The disproof above does not depend on it.

## How the solution was found

1. **Choosing the target.**
   - I was scanning Zhi-Wei Sun's published conjecture lists for claims with explicit exception lists or thresholds that had been checked only to small bounds. Conjecture 2.5(ii) lists three exceptions and was checked only to n = 4000.
   - The paper appeared on arXiv in August 2012 and in a refereed proceedings volume in 2013. It has 49 citing works, including Kourbatov's papers on Sun's Firoozbakht-type conjectures, which treat Conjecture 2.3 but not 2.5.
   - Conjecture 2.5 was attractive for these reasons:
     - the bound n ≤ 4000 is small: Proth primes up to 2⁵⁴ can be listed in minutes, since there are only about 1.5·√x Proth numbers below x;
     - Firoozbakht-type claims for sparse sequences are fragile, because the allowed gap is only about (log x)/2 average gaps;
     - Sun's companion claim for primes x² + 1 already has a sporadic exception at n = 351.
2. **Computer experiments.**
   - First I checked the analogous claim for primes x² + 1 (Conjecture 2.6(i)) up to x = 10⁸. My program reproduced Sun's exceptions n = 1, 2, 4, 351 exactly and found no others (largest later ratio 0.924). An empirical tail count showed about one third of the exceedances a Poisson model predicts, so that claim looked unlikely to fall within reach. It is not part of this result.
   - For Proth primes I wrote `proth_scan.c`. It reproduces Sun's exceptions n = 2, 4, 5 for claim (a) and his verification ranges, and found the first new failure at n = 9831, then failures of claim (b) from n = 9716. The run up to 2⁵⁴ took 3 min 13 s.
3. **Reasoning in parallel.**
   - The density of Proth numbers is not smooth: the progression k·2ʲ + 1 with k < 2ʲ stops at 4ʲ, so the local density halves at each power of 4 while the index n keeps the memory of the denser past.
   - This predicts failures of (a) just above powers of 4 and failures of (b) just below them, in growing numbers. The positions found by the search match this prediction.
4. **Independent verification.**
   - `verify_sympy.py` enumerates the Proth numbers differently (a Python set over all pairs (k, m)), tests them with sympy, and decides (a) with exact big-integer powers and (b) with exact sums, up to 1.2·10¹¹. It found exactly the same failures: (a) at n = 9831, 18298, 18727, 39078 besides 2, 4, 5, and 1166 failures of (b) starting at 9716. The C scan's count of (b) failures below 2³⁷ ≈ 1.37·10¹¹ is also 1166.
   - Its list of Proth primes agrees term by term with the OEIS b-file of A080076 for all 10,000 terms there.
   - Proth's theorem certificates prove the primality of the Proth primes used in the counterexamples.

Computation alone found the counterexample in seconds once the target was chosen. The reasoning explained why it sits just above 4¹⁶, and why failures should keep recurring.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `proth_scan.c` | C, OpenMP (4 threads), quadmath | lists all Proth numbers below 2^B in order, tests primality (Miller–Rabin, bases 2..37), checks claims (a), (b) exactly as integers or in double precision, (c) in quad precision | `gcc -O3 -march=native -fopenmp proth_scan.c -o proth_scan -lm -lquadmath` then `./proth_scan 54 40` | (a) 11 failures including 2, 4, 5; (b) 2,156,748 failures; (c) none; 11,378,400 Proth primes; 3 min 13 s (`proth_scan_B54_output.txt`, `proth_scan_B54_progress.txt`) |
| `verify_sympy.py` | Python, sympy | independent enumeration and primality test, exact big-integer decision of (a) and (b), Proth certificates, comparison with OEIS A080076 | `python verify_sympy.py 120000000000 oeis_b080076.txt` | the same failures of (a) and (b) up to 1.2·10¹¹; agrees with all 10,000 OEIS terms; 6 s (`verify_sympy_output.txt`) |
| `oeis_b080076.txt` | data | OEIS b-file of A080076 (first 10,000 Proth primes), downloaded 26 December 2026 | (input to `verify_sympy.py`) | |

`verify_sympy.py` needs sympy. `proth_scan.c` needs gcc with OpenMP and libquadmath.

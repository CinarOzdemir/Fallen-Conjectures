# Sun's Conjecture 1.2: how often m divides n − Ω(n)

## Source

- **Author:** Zhi-Wei Sun (Department of Mathematics, Nanjing University, Nanjing, China)
- **Paper:** *On a pair of zeta functions*, Int. J. Number Theory 12 (2016), no. 8, 2323–2342
- **arXiv:** [1204.6689](https://arxiv.org/abs/1204.6689) [math.NT], version 13, submitted 20 October 2016 (first version April 2012)
- **Location in the paper:** Section 1 (Introduction), Conjecture 1.2, with Remark 1.7 (page 8 of v13)
- **Evidence given by the author:** "based on our computation"; the search bound is not stated.
- **Later evidence:** Mossinghoff and Trudgian, *Oscillations in weighted arithmetic sums*, Int. J. Number Theory 17 (2021), §6, checked all seventeen claims for x ≤ 10¹¹ ([arXiv:2007.14537](https://arxiv.org/abs/2007.14537)). On 12 December 2026, Remark 1.7's question about m = 19 was registered as an open problem on the Lean4Human proof-tracking site.

## Definitions

For integers m ≥ 3 and real x ≥ 1:

- **Ω(n)** is the number of prime factors of n counted with multiplicity, with Ω(1) = 0. For example, Ω(12) = Ω(2·2·3) = 3.
- The **hit set** for m is the set of positive integers n with m | n − Ω(n), that is, n ≡ Ω(n) (mod m).
- **N_m(x)** is the number of hits n ≤ x.
- **D_m(x) = N_m(x) − x/m** is the **bias**: how far the count is from the "fair share" x/m.

Sun's own Theorem 1.5 handles m = 2 only. It shows that the bias for m = 2 is o(x), so N_2(x) ~ x/2. No part of Conjecture 1.2 is proven in the paper.

## The conjecture

> **Conjecture 1.2.** We have
> |{n ≤ x : 4 | n − Ω(n)}| < x/4 for any x ≥ s(4),
> and for m = 3, 5, 6, …, 18, 20 we have
> |{n ≤ x : m | n − Ω(n)}| > x/m for all x ≥ s(m),
> where s(3) = 62, s(4) = 1793193, s(5) = 187, s(6) = 14, s(7) = 6044, s(8) = 73, s(9) = 65, s(10) = 61, s(11) = 4040389, s(12) = 14, s(13) = 6943303, s(14) = 4174, s(15) = 77, s(16) = 99, s(17) = 50147927, s(18) = 73, s(20) = 61.

In words: for each of these seventeen moduli, the bias D_m(x) keeps one fixed sign forever after an explicit point s(m). It is negative for m = 4 and positive for the other sixteen.

The modulus m = 19 is left out on purpose. Sun's Remark 1.7 says this case "seems much more sophisticated", and that perhaps the sign of D₁₉(x) "changes infinitely often". So the conjecture says that the sign changes for m = 19 but not for the other moduli.

## In simple terms

Take every whole number n from 1 up to x. Then:

1. **Count its prime factors.** Write n as a product of primes and count them with repeats: 12 = 2·2·3 has three.
2. **Compare with n.** Subtract that count from n, and keep n if the result is divisible by m.
3. **Count the survivors.** If the kept numbers were "random", about one in m of them would survive, so the count would be close to x/m.

The conjecture says the survivors are never a fair share. For m = 3 there are always strictly more than x/3 of them once x ≥ 62, forever. The same holds for the other listed m, except m = 4, where there are always fewer than x/4 once x ≥ 1,793,193.

### Example 1: m = 3, x = 20 (the conjecture's pattern already shows)

- Pairs (n, Ω(n)) for n = 1, …, 20: (1,0) (2,1) (3,1) (4,2) (5,1) (6,2) (7,1) (8,3) (9,2) (10,2) (11,1) (12,3) (13,1) (14,2) (15,2) (16,4) (17,1) (18,3) (19,1) (20,3).
- n − Ω(n) is divisible by 3 for n = 7 (7−1 = 6), 12 (12−3 = 9), 13 (12), 14 (12), 16 (12), 18 (15) and 19 (18).
- N₃(20) = 7 > 20/3 ≈ 6.67, so the bias is D₃(20) = 1/3. ✓ (x = 20 is below s(3) = 62, so the conjecture does not yet require this.)

### Example 2: m = 3, x = 62 (where the claim starts)

- The hits up to 62 are 7, 12, 13, 14, 16, 18, 19, 26, 27, 30, 31, 32, 35, 37, 38, 40, 42, 43, 45, 61, 62: 21 numbers. (Between 45 and 61 there are no hits, which is why the count dips below x/3 just before 62.)
- N₃(62) = 21 > 62/3 ≈ 20.67. ✓
- The claim is that from here on N₃(x) > x/3 for every x. Sun's and Mossinghoff–Trudgian's computations confirm this up to 10¹¹.

### Example 3: m = 3, x = 60 (just below the threshold)

- N₃(60) = 19 < 60/3 = 20, so the bias is −1.
- This is why the conjecture starts at s(3) = 62: x = 61 is the last integer at which N₃(x) ≤ x/3 (19 + 1 = 20 < 61/3 ≈ 20.33).
- The thresholds s(m) were read off from computations: each is the point after which no failure had been seen.

### Why one would believe it

The bias is a smooth quantity on average. For m = 3 it is +16,501,955⅔ at x = 10¹⁰ (0.5% of x/3) and about +5.8·10⁷ at x = 10¹¹, with no sign change for any x from 62 to 10¹¹. A similar bias is known for m = 2 in the opposite form (Sun's Hypothesis 1.1). The values s(m) were explicit, and the 2021 check to 10¹¹ found no exception for any of the seventeen moduli. The only modulus that misbehaved in that range was the excluded m = 19.

## Status

**False**, for all seventeen moduli. The bias is dominated by a term x·(log x)^(cos(2π/m) − 1)·cos(α_m − sin(2π/m)·log log x) whose phase never stops turning. So every D_m(x) changes sign infinitely often, and m = 19 is not special. Explicit counterexamples: the smallest failure for m = 3 is x = 559,634,345,838, where N₃(x) = x/3 exactly (and N₃ < x/3 from the next integer on). For m = 6, N₆(x) < x/6 at x = 1.5625·10¹² (bias −7,986,147.7). The proof and the programs are in `SOLUTION.md`.

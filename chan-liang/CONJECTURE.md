# Chung's Conjecture 5.2: the gcd of central binomial coefficients with coprime indices

## Source

- **Author:** Chan-Liang Chung (School of Mathematics and Statistics, Fuzhou University, Fuzhou, China)
- **Paper:** *On the greatest common divisor of central binomial coefficients with coprime lower and upper indices*
- **arXiv:** [2612.11603](https://arxiv.org/abs/2612.11603) [math.NT], version 1, submitted 7 December 2026
- **Location in the paper:** Section 5 (Concluding remarks), Conjecture 5.2
- **Evidence given by the author:** checked numerically for all odd n ≤ 20000

## Definitions

For an integer n ≥ 2:

- **p^e** is the largest prime power that is at most n. The prime p and the exponent e are determined by n.
- **b(n) = n − p^e** is the gap between n and that prime power. By a theorem of Granville, b(n) is the smallest b such that all C(n,k) with b < k < n − b share a common factor (Soulé's threshold).
- The **central band** is the range b(n) < k < n − b(n) = p^e.
- **B₁(n)** is the set of binomial coefficients C(n,k) with k in the central band and gcd(n, k) = 1.

The paper proves (Corollary 3.6) that n·p always divides gcd B₁(n) when n is not a prime power.

## The conjecture

> **Conjecture 5.2.** For every odd integer n > 2 that is not a prime power,
> gcd B₁(n) = n·p.

In words: the proven lower bound n·p is always the exact answer for odd n.

The word "odd" matters. For even n the equality is known to fail: the paper finds 43 even exceptions up to 20000, including the whole family n = 2^r + 2 (Theorem 4.5).

## In simple terms

Take row n of Pascal's triangle: C(n,0), C(n,1), …, C(n,n). Then:

1. **Cut off the edges.** Find the largest prime power p^e that is at most n. Keep only the positions k strictly between b = n − p^e and p^e. Because prime powers are dense, b is usually tiny, so this keeps almost the whole row.
2. **Keep only "coprime" positions.** Throw out every k that shares a factor with n.
3. **Find what they all have in common.** Compute the greatest common divisor of the entries that are left.

The paper shows the answer is always a multiple of n × p. The conjecture says that for odd n it is exactly n × p, with nothing extra.

### Example 1: n = 15 (the conjecture holds)

- The largest prime power ≤ 15 is 13, so p = 13 and b = 15 − 13 = 2. The band is 2 < k < 13.
- The k in the band that share no factor with 15 are 4, 7, 8 and 11.
- The entries:
  - C(15,4) = C(15,11) = 1365 = 3 · 5 · 7 · 13
  - C(15,7) = C(15,8) = 6435 = 3² · 5 · 11 · 13
- gcd = 3 · 5 · 13 = 195 = 15 × 13 = n × p. ✓

### Example 2: n = 21 (the conjecture holds)

- The largest prime power ≤ 21 is 19, so p = 19 and b = 2. The allowed k are 4, 5, 8, 10, 11, 13, 16 and 17.
- For example, C(21,4) = 5985 = 3² · 5 · 7 · 19 and C(21,10) = 352716 = 2² · 3 · 7 · 13 · 17 · 19.
- gcd = 3 · 7 · 19 = 399 = 21 × 19 = n × p. ✓

### Example 3: n = 34 (even, so outside the conjecture; it fails there)

- p^e = 32, so p = 2 and b = 2. The allowed k are the odd numbers from 3 to 31, except 17.
- gcd = 2³ · 17 = 136, which is 2 × (34 × 2). It has one more factor of 2 than n × p.
- This is why the author restricts the conjecture to odd n. For odd n, the powers of 2 are always allowed positions, which makes the problem better behaved.

### Why one would believe it

Each prime q that divides n gets "one extra" factor in the gcd only if every allowed position k is unlucky for q. In a long row there are usually millions of allowed k, and almost always some of them are lucky. Up to n = 20000, every odd n behaved, which is the evidence the paper gives.

## Status

**False.** The counterexample is n = 3¹⁴ + 6 = 4,782,975, where gcd B₁(n) = 3·n·p. The proof and the programs are in `SOLUTION.md`.

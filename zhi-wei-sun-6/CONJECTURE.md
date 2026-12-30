# Sun's Conjecture 4.8(ii): some n < 2m makes m + n divide φ(m)·σ(n)

## Source

- **Author:** Zhi-Wei Sun (Department of Mathematics, Nanjing University, Nanjing, China)
- **Paper:** *Some new problems in additive combinatorics*, Nanjing Univ. J. Math. Biquarterly 36 (2019), no. 2, 134–155
- **arXiv:** [1309.1679](https://arxiv.org/abs/1309.1679) [math.NT], version 9, submitted 2 March 2020 (first version 6 September 2013)
- **Location in the paper:** Section 4 (Conjectures involving Addition and Divisibility), Conjecture 4.8, part (ii), dated 2014-09-29
- **Evidence given by the author:** Remark 4.8 points to OEIS A248030, where Sun lists the least n for every m ≤ 10000. On the OEIS page D. Orr noted (29 Sep 2014) that the least n exceeds m only for m = 1, 2, 3, 8, 11, 14, 48, 227, 908, 4478, and for no other m up to 10⁵.
- **Later evidence:** Semantic Scholar lists 14 works citing the paper (checked 26 Dec 2026); none concerns Conjecture 4.8. A neighbouring claim from the same section, the bound in OEIS A248035 (Conjecture 4.9), was broken in December 2026 (Ashtekar–Kapre, Hexagon 2612.02248); that paper cites only A248035. arXiv searches, a web search and the OEIS entry (last edited Feb 2024) show no result on Conjecture 4.8.

## Definitions

For positive integers m and n:

- **σ(n)** is the sum of the positive divisors of n. Example: σ(12) = 1 + 2 + 3 + 4 + 6 + 12 = 28.
- **φ(m)** is Euler's totient: the number of k in 1, …, m with gcd(k, m) = 1. For a prime m, φ(m) = m − 1.
- A number n is **good for m** if m + n divides φ(m)·σ(n).
- **a(m)** is the least n that is good for m (OEIS A248030, where the roles of the letters are swapped).

No part of the statement is proven in the paper: neither the existence of a good n for every m nor the bound n < 2m.

## The conjecture

> **Conjecture 4.8.** Let m be a positive integer. … (ii) There is a positive integer n such that (m + n) | φ(m)σ(n). Moreover, we may require n < 2m if m > 2.

In words: for every m > 2, the least good n satisfies a(m) < 2m.

The hypothesis "m > 2" matters. For m = 2 the least good n is 12 ≥ 4, so the bound fails there.

## In simple terms

Take a whole number m bigger than 2. Then:

1. **Make a number from m.** Count the numbers up to m that share no factor with m; call it φ(m).
2. **Try candidates n = 1, 2, 3, ….** For each, add up all divisors of n and multiply by φ(m).
3. **Ask a divisibility question.** Does the product divide exactly by m + n?

The conjecture says that a "yes" always comes before n reaches 2m.

### Example 1: m = 3 (the conjecture holds)

- φ(3) = 2.
- n = 1: 4 ∤ 2·1. n = 2: 5 ∤ 2·3. n = 3: 6 ∤ 2·4 = 8.
- n = 4: σ(4) = 7, 2·7 = 14 = 2·7 and m + n = 7 divides it.
- a(3) = 4 < 6. ✓

### Example 2: m = 7 (the conjecture holds)

- φ(7) = 6.
- n = 1: 8 ∤ 6. n = 2: σ(2) = 3, 6·3 = 18 = 2·9 and m + n = 9 divides it.
- a(7) = 2 < 14 (Sun's own example n = 8 also works: σ(8) = 15, 6·15 = 90 = 6·15). ✓

### Example 3: m = 227 (closest case below 10⁴)

- 227 is prime, φ(227) = 226 = 2·113.
- No n ≤ 450 is good. n = 451 = 11·41: σ(451) = 12·42 = 504, 226·504 = 113904 = 678·168, and m + n = 678.
- a(227) = 451 = 2·227 − 3, just below the bound 454. It shows the bound is tight for primes m with m − 2 a square (here 225 = 15²).

### Why one would believe it

For most m the candidate n = m − 2 already works when m is prime (then m + n = 2(m − 1) and σ(m − 2) is usually even), and φ(m) has many divisors when m is composite, so there are many chances below 2m. The data to 10⁵ show only a handful of m with a(m) > m, the latest at m = 4478, which suggests the tail is thin.

## Status

**False.** For the prime m = 488603 = 699² + 2 no n < 2m = 977206 is good; the least good n is 1439845. The proof and the programs are in `SOLUTION.md`.

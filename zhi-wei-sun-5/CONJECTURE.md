# Sun's Conjecture 2.4: a Firoozbakht-type inequality for primes with a prescribed extreme primitive root

## Source

- **Author:** Zhi-Wei Sun (Department of Mathematics, Nanjing University, Nanjing, China)
- **Paper:** *Conjectures involving arithmetical sequences*, in: S. Kanemitsu, H. Li and J. Liu (eds.), *Number Theory: Arithmetic in Shangri-La*, Proc. 6th China–Japan Seminar (Shanghai, 2011), World Scientific, Singapore, 2013, pp. 244–258 ([DOI 10.1142/9789814452458_0014](https://doi.org/10.1142/9789814452458_0014))
- **arXiv:** [1208.2683](https://arxiv.org/abs/1208.2683) [math.CO, math.NT], version 9 (31 October 2013; first version August 2012)
- **Location in the paper:** Section 2.1, Conjecture 2.4 (dated 2012-08-17), with Remark 2.4
- **Evidence given by the author:** Remark 2.4 gives two examples (the first five primes with least positive primitive root 24, and the first two primes with largest negative primitive root −12). No verification bound is stated. The exception a = −2, n = 13 shows that Sun computed the sequences at least that far.
- **Later evidence:** the paper has 49 citing works on Semantic Scholar. A check on 26 December 2026 found no later work on Conjecture 2.4. It covered the Semantic Scholar citations (grep for primitive, Firoozbakht, counterexample, disprove), arXiv searches (`abs:"primitive root" AND abs:Firoozbakht`, Firoozbakht papers since 2024, Sun plus counterexample since 2025), a web search, and OEIS. OEIS has A061730 (primes with least primitive root 24) with no comment on this conjecture. It has no entry for the primes with largest negative primitive root −3: a search for 11, 17, 59, 83, 89 returned nothing.

## Definitions

- A **primitive root** modulo a prime p is an integer g whose powers run through every nonzero residue mod p. Equivalently, g^((p−1)/r) ≢ 1 (mod p) for every prime r dividing p − 1.
- The **least positive primitive root** of p is the smallest g ≥ 1 that is a primitive root mod p. The **largest negative primitive root** of p is −b, where b ≥ 1 is the smallest number for which −b is a primitive root mod p. For p > 3, −1 has order 2, so b ≥ 2.
- An integer a is a **perfect power** if a = xᵐ for some integers x and m > 1.
- For a fixed a, **p₁(a) < p₂(a) < ⋯** are the primes having a as least positive primitive root (if a > 0) or as largest negative primitive root (if a < 0), and **Pₙ(a)** = p₁(a) + ⋯ + pₙ(a).

No part of the statement is proven in the paper.

## The conjecture

> **Conjecture 2.4.** Let a ∈ ℤ be not a perfect power.
> (i) Assume that a > 0. Then there are infinitely many primes p having a as the smallest positive primitive root modulo p. Moreover, if p₁(a), …, pₙ(a) are the first n such primes, then the next such prime pₙ₊₁(a) is smaller than pₙ(a)^(1+1/n), i.e., pₙ(a)^(1/n) > pₙ₊₁(a)^(1/(n+1)).
> (ii) Suppose that a < 0. Then there are infinitely many primes p having a as the largest negative primitive root modulo p. Moreover, if p₁(a), …, pₙ(a) are the first n such primes, then the next such prime pₙ₊₁(a) is smaller than pₙ(a)^(1+1/n) (i.e., pₙ(a)^(1/n) > pₙ₊₁(a)^(1/(n+1))) with the only exception a = −2 and n = 13.
> (iii) The sequence (Pₙ₊₁(a)^(1/(n+1)) / Pₙ(a)^(1/n))_{n≥3} is strictly increasing with limit 1.

The infinitude claims are Artin-type existence statements. The testable parts are the inequalities in (i) and (ii), which are Firoozbakht's conjecture (pₙ^(1/n) decreasing for the ordinary primes) carried over to these subsequences, and the monotonicity in (iii).

## In simple terms

1. **Pick a prime p** and look at the numbers −1, −2, −3, … modulo p.
2. **Find the first one that generates everything:** its powers hit every nonzero remainder mod p. If that is −3, then p belongs to the list for a = −3.
3. **List those primes** in increasing order: 11, 17, 59, 83, 89, … for a = −3.
4. **Compare neighbours.** Sun claims that the (n+1)-th prime in each list is always smaller than the n-th one raised to the power 1 + 1/n. The only exception he allows is in the list for a = −2, at n = 13. For a > 0 the same is claimed with "least positive primitive root" and no exception at all.

### Example 1: a = −3, n = 1 and n = 2 (the conjecture holds)

- p₁(−3) = 11, p₂(−3) = 17, p₃(−3) = 59.
- 17 < 11² = 121 ✓, and 59 < 17^(3/2) ≈ 70.09 ✓.

### Example 2: a = 24 (the conjecture holds)

- Sun's Remark 2.4: the first primes with least positive primitive root 24 are 533821, 567631, 672181, 843781, 1035301 (`remark_check.py` reproduces them).
- Each is far below the previous one raised to the power 1 + 1/n, because 1/n is large at the start of the list.

### Example 3: a = −2, n = 13 (Sun's exception)

- p₁₃(−2) = 103 and p₁₄(−2) = 149.
- 103^(14/13) ≈ 147.12 < 149, so the inequality fails. Sun lists this as the only failure in part (ii).

### Why one would believe it

If the primes in the list for a have density δ among all primes, then pₙ(a) ≈ (log p)/δ · n on average, and the allowed jump pₙ(pₙ^(1/n) − 1) ≈ pₙ·(log pₙ)/n is about log p times the average gap. Gaps between primes rarely reach (log p)² (this is why Firoozbakht's conjecture holds for all primes below 2⁶⁴), and the same should hold for these subsequences. Apart from the a = −2 case, Sun's computations found no failure.

## Status

**False.** Part (ii) fails at a = −3, n = 754589. Here p₇₅₄₅₈₉(−3) = 51,459,203 and p₇₅₄₅₉₀(−3) = 51,460,433 > 51,459,203^(1+1/754589) ≈ 51,460,413.9. Below 4.294·10⁹ this is the only failure besides Sun's exception a = −2, n = 13, for every a. Parts (i) and (iii) are not settled. Part (i) has no failure for primes below 4.294·10⁹. The disproof and the programs are in `SOLUTION.md`.

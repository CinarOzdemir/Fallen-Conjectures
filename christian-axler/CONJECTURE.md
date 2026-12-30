# Axler's Conjecture 3.4: the log-distance between the nth prime and the geometric mean of the first n primes

## Source

- **Author:** Christian Axler (Institute of Mathematics, Heinrich-Heine University Düsseldorf, Düsseldorf, Germany)
- **Paper:** *On the arithmetic and geometric means of the first n prime numbers*, Mediterranean Journal of Mathematics 15 (2018), no. 3, Art. 93 (arXiv title: *On the arithmetic and geometric means of the prime numbers*)
- **arXiv:** [1609.07934](https://arxiv.org/abs/1609.07934) [math.NT], version 2, submitted 4 September 2017 (journal DOI 10.1007/s00009-018-1137-5; numbering checked in arXiv v2 only)
- **Location in the paper:** Section 3 (New estimates for the quantity D(n)), Subsection 3.1, Conjecture 3.4
- **Evidence given by the author:** Corollary 3.3: the inequality holds for every n with 264 ≤ n ≤ π(10¹⁹) = 234,057,667,276,344,607 and for every n ≥ π(e^(1160159/13)) + 1. The middle range (p_n between 10¹⁹ and e^89243) was open.
- **Later evidence:** cited by A. Ghosh, *An asymptotic formula for the Chebyshev theta function* (arXiv:1902.09231), who uses Axler's bounds for D(n) but does not address the conjecture; E. Mehdi-Nezhad and A. M. Rahimi (arXiv:2611.32537, Nov 2026) study the same quantity log(p_n/G_n) but not this inequality. Checked on 26 Dec 2026: Semantic Scholar (lists no citations, so incomplete), arXiv searches for Axler, "geometric mean" and primes since 2017, Axler's later papers (arXiv:2203.05917, 2207.02486, 2406.04018), and web searches. No resolution found.

## Definitions

For integers n ≥ 1:

- **p_n** is the nth prime (p₁ = 2, p₂ = 3, …), and **L = log p_n** is its natural logarithm.
- **θ(x)** = Σ_{p ≤ x} log p, the sum of the logarithms of the primes up to x (Chebyshev's θ-function). So θ(p_n) = log(p₁p₂⋯p_n).
- **G_n** = (p₁p₂⋯p_n)^(1/n) is the geometric mean of the first n primes, so log G_n = θ(p_n)/n.
- **D(n)** = log p_n − θ(p_n)/n = log(p_n/G_n). By the prime number theorem D(n) → 1, that is, p_n/G_n → e.
- **π(x)** is the number of primes up to x, so π(p_n) = n.

Axler proves (Proposition 2.1) the asymptotic expansion D(n) = 1 + 1/L + 3/L² + 13/L³ + O(1/L⁴), so the inequality below holds for all sufficiently large n, and (Proposition 3.1) the weaker explicit bound D(n) > 1 + 1/L + 2.7/L² for every n ≥ 218.

## The conjecture

> **Conjecture 3.4.** The inequality (3.7)
> D(n) > 1 + 1/log p_n + 3/log² p_n
> holds for every positive integer n ≥ 264.

In words: the first three terms of the expansion of log(p_n/G_n) are already a strict lower bound from n = 264 on, which goes beyond Proposition 3.1 by replacing 2.7 with the exact second-order coefficient 3.

The threshold "n ≥ 264" matters. The inequality fails for n = 263 and for 162 smaller values of n, the last ones being n = 255, …, 259 and 263 (computed below).

## In simple terms

Take the list of primes 2, 3, 5, 7, 11, … Then:

1. **Average them multiplicatively.** Multiply the first n primes and take the nth root: this is their geometric mean G_n.
2. **Compare with the last one.** Divide the nth prime p_n by G_n and take the logarithm. This "distance" D(n) tends to 1.
3. **Ask how fast.** D(n) approaches 1 from above, roughly like 1 + 1/L + 3/L² + 13/L³ with L = log p_n.

It was known that D(n) stays above 1 + 1/L + 2.7/L² from n = 218 on. The conjecture says that D(n) stays above 1 + 1/L + 3/L² for every n from 264 on.

### Example 1: n = 264 (the conjecture holds)

- p₂₆₄ = 1693, L = log 1693 = 7.43425…
- θ(1693) = log(2·3·5⋯1693) = 1646.54214…, so θ/n = 6.23690…
- D(264) = 7.43425… − 6.23690… = 1.19735533…
- 1 + 1/L + 3/L² = 1.18879321…
- 1.19735533 > 1.18879321 (margin 0.00856). ✓

### Example 2: n = 10000 (the conjecture holds)

- p₁₀₀₀₀ = 104729, θ(104729) = 104392.20202…
- D(10000) = 1.11991114…, while 1 + 1/L + 3/L² = 1.10896451…
- 1.11991114 > 1.10896451 (margin 0.01095). ✓

### Example 3: n = 263 (just below the threshold, the inequality fails)

- p₂₆₃ = 1669, θ(1669) = 1639.10788…, D(263) = 1.18763056…
- 1 + 1/L + 3/L² = 1.18926113…, so D(263) < bound (margin −0.00163).
- The next prime is 1693, after a gap of 24. A large gap raises log p_n while barely changing θ(p_n)/n, so D jumps up; that is why n = 264 is the last switch. Small n fail because the omitted terms 13/L³ + … are not yet dominant and prime gaps make D(n) jagged.

### Why one would believe it

The difference D(n) − (1 + 1/L + 3/L²) behaves like 13/L³, which is positive, and the error in the prime number theorem is much smaller than 1/L³ for large x. The only question is whether explicit error bounds are strong enough in the middle range. Axler checked everything up to p_n = 10¹⁹ and proved the inequality beyond e^89243 with the explicit bounds available in 2016; the gap between those two ranges was the open part.

## Status

**True.** It follows for all p_n ≥ 2·10¹⁰ from the explicit bounds |θ(x) − x| of Broadbent, Kadiri, Lumley, Ng and Wilk (2021) through an exact identity for π(x), and for smaller n by direct computation; n = 263 is the last failure. The proof and the programs are in `SOLUTION.md`.

# Comparative Prime Number Theory Problem 22 (Greg Martin, after Shanks): the logarithmic density of Shanks' bias for λ(n)χ₋₄(n)

## Source

- **Problem author:** Greg Martin (Department of Mathematics, University of British Columbia, Vancouver, Canada), in the list compiled by Alia Hamieh, Habiba Kadiri, Greg Martin and Nathan Ng
- **Paper:** *Comparative Prime Number Theory Problem List* (PIMS CRG "L-functions in Analytic Number Theory", circulated for the Comparative Prime Number Theory Symposium, UBC, June 2024)
- **arXiv:** [2407.03530](https://arxiv.org/abs/2407.03530) [math.NT], version 1, submitted 3 July 2024
- **Location in the paper:** section "Computational problems", Problem #22
- **Underlying observation:** D. Shanks, *Quadratic residues and the distribution of primes*, Math. Tables Aids Comput. 13 (1959), 272–284.
- **Evidence given:** none; the problem asks for a computation. The list is cited by four later papers (Semantic Scholar, checked 26 December 2026). One of them, S. Lee, *Shanks' bias in function fields* ([arXiv:2509.16142](https://arxiv.org/abs/2509.16142)), treats the function-field analogue and calls itself "an answer to a function field analogue of Problem 22"; it does not compute the densities over ℚ. No other paper computing them was found (Semantic Scholar citations, arXiv listing, web search, 26 December 2026).

## Definitions

For a real number x ≥ 1 and a quadratic Dirichlet character χ:

- **Ω(n)** is the number of prime factors of n counted with multiplicity, and **λ(n)** = (−1)^Ω(n) is the **Liouville function**.
- **χ₋₄** is the non-principal character mod 4: χ₋₄(n) = 1 for n ≡ 1, −1 for n ≡ 3, 0 for even n. **χ₋₃** is the non-principal character mod 3. In general χ_d(n) = (d/n), the Kronecker symbol.
- **A_χ(x)** = Σ_{n ≤ x} λ(n)χ(n) = #{n ≤ x : λ(n)χ(n) = 1} − #{n ≤ x : λ(n)χ(n) = −1}, the **Shanks race** between the two values.
- The **logarithmic density** of a set P ⊂ [1, ∞) is δ(P) = lim_{X→∞} (1/log X)∫_{P∩[1,X]} dx/x, when the limit exists.
- **GRH** is the Riemann hypothesis for L(s, χ) (all non-trivial zeros on Re s = ½); **LI** is the hypothesis that the positive imaginary parts γ of those zeros are linearly independent over ℚ.

Shanks' combinatorial reasoning says that odd n with Ω(n) = k lean towards the class (−1)^k mod 4, the case k = 1 being Chebyshev's bias. Summed over k this says λ(n)χ₋₄(n) leans towards +1, that is, A_χ₋₄(x) tends to be positive. No part of this is proven.

## The conjecture

> **Problem 22.** Assuming GRH and LI, calculate the logarithmic density of the sets
> {n ≥ 1 : (−1)^Ω(n) χ₋₄(n) = 1} and {n ≥ 1 : (−1)^Ω(n) χ₋₄(n) = −1}.
> Presumably a similar phenomenon should hold for (−1)^Ω(n) χ(n) for any quadratic character χ; the case χ = χ₋₃ (the nonprincipal Dirichlet character modulo 3) might be particularly pronounced.

Read literally, the two sets of integers n each have density ¼ (the odd n split evenly), so the literal reading is trivial. The intended meaning, as in every prime number race and in Lee's function-field version, is the race between the two counts: compute

  δ(χ) = δ({x ≥ 1 : A_χ(x) > 0}) and 1 − δ(χ) = δ({x ≥ 1 : A_χ(x) < 0})

for χ = χ₋₄, and see how pronounced the bias is for χ₋₃ and other quadratic characters. This is the reading used here.

In words: how much of the time (on a logarithmic scale) are integers with λ(n)χ(n) = +1 ahead of those with λ(n)χ(n) = −1?

## In simple terms

Take every odd whole number n up to x (for χ₋₄). Then:

1. **Count its prime factors** with repeats (45 = 3·3·5 has three) and note whether n leaves remainder 1 or 3 on division by 4.
2. **Score it** +1 if "even number of factors and remainder 1" or "odd number of factors and remainder 3", and −1 otherwise. This score is λ(n)χ₋₄(n).
3. **Race the two scores.** A(x) is the number of +1 scores minus the number of −1 scores up to x.

Shanks noticed in 1959 that A(x) is almost always positive. The problem asks for the exact proportion of the time (measured on a log scale, as for Chebyshev's bias) that it is positive, under the standard hypotheses about zeros of L-functions.

### Example 1: χ₋₄, x = 15 (positive)

- Odd n = 1, 3, 5, 7, 9, 11, 13, 15 with Ω = 0, 1, 1, 1, 2, 1, 1, 2 and n mod 4 = 1, 3, 1, 3, 1, 3, 1, 3.
- λ(n)χ₋₄(n) = +1, +1, −1, +1, +1, +1, −1, −1, so A(x) at those n is 1, 2, 1, 2, 3, 4, 3, 2.
- A(15) = 2 > 0. ✓

### Example 2: χ₋₄ and χ₋₃ up to 10⁸ (always positive)

- A_χ₋₄(10⁸) = 6504 and A_χ₋₃(10⁸) = 11135. Both sums are ≥ 1 for every x ≤ 10⁸; their smallest values of A/√x beyond x = 10⁴ are about 0.18 and 0.80 (`scan_shanks.c`).

### Example 3: the comparison with Chebyshev's bias

- For primes, π(x; 4, 3) > π(x; 4, 1) has logarithmic density 0.9959 under GRH and LI (Rubinstein–Sarnak), and the first exception is at x = 26861.
- For A_χ₋₄ the walk of Sun's equivalent sum to 10¹² (zhi-wei-sun-2/ in this project; S₋₄ = −A_χ₋₄) found no x ≤ 10¹² with A_χ₋₄(x) ≤ 0. So Shanks' bias is much stronger than Chebyshev's, and the density must be very close to 1.

### Why one would believe it

The Dirichlet series of λχ is L(2s, χ²)/L(s, χ). The factor ζ(2s) inside L(2s, χ²) has a pole at s = ½, which gives A_χ(x) a positive drift B_χ·√x with B_χ = Π_{p | q}(1 − 1/p)/L(½, χ). The zeros of L(s, χ) give oscillations of the same order √x. Under GRH and LI, A_χ(x)/√x has a limiting distribution, the law of B_χ + Σ_γ 2|c_γ| cos θ_γ with independent uniform phases θ_γ, and the density asked for is the probability that this is positive. That is the same framework as Rubinstein–Sarnak's for Chebyshev's bias.

## Status

**Partially resolved (numerically, under GRH and LI; no rigorous error bound).** With 1077 zeros of L(s, χ₋₄) and a fitted model for the rest, 1 − δ(χ₋₄) = 4.7·10⁻⁵ (between 4.6·10⁻⁵ and 5.0·10⁻⁵ when the tail model is varied by a factor 2), so δ(χ₋₄) ≈ 0.99995; two inversion methods and a GPU Monte Carlo agree. For χ₋₃ the bias is far more pronounced: 1 − δ(χ₋₃) is of order 10⁻³⁸ (between 10⁻⁴² and 10⁻³² under the same variations), so only the order of magnitude is determined. Rigorous error bounds, as in Rubinstein–Sarnak, were not attempted. The computation and its checks are in `SOLUTION.md`.

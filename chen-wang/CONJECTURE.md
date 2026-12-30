# Wang–Krattenthaler's Conjecture 11.5: the "modulus 7 Borwein Conjecture" on the signs of the coefficients of (q;q)₇ₙ/(q⁷;q⁷)ₙ

## Source

- **Authors:** Chen Wang and Christian Krattenthaler (Fakultät für Mathematik, Universität Wien, Vienna, Austria)
- **Paper:** *An asymptotic approach to Borwein-type sign pattern theorems*
- **arXiv:** [2201.12415](https://arxiv.org/abs/2201.12415) [math.CO], version 1, submitted 28 January 2022. It also appears as Conjecture 3.11.4 in Chen Wang's doctoral thesis (Universität Wien).
- **Location in the paper:** Section 11 (Discussion and outlook), item (3) "More conjectures", Conjecture 11.5. The companion Conjecture 11.3 (a "modulus 4 Borwein Conjecture") is on page 40.
- **Restated in a refereed paper:** A. Berkovich and A. Dhar, *New Borwein-type conjectures*, Experimental Mathematics (2025), DOI [10.1080/10586458.2025.2471935](https://doi.org/10.1080/10586458.2025.2471935), [arXiv:2407.13788](https://arxiv.org/abs/2407.13788). It is Conjecture 1.5 there, word for word, including "for all m and n".
- **Evidence given by the authors:** "extensive computer calculations"; no range of n is stated. Remark 11.6(2) gives a heuristic for the constant 0.302.

## Definitions

For a positive integer n:

- **(a;q)ₖ** is the product (1 − a)(1 − aq)···(1 − aq^(k−1)). So (q;q)₇ₙ = (1 − q)(1 − q²)···(1 − q^(7n)).
- **Pₙ(q)** is (q;q)₇ₙ / (q⁷;q⁷)ₙ. Cancelling the factors 1 − q^(7j) leaves the product of (1 − q^j) over 1 ≤ j ≤ 7n with 7 ∤ j. So Pₙ is a polynomial with integer coefficients, of degree 21n². It is palindromic: the coefficient of q^m equals that of q^(21n²−m).
- **dₘ(n)** is the coefficient of q^m in Pₙ(q).
- The **residue class** of an exponent m is m mod 7.

The paper proves nothing about Pₙ. It proves the First and Second Borwein Conjectures (for (1 − q^(3j−2))(1 − q^(3j−1))), using the same kind of product.

## The conjecture

> **Conjecture 11.5 (A modulus 7 "Borwein Conjecture").** For positive integers n, consider the expansion of the polynomial (q;q)₇ₙ/(q⁷;q⁷)ₙ = Σ_{m=0}^{21n²} dₘ(n) q^m. Then
> d₇ₘ(n) ≥ 0 and d₇ₘ₊₁(n), d₇ₘ₊₃(n), d₇ₘ₊₄(n), d₇ₘ₊₆(n) ≤ 0, for all m and n, (11.9)
> while d₇ₘ₊₅(n) ≥ 0 for m ≤ 3α(n)n² and ≤ 0 for m > 3α(n)n², (11.10)
> where α(n) seems to stabilise around 0.302.

In words: in every Pₙ, the coefficients with exponent ≡ 0 (mod 7) are never negative, those with exponent ≡ 1, 3, 4 or 6 (mod 7) are never positive, and those with exponent ≡ 5 change sign exactly once, about 30% of the way along. By palindromy, the class ≡ 2 behaves like class 5 read backwards.

No hypothesis restricts n: (11.9) is claimed "for all m and n".

## In simple terms

Take the numbers 1, 2, …, 7n and cross out the multiples of 7. Then:

1. **Build a polynomial.** Multiply together the factors (1 − q^j) for the remaining numbers j.
2. **Sort the coefficients.** Put the coefficient of q^m into one of seven bins, according to the remainder of m on division by 7.
3. **Read the signs.** Check whether each bin is all ≥ 0, all ≤ 0, or changes sign.

The conjecture says that, for every n, bin 0 is all ≥ 0 and bins 1, 3, 4 and 6 are all ≤ 0.

### Example 1: n = 1 (the conjecture holds)

- P₁ = (1 − q)(1 − q²)···(1 − q⁶) = 1 − q − q² + q⁵ + 2q⁷ − q⁹ − q¹⁰ − q¹¹ − q¹² + 2q¹⁴ + q¹⁶ − q¹⁹ − q²⁰ + q²¹.
- Bin 0 (exponents 0, 7, 14, 21): 1, 2, 2, 1, all ≥ 0. ✓
- Bin 1: −1, 0, 0. Bin 3: 0, −1, 0. Bin 4: 0, −1, 0. Bin 6: 0, 0, −1. All ≤ 0. ✓
- Bin 5: +1, −1, −1, one sign change. ✓

### Example 2: n = 4 (the conjecture holds)

- P₄ has degree 336. Bin 0 starts 1, 2, 3, 5, 8, 10, 14, 17 and is ≥ 0 throughout.
- Bins 1, 3, 4 and 6 are ≤ 0 throughout (bin 1 starts −1, −1, −3, −3, −5, …).
- Bin 5 starts 1, 0, 1, 2, 2, … and changes sign once. ✓

### Example 3: the low end (delicate)

- For m ≤ 7n, dₘ(n) equals the coefficient of q^m in the infinite product (q;q)_∞/(q⁷;q⁷)_∞, since the omitted factors have degree above 7n.
- That series has many zero coefficients (e.g. at q³, q⁴, q⁶, q¹⁰). It satisfies (11.9) for every m ≤ 20000 (computed with exact power series).
- So (11.9) near the low end is a statement about an eta quotient. The real content, and the risk, is in the middle and upper parts of Pₙ, where the truncation matters.

### Why one would believe it

Remark 11.6(2) of the paper: the generating function has three pairs of equally strong saddle points at re^(±2πiℓ/7), ℓ = 1, 2, 3. Summing their contributions gives a main term whose sign depends only on m mod 7, except for class 5 (and 2), where it vanishes at r^(7n) ≈ 0.6089. That point gives α ≈ 0.30214. This heuristic describes large n. For small n the lower-order terms are not negligible.

## Status

**False.** (11.9) fails for n = 2, where d₄₁(2) = d₄₃(2) = +1 although 41 ≡ 6 and 43 ≡ 1 (mod 7). It also fails for n = 3, where d₅₅(3) = d₁₃₄(3) = +1. It holds for every other n ≤ 100, and (11.10) holds for every n ≤ 100 with α(n) → 0.302. The companion Conjecture 11.3 (modulus 4) has an unlisted exception at δ = 1, n = 3. The proof and the programs are in `SOLUTION.md`.

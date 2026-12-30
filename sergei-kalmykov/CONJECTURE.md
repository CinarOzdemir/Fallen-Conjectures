# Kalmykov–Karp Conjecture 1: nonnegative coefficients of the generalized Turánian of a shifted hypergeometric series for real shifts

## Source

- **Authors:** Sergei I. Kalmykov (Shanghai Jiao Tong University, Shanghai, China) and Dmitrii B. Karp (Far Eastern Federal University, Vladivostok, Russia)
- **Paper:** *Log-concavity and Turán-type inequalities for the generalized hypergeometric function*, Analysis Mathematica 43(4) (2017) 567–580, DOI [10.1007/s10476-017-0503-z](https://doi.org/10.1007/s10476-017-0503-z)
- **arXiv:** [1611.06724](https://arxiv.org/abs/1611.06724) [math.CA], version 1, submitted 21 November 2016 (the only arXiv version; statements below are quoted from it)
- **Location in the paper:** Section 4, Conjecture 1 (stated right after Theorem 3); Conjecture 2 makes the same coefficient claim for a wider family.
- **Evidence given by the authors:** Theorem 3 proves the claim when one shift is a positive integer. The authors report "numerical counterexamples to Theorem 3 when 0 ≤ μ, α, β < 1" and say that this "and numerical experiments" motivate the conjecture, which keeps μ ≥ 1.

## Definitions

For positive parameter vectors a = (a₁, …, a_p), b = (b₁, …, b_q) and x ≥ 0:

- **eₖ(c)** is the k-th elementary symmetric polynomial of the entries of c (e₀ = 1).
- **Condition (13)** (for p ≤ q) is the chain e_q(b)/e_p(a) ≤ e_{q−1}(b)/e_{p−1}(a) ≤ … ≤ e_{q−p+1}(b)/e₁(a) ≤ e_{q−p}(b). By the paper's Lemma 3 it makes R(t) = ∏(aᵢ + t)/∏(b_j + t) decreasing on (0, ∞).
- **G(t)** = ∏ Γ(aᵢ + t) / ∏ Γ(b_j + t). Note G(t + 1) = G(t)·R(t).
- **The shifted series** (formula (10)) is f(μ; x) = Σ_{n≥0} G(μ + n) xⁿ/n! = [∏Γ(a + μ)/∏Γ(b + μ)]·pFq(a + μ; b + μ; x).
- **The generalized Turánian** (formula (9)) is Δ_f(α, β; x) = f(μ+α; x) f(μ+β; x) − f(μ; x) f(μ+α+β; x) = Σ_{m≥0} δ_m xᵐ, so
  δ_m = Σ_{k=0}^{m} [G(μ+α+k)G(μ+β+m−k) − G(μ+k)G(μ+α+β+m−k)] / (k!(m−k)!).

The paper proves (Theorem 3) that if p ≤ q and (13) holds, then Δ_f(α, β; x) ≥ 0 for x ≥ 0, μ, β ≥ 0 and α ∈ ℕ, and that δ_m ≥ 0 for every m if moreover α ≤ β + 1 (and the reverse inequalities when p ≥ q under condition (12)).

## The conjecture

> **Conjecture 1.** All conclusions of Theorem 3 hold for all α, β ≥ 0 if μ ≥ 1.

In words: for p ≤ q and (13), μ ≥ 1 and any real shifts α, β ≥ 0 (with α ≤ β + 1 for the coefficient part), every Taylor coefficient δ_m of the generalized Turánian is nonnegative; that is, μ ↦ f(μ; x) is "coefficient-wise log-concave" on [1, ∞). This goes beyond Theorem 3 by allowing non-integer shifts.

The hypothesis "μ ≥ 1" matters: the authors report that the conclusions fail for some parameters with 0 ≤ μ, α, β < 1. Conjecture 2 claims the same nonnegativity of coefficients for the function (3) with two groups of parameters, under (13) for both groups, on [1, ∞).

## In simple terms

Take a power series whose n-th coefficient is a ratio of gamma functions evaluated at μ + n. Then:

1. **Shift it.** Move the parameter μ by α, by β, and by α + β.
2. **Compare products.** Multiply the series shifted by α and by β, and subtract the product of the unshifted series and the series shifted by α + β.
3. **Look at the coefficients.** Expand the difference in powers of x.

It is known that every coefficient is ≥ 0 when one of the shifts is a whole number. The conjecture says that this stays true for all real shifts once μ ≥ 1.

### Example 1: p = 1, q = 3, a = 3, b = (1/10, 1/10, 1/10), μ = 1, α = 1, β = 1/10 (the conjecture holds)

- (13): e₃(b)/e₁(a) = 1/3000 ≤ e₂(b) = 3/100. ✓ Here α is an integer, so Theorem 3 applies.
- Arb ball arithmetic (`examples.py`, part (e)): δ₀ = 38.79604148…, δ₁ = 29.81309862…, δ₂ = 16.85760487…, all > 0. ✓

### Example 2: p = 0, q = 1, b = 1/2, μ = 1, α = β = 1/10 (the conjecture holds)

- Here f(μ; x) = Σ xⁿ/(n! Γ(μ + 1/2 + n)), a modified Bessel function up to a power of x; (13) is empty.
- δ₀ = 0.01071781302…, δ₁ = 0.007309840962…, δ₂ = 0.002524608160…, all > 0. ✓

### Example 3: p = 0, q = 3, b = (1/10, 1/10, 1/10), μ = 1, α = β = 1/2 (a delicate case)

- δ₀ = 0.9517216573…, δ₁ = 0.08872560870…, δ₂ = 0.01927004498…, all > 0, so the claim holds here.
- With the same parameters but equal shifts below about 0.2387, δ₁ becomes negative (see `SOLUTION.md`). This shows how sensitive the coefficient δ₁ is to the size of the shifts when several denominator parameters are small.

### Why one would believe it

The integer-shift case is a theorem, the function-level inequality Δ_f ≥ 0 does hold in all cases tested, and coefficient-wise log-concavity is known in related families (Kalmykov–Karp 2013, Karp–Sitnik). The proof of Theorem 3 only uses that R is decreasing, so one might expect real shifts to behave the same way once μ is away from 0. What could break it is the convexity of R, which the integer-shift proof never needs.

## Status

**False.** For p = 1, q = 3, a = 3, b = (1/10, 1/10, 1/10), μ = 1 and α = β = 1/10, the coefficient δ₁ equals −0.06554084755… < 0 (certified by interval arithmetic), and for every μ ≥ 1 there are parameters satisfying (13) with δ₁ < 0, so no lower bound on μ rescues the claim. The proof and the programs are in `SOLUTION.md`.

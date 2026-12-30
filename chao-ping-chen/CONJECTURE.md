# Chen–Choi Conjecture 1: complete monotonicity of the logarithm of the Gurland ratio Γ(1/x)Γ(3/x)/Γ(2/x)²

## Source

- **Authors:** Chao-Ping Chen (School of Mathematics and Informatics, Henan Polytechnic University, Jiaozuo, China) and Junesang Choi (Department of Mathematics, Dongguk University, Gyeongju, Republic of Korea)
- **Paper:** *Completely monotonic functions related to Gurland's ratio for the gamma function*
- **DOI:** [10.7153/mia-20-43](https://doi.org/10.7153/mia-20-43) [Mathematical Inequalities & Applications 20 (2017), no. 3, 651–659; MSC 33B15, 26A48]
- **Location in the paper:** Section 3 (Concluding remarks), Conjecture 1, with the equivalent Conjecture 2 right after it
- **Evidence given by the authors:** "Computer experiments indicate that x ↦ ln F(x) is not only decreasing and convex but also completely monotonic on (0, ∞)." The cases n = 0, 1, 2 are proved (n = 0, 1 by Merkle; n = 2 is their Theorem 1 and Remark 2).
- **Later work:** the paper is cited 8 times (Semantic Scholar, checked 26 December 2026). Yang, Xi and Zheng (Math. Inequal. Appl. 23 (2020)) prove complete monotonicity of the second derivative of ln F(1/x) in the *other* variable 1/x, which does not give Conjecture 1. No citing paper, arXiv paper or web page found on 26 December 2026 states a proof or disproof.

## Definitions

For a real number x > 0:

- **Γ** is Euler's gamma function, and **ψ = Γ′/Γ** is the digamma function.
- **Gurland's ratio** is T(a, b) = Γ(a)Γ(b)/Γ((a + b)/2)² for a, b > 0. Gurland (1956) studied it in statistics.
- **F(x)** = T(1/x, 3/x) = Γ(1/x)Γ(3/x)/Γ(2/x)². It is the ratio of the variance to the squared mean absolute value of a generalized Gaussian random variable with shape parameter x (the "Mallat ratio" of image processing).
- A function f on (0, ∞) is **completely monotonic** if it has derivatives of all orders and (−1)ⁿ f⁽ⁿ⁾(x) ≥ 0 for all x > 0 and n = 0, 1, 2, … . By Bernstein's theorem these are exactly the Laplace transforms ∫₀^∞ e^(−xt) dμ(t) of non-negative measures μ.
- **L(x)** = ln Γ(x) + ln Γ(3x) − 2 ln Γ(2x) − ln(4/3), so that ln F(x) = L(1/x) + ln(4/3).

Merkle (Comput. Math. Appl. 49 (2005)) proved that F is decreasing and convex, with F(x) → ∞ as x → 0⁺ and F(x) → 4/3 as x → ∞. Chen and Choi prove (Theorem 1, Remark 2) that ln F is convex, i.e. (ln F)″ > 0.

## The conjecture

> **Conjecture 1.** The following inequality holds true:
> (−1)ⁿ [ln F(x)]⁽ⁿ⁾ > 0  (x > 0; n ∈ ℕ₀).
>
> **Conjecture 2.** The following inequality holds true:
> [xⁿ⁻¹ L(x)]⁽ⁿ⁾ > 0  (x > 0; n ∈ ℕ₀).

In words: the logarithm of the Gurland ratio Γ(1/x)Γ(3/x)/Γ(2/x)² is a (strictly) completely monotonic function of x, not only positive, decreasing and convex as was known. The authors show (their Theorem 3, identity (22)) that Conjecture 2 is the same statement written in the variable y = 1/x.

The difficulty is the variable 1/x. The usual tool, a Laplace representation of ln Γ, is a Laplace transform in 1/x, and e^(−t/x) is increasing in x, not completely monotonic. So the known representations do not settle the sign of high derivatives in x.

## In simple terms

Take the gamma function, which extends the factorial (Γ(n + 1) = n!). Then:

1. **Build the ratio.** For x > 0, put the three numbers 1/x, 2/x, 3/x into Γ and form F(x) = Γ(1/x)·Γ(3/x) / Γ(2/x)².
2. **Take the logarithm.** Look at ln F(x) as a function of x.
3. **Ask about its derivatives.** The value is positive, the slope is negative, the second derivative is positive, and the conjecture says the signs keep alternating +, −, +, −, … for every derivative, at every x > 0.

It was known that ln F is positive, decreasing and convex (the first three signs). The conjecture says all the infinitely many signs alternate.

### Example 1: x = 1 (the conjecture holds)

- F(1) = Γ(1)Γ(3)/Γ(2)² = 1·2/1 = 2, so ln F(1) = ln 2 ≈ 0.6931 > 0.
- (ln F)′(x) = −x⁻²[ψ(1/x) + 3ψ(3/x) − 4ψ(2/x)]. With ψ(1) = −γ, ψ(2) = 1 − γ, ψ(3) = 3/2 − γ (γ is Euler's constant): −(ln F)′(1) = −γ + 3(3/2 − γ) − 4(1 − γ) = 1/2 > 0.
- `examples.py` gives (ln F)″(1) ≈ 1.03987 > 0 and −(ln F)‴(1) ≈ 3.13984 > 0. ✓

### Example 2: x = 2 (the conjecture holds)

- F(2) = Γ(1/2)Γ(3/2)/Γ(1)² = √π·(√π/2) = π/2, so ln F(2) = ln(π/2) ≈ 0.45158 > 0.
- −(ln F)′(2) = (1/4)[ψ(1/2) + 3ψ(3/2) − 4ψ(1)] = (6 − 8 ln 2)/4 = 3/2 − 2 ln 2 ≈ 0.11371 > 0.
- (ln F)″(2) ≈ 0.12549 > 0 and −(ln F)‴(2) ≈ 0.19434 > 0 (`examples.py`). ✓

### Example 3: the two ends of (0, ∞) (where the claim is most delicate)

- As x → 0⁺, x·ln F(x) → 3 ln 3 − 4 ln 2 ≈ 0.52325 (at x = 0.001 the product is 0.52339), so ln F blows up like a positive multiple of 1/x.
- As x → ∞, ln F(x) → ln(4/3) ≈ 0.287682 (at x = 1000 it is 0.287684), and the derivatives vanish fast: x³·(−(ln F)′(x)) → π²/3 ≈ 3.28987 (3.28843 at x = 10⁴).
- At the right end all derivatives are tiny (at x = 1000, −(ln F)′ ≈ 3.3·10⁻⁹ and −(ln F)‴ ≈ 3.9·10⁻¹⁴), so a sign error in some high derivative there would be invisible to plots. This is where computer experiments are least convincing.

### Why one would believe it

Heuristically, ln F interpolates between two completely monotonic-looking regimes, c/x near 0 and ln(4/3) + ζ(2)/x² near ∞, with no visible oscillation in between. The authors' computer experiments support it, and the first three signs are proved. Nothing beyond n = 2 was known.

## Status

**True.** ln F(x) − ln(4/3) is the sum over n ≥ 1 of ln[(nx + 2)²/((nx + 1)(nx + 3))], by the Weierstrass product for Γ, and each term is the Laplace transform of the positive function e^(−t/n)(1 − e^(−t/n))²/t. This proves Conjectures 1 and 2 for all n. The proof and the programs are in `SOLUTION.md`.

# Baricz–Ponnusamy Conjecture: log-convexity in the order of the product I_ν(u)K_ν(u) of modified Bessel functions

## Source

- **Authors:** Árpád Baricz (Department of Economics, Babeș-Bolyai University, Cluj-Napoca, Romania) and Saminathan Ponnusamy (Department of Mathematics, Indian Institute of Technology Madras, Chennai, India)
- **Paper:** *On Turán type inequalities for modified Bessel functions*, Proc. Amer. Math. Soc. 141 (2013), no. 2, 523–532
- **arXiv:** [1010.3346](https://arxiv.org/abs/1010.3346) [math.CA], version 1 (the only version), submitted 16 October 2010
- **Location in the paper:** end of Section 3 ("Comments and concluding remarks"), the unnumbered "Conjecture", stated right after Theorems 1 and 2 ("Motivated by Theorems 1 and 2 we conjecture the following"). The abstract announces it: "At the end of this note a conjecture is posed, which may be of interest for further research."
- **Evidence given by the authors:** none stated. The motivation is Theorem 1(4), which says that ν ↦ I_√ν(u)K_√ν(u) is log-convex on (0, ∞) (variable √ν), and Theorem 2, which says that ν ↦ I_ν(u)K_ν(u) is decreasing and, for ν ≥ 1/2, satisfies 2P_ν ≤ P_(ν−1) + P_(ν+1).
- **Later work:** Baricz, Jankov Maširević, Ponnusamy and Singh, *Bounds for the product of modified Bessel functions* (arXiv:1511.06082, 2015), prove (their Theorem 6) that P_ν(x) multiplied by a gamma-function factor in ν is strictly log-convex in ν on (−1/2, ∞), and say this result "is related to the open problem posed in [4]" (= this paper). The paper has 12 citations on Semantic Scholar (checked 26 December 2026). None of them, and no arXiv or web source found, states whether the conjecture is true or false. Baricz's Expo. Math. 2015 paper (arXiv:1202.4853) gives Turán-type bounds for P_ν whose Corollary 2 and Fig. 3 show P_1² > P_0P_2 for larger u, which contradicts log-convexity, but that paper does not connect this to the conjecture.

## Definitions

For a real order ν and a real argument u > 0:

- **I_ν(u)** and **K_ν(u)** are the modified Bessel functions of the first and second kind: the solutions of u²y″ + uy′ − (u² + ν²)y = 0 that grow, respectively decay, like e^(±u)/√u as u → ∞. K_(−ν) = K_ν, and I_(−n) = I_n for integers n.
- For ν > −1, both I_ν(u) and K_ν(u) are positive, so **P_ν(u) = I_ν(u)K_ν(u)** is positive.
- A positive function g on an interval J is **log-convex** if ln g is convex. Equivalently, g(λa + (1 − λ)b) ≤ g(a)^λ g(b)^(1−λ) for all a, b in J and λ in [0, 1]. In particular, it then satisfies the **midpoint (Turán-type) inequality** g(ν)² ≤ g(ν − h)·g(ν + h) whenever ν ± h lie in J.
- For orders ±1/2 everything is elementary: P_(1/2)(u) = (1 − e^(−2u))/(2u) and P_(−1/2)(u) = (1 + e^(−2u))/(2u).

The paper proves (Theorem 2) that ν ↦ P_ν(u) is decreasing on [0, ∞) for every u > 0. It also proves the convexity-type inequality 2P_ν(u) ≤ P_(ν−1)(u) + P_(ν+1)(u) for ν ≥ 1/2, and log-convexity of the related function ν ↦ P_√ν(u) on (0, ∞) (Theorem 1(4)).

## The conjecture

> **Conjecture.** The function ν ↦ I_ν(u)K_ν(u) is log-convex on (−1, ∞) for all u > 0 fixed.

In words: for every fixed u > 0, the logarithm of the product I_ν(u)K_ν(u) is a convex function of the order ν on the whole interval ν > −1. This would strengthen both the proved convexity inequality of Theorem 2 and the log-convexity in √ν of Theorem 1(4).

The hypothesis "ν > −1" matters. For −2 < ν < −1 the function I_ν(u) is negative at small u (Example 3), so ln P_ν is not even defined there.

## In simple terms

Take the two standard solutions of the modified Bessel equation, one growing and one decaying, and multiply them. Then:

1. **Fix the argument.** Choose a number u > 0 and keep it fixed.
2. **Vary the order.** Let the order ν run over all real numbers greater than −1, and record P_ν(u) = I_ν(u)K_ν(u).
3. **Ask about the shape.** Plot ln P_ν(u) against ν. The conjecture says that this curve always bends upwards (is convex), for every choice of u.

It is known that the curve goes down as ν increases, and that the values at ν − 1, ν, ν + 1 satisfy a convexity inequality when ν ≥ 1/2. The conjecture asks for the stronger property that the logarithm is convex on all of (−1, ∞).

### Example 1: u = 1/2, orders 0, 1, 2 (consistent with the conjecture)

- P_0(1/2) = 0.9831043…, P_1(1/2) = 0.4271867…, P_2(1/2) = 0.2408973… (`examples.py`, Arb).
- P_1² = 0.1824885 and P_0·P_2 = 0.2368272.
- P_1² − P_0P_2 = −0.0543 < 0, as log-convexity requires. ✓

### Example 2: u = 1/2, orders 1/2, 1, 3/2 (consistent with the conjecture)

- P_(1/2)(1/2) = 1 − e^(−1) = 0.6321206…, P_1(1/2) = 0.4271867…, P_(3/2)(1/2) = 0.3109150….
- P_1² − P_(1/2)P_(3/2) = −0.0140 < 0, again as log-convexity requires. ✓

### Example 3: order −3/2, outside the range (why the range starts at −1)

- I_(−3/2)(u) = √(2/(πu))·(sinh u − cosh u/u). At u = 1/2 this is −1.9568 < 0, and at u = 1 it is −0.2935 < 0. At u = 2 it is +0.9849 > 0.
- So P_(−3/2)(u) is negative for small u (−6.3109 at u = 1/2), and ln P_ν makes no sense once ν passes below −1. That explains the range (−1, ∞).
- Near ν = −1 the product stays positive but changes quickly, so the left end of the range is the delicate part of the claim.

### Why one would believe it

The authors' Theorem 1 gives log-convexity in the variable √ν, and products of log-convex functions are log-convex. K_ν(u) is log-convex in ν on all of ℝ, while I_ν(u) is log-concave in ν. Whether the product is log-convex therefore depends on which factor wins, and the conjecture bets on K_ν. The small-u examples above agree with this. The authors give no numerical evidence for larger u.

## Status

**False.** For every u > 0 the function ν ↦ I_ν(u)K_ν(u) violates log-convexity somewhere in (−1, ∞). For example, at u = 2, P_0(2)² = 0.067408 > P_(−1/2)(2)·P_(1/2)(2) = (1 − e^(−8))/16 = 0.062479. For large u the product even appears to be log-concave in ν (numerical map in `SOLUTION.md`). It is not log-concave everywhere either (certified at u = 0.01), so the conjecture also fails with "convex" replaced by "concave". The proof and the programs are in `SOLUTION.md`.

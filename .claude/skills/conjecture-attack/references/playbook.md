# Attack playbook

## Contents
- A. Digit and valuation conditions (case study: Chung's Conjecture 5.2)
- B. Biases and signs of summatory functions (case study: Sun's Conjecture 1.2)
- C. Exact limiting profiles from poles (case study: the (−a)^Ω dead end)
- D. Extremal and combinatorial claims
- E. Turning "for all sufficiently large" into a finite computation

## A. Digit and valuation conditions

**Typical claims:** gcd or lcm formulas for binomial coefficients; p-adic valuations of combinatorial numbers; "q never divides X(n) to more than the first power".

**Tools:**
- Legendre: v_p(n!) = Σ ⌊n/p^k⌋.
- Kummer: v_p(C(n,k)) = number of carries when adding k and n − k in base p.
- Lucas: p ∤ C(n,k) iff every base-p digit of k is ≤ the matching digit of n.

**Question to ask:** for a prime q, when is *every* allowed position unlucky? Lucas says the lucky positions k (with q ∤ C(n−1, k−1)) number Π(dᵢ + 1) over the digits dᵢ of n − 1. So failures need n − 1 with very few nonzero base-q digits, and then every one of those few positions excluded by the side conditions.

**Case study:** Chung's claim was gcd B₁(n) = n·p for odd n. With q = 3 and n − 1 = 3^A + 3^C + 2, only 12 positions are lucky. All are excluded when 3^A + 2 is a prime power, no prime power lies in (3^A + 2, n], and gcd(3^A + 1, 3^C + 2) > 1. A family search found A = 14, n = 4,782,975. Brute force over all odd n ≤ 10⁸ independently found the same single value. The hand proof is four steps, and the family gives more counterexamples, conditional on large probable primes.

**Verification:** recompute the gcd from scratch with Legendre's formula over all primes q ≤ n (a different route than the digit test). Then spot-check with exact big-integer binomials.

## B. Biases and signs of summatory functions

**Typical claims:** "#{n ≤ x : property} > x/m for all x ≥ s"; "Σ_{n≤x} f(n) < 0 for all x"; Pólya- or Mertens-type bounds.

**Method:**
1. Express the count through characters: 1[m | a] = (1/m) Σ_j e(ja/m). Each term becomes Σ_{n≤x} (periodic in n) × (multiplicative in n).
2. Split the periodic part into Dirichlet characters. The principal character carries the main term, with coefficient c_q(·)/φ(q) (Ramanujan sums). The other characters give smaller terms.
3. For f(n) = w^Ω(n): Σ_{(n,q)=1} f(n) n^(−s) = ζ(s)^w G(s). Selberg–Delange (Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, Thm II.5.2) gives Σ_{n≤y} = y (log y)^(w−1) (G(1)/Γ(w) + O(1/log y)).
4. With |w| = 1 and w ≠ 1: (log x)^(w−1) = (log x)^(Re w − 1) · e^(i Im(w) log log x). The phase rotates, so a nonzero leading coefficient means infinitely many sign changes.
5. Prove the coefficient is nonzero. For Sun's case: A = G(1)/(φ(q)Γ(w)) · Π_{p^e∥q} w^(e−1)(w − 1)/(1 − w/p). Here 1/Γ(w) ≠ 0 because Γ has no zeros. The one degenerate case, w = −1, makes 1/Γ vanish.
6. Calibrate: compare the exact T₁(x) with A·x(log x)^(w−1) on brute-force data. The ratio should tend to 1, with a 1/log x drift.
7. Predict the first sign change by fitting the observed phase against log log x and extrapolating.
8. Reach it with an exact sublinear counter (`assets/code/multiplicative_count.c`), bisect, and confirm with an exhaustive scan.

**Case study:** Sun's 17 claims, checked to 10¹¹. The m = 3 main term was predicted to change sign near 10^11.7. The first failure turned out to be x = 559,634,345,838, found by three agreeing methods. The theorem settles all 17 moduli, including m = 4 (first failure predicted, roughly, near 10⁹²).

**Note:** fixed-sign claims whose main term is a *real* power of log (for example a pole, or a real ζ(s)^a) can be true. Rotation needs a non-real exponent. Claims that involve oscillation from zeta zeros (Pólya-type) need zero computations and independence assumptions. They are harder: avoid them unless you have that machinery.

## C. Exact limiting profiles from poles

When the Dirichlet series has a factor (1 + a·p^(−s))^(−1) with a > p^(σ₀) (here p = 2 and a ≥ 2), the poles sit on Re s = log₂ a and dominate. Splitting n = 2^k·m with m odd gives, *exactly*:

> W_a(x)/x^(log₂ a) → P(u) with u = frac(log₂ x), and sup |P| = max_j a^(−f_j)·|Σ_{f_m ≤ f_j} d_m − T/(1+a)|,

where f_m = frac(log₂ m), d_m = (−a)^(Ω(m) − ⌊log₂ m⌋) and T = Σ d_m. The profile is a^(−u) times a step function, so its maxima are at the jump points: sort the odd m by f_m and take prefix sums.

This turns "|W_a(x)| < x^(log₂ a) for all large x" into a finite computation. Here the computation showed the claim is very likely *true*, so the target was dropped. Use the same idea whenever a single prime's local factor dominates.

## D. Extremal and combinatorial claims

- Find the exact size of the checked range, then go just past it with exhaustive generation (nauty `geng` for graphs, or custom tree or partition generators).
- Use structured families (stars, paths, brooms, complete multipartite graphs, products) and local search or simulated annealing on the objective. SAT or ILP solvers work well for existence of small objects.
- Many recent counterexample papers in graph theory came from reinforcement learning or local search. Check whether your target's area has been swept already (see conjecture-hunt's sourcing notes).

## E. "For all sufficiently large x" claims

These cannot be refuted by one finite counterexample, but they can be refuted by an asymptotic theorem (as in B), and confirmed or refuted in the limit by an exact profile (as in C). If the user wants an explicit witness for an "all x ≥ s" claim with an explicit s, any x ≥ s that fails is enough. Look for the place where the main term is most negative.

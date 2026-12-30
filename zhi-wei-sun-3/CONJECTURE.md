# Sun's Conjecture 1.1 in "On aⁿ + bn modulo m": a complete residue system among aⁿ − n with n ≤ 2pₘ − 3

## Source

- **Author:** Zhi-Wei Sun (Department of Mathematics, Nanjing University, Nanjing, China)
- **Paper:** *On aⁿ + bn modulo m* (preprint)
- **arXiv:** [1312.1166](https://arxiv.org/abs/1312.1166) [math.NT], version 3, submitted 27 February 2014 (first version 4 December 2013)
- **Location in the paper:** Section 1 (Introduction), Conjecture 1.1, stated right after Theorem 1.1
- **Evidence given by the author:** one example (Remark 1.1): {2ⁿ − n : n = 1, …, 195} already contains a complete residue system modulo 29, and 195 < 2p₂₉ − 3 = 215. No search bound is stated.
- **Later evidence:** Semantic Scholar lists three citing works, all by Sun himself (*Problems on combinatorial properties of primes*, arXiv:1402.6641; *Conjectures on representations involving primes*, arXiv:1211.1588; *Conjectures involving primes and quadratic forms*). None of them settles Conjecture 1.1. A search on 26 December 2026 (Semantic Scholar, arXiv listing, web search, OEIS search) found no later work on it.

## Definitions

For integers a and m > 0:

- **pₘ** is the m-th prime: p₁ = 2, p₂ = 3, p₃ = 5, …
- A set of integers **contains a complete system of residues modulo m** if every class 0, 1, …, m − 1 mod m is the remainder of at least one of its elements.
- The **window** for m is n = 1, 2, …, 2pₘ − 3.
- **Aₘ(a)** = {aⁿ − n : n in the window} and **Bₘ(a)** = {aⁿ + n : n in the window}.

Since aⁿ mod m depends only on a mod m, only a = 0, 1, …, m − 1 matter.

The paper proves (Theorem 1.1) that if b is coprime to m, then {aⁿ + bn : n = 1, …, m²} contains a complete system of residues modulo m. With b = ∓1 this covers aⁿ ∓ n, but with the much longer window n ≤ m².

## The conjecture

> **Conjecture 1.1.** For any integers a and m > 0, the set {aⁿ − n : n = 1, …, 2pₘ − 3} contains a complete system of residues modulo m, where pₘ denotes the m-th prime. We may also replace aⁿ − n by aⁿ + n.

In words: Theorem 1.1 guarantees that every residue class appears among aⁿ − n once n runs up to m². The conjecture claims that a window of length 2pₘ − 3, which is only about 2m·ln m, is always enough, for every a. The second sentence makes the same claim for aⁿ + n.

The window length matters. A sequence of random residues needs about m·ln m terms to hit all m classes (the coupon collector's problem), so 2pₘ − 3 ≈ 2m(ln m + ln ln m − 1) is roughly twice that. The claim is that aⁿ ∓ n never does much worse than a random sequence, for any of the m choices of a.

## In simple terms

Take a clock with m hours. Then:

1. **Walk around it.** At step n, go to the hour aⁿ − n, reduced mod m.
2. **Mark the hours you land on.** Keep walking for 2pₘ − 3 steps.
3. **Ask whether every hour got a mark.**

Sun's theorem says every hour gets a mark if you walk for m² steps. The conjecture says 2pₘ − 3 steps are always enough, whatever the base a.

### Example 1: m = 5, a = 2 (the conjecture holds)

- p₅ = 11, so the window is n = 1, …, 19.
- 2ⁿ − n for n = 1, …, 10 is 1, 2, 5, 12, 27, 58, 121, 248, 503, 1014.
- Mod 5 these are 1, 2, 0, 2, 2, 3, 1, 3, 3, 4.
- The last class, 4, appears at n = 10 ≤ 19. All five classes appear. ✓

### Example 2: m = 29, a = 2 (Sun's example)

- p₂₉ = 109, so the window is n = 1, …, 215.
- The last of the 29 classes of 2ⁿ − n first appears at n = 195 ≤ 215. ✓
- For aⁿ + n with a = 2, all classes appear by n = 181.

### Example 3: a = 0, and the tightest small cases (boundary)

- For a ≡ 0 the set is {−n}, which runs through all classes in exactly m steps, so trivial bases are far from the bound.
- The hard bases are those of large multiplicative order. Over all m < 200 and all a, the largest ratio (step at which the last class appears)/(2pₘ − 3) for aⁿ − n is 322/355 ≈ 0.907, at m = 41, a = 6. Sun's own example, m = 29, a = 2, has 195/215 ≈ 0.907.
- So the window leaves only about 10% to spare in the worst small cases.

### Why one would believe it

The values aⁿ − n mod m look random, and 2pₘ − 3 is about twice the coupon-collector time. For prime m and a primitive root a, each class occurs exactly m − 1 times in every block of m(m − 1) consecutive n, so the walk is evenly spread over long ranges. Sun gave one example and no search bound.

## Status

**False.** Both forms fail. The smallest counterexample to the aⁿ − n form is m = 619, a = 184: the class 336 first appears at n = 9141, after the window ends at 2p₆₁₉ − 3 = 9131. The smallest counterexample to the aⁿ + n form is m = 479, a = 47: the class 90 first appears at n = 6944 > 2p₄₇₉ − 3 = 6811. The proof and the programs are in `SOLUTION.md`.

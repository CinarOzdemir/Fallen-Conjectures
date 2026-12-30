# Sun's Conjecture 1.3: the sign of (−1)^(n−Ω(n)) summed against a Kronecker symbol

## Source

- **Author:** Zhi-Wei Sun (Department of Mathematics, Nanjing University, Nanjing, China)
- **Paper:** *On a pair of zeta functions*, Int. J. Number Theory 12 (2016), no. 8, 2323–2342
- **arXiv:** [1204.6689](https://arxiv.org/abs/1204.6689) [math.NT], version 13, submitted 20 October 2016 (first version April 2012)
- **Location in the paper:** Section 1 (Introduction), Conjecture 1.3 (pages 8–9 of v13), right after Hypothesis 1.2
- **Evidence given by the author:** introduced with "Now we give one more conjecture based on our computation"; the search bound is not stated.
- **Later evidence:** Mossinghoff and Trudgian, *Oscillations in weighted arithmetic sums*, Int. J. Number Theory 17 (2021), §6 ([arXiv:2007.14537](https://arxiv.org/abs/2007.14537)), restate the conjecture and leave it open: they suggest it "could be investigated" through independence properties of zeros of Dirichlet L-functions and say they hope to return to it. They report no computation of S_d. A search on 25 December 2026 (Semantic Scholar citations of both papers, arXiv, web) found no later work on it.

## Definitions

For a real number x ≥ 1 and an integer d ≡ 0 or 1 (mod 4):

- **Ω(n)** is the number of prime factors of n counted with multiplicity, with Ω(1) = 0. For example Ω(12) = Ω(2·2·3) = 3.
- **(−1)^(n−Ω(n))** is +1 when n and Ω(n) have the same parity and −1 otherwise. It equals (−1)^n·λ(n), where λ(n) = (−1)^Ω(n) is the **Liouville function**.
- **(d/n)** is the **Kronecker symbol**: a function of n that is +1, −1 or 0, depends only on n mod |d| for the values of d used here, and satisfies (d/mn) = (d/m)(d/n). For an odd prime p it is the Legendre symbol (d/p). At n = 2 it is 0 if d is even, +1 if d ≡ ±1 (mod 8) and −1 if d ≡ ±3 (mod 8).
- **S_d(x)** = Σ_{n ≤ x} (−1)^(n−Ω(n)) · (d/n) is Sun's **twisted sum**.

Sun's Theorem 1.5 is about the untwisted case only. It shows Σ_{n ≤ x} (−1)^(n−Ω(n)) = o(x). No part of Conjecture 1.3 is proven in the paper.

## The conjecture

> **Conjecture 1.3.** For an integer d ≡ 0, 1 (mod 4) define S_d(x) = Σ_{n≤x} (−1)^(n−Ω(n)) (d/n), where (d/n) denotes the Kronecker symbol. Then
> S₋₄(x) < 0, S₋₇(x) < 0, S₋₈(x) < 0 for all x ≥ 1,
> and S₅(x) > 0 for x ≥ 11, S₋₃(x) > 0 for x ≥ 406759, S₋₁₁(x) > 0 for x ≥ 771862,
> and S₂₄(x) < 0 for x ≥ 90601, and S₂₈(x) < 0 for x ≥ 629819.

In words: for each of these eight discriminants d, the twisted sum keeps one fixed sign forever after an explicit point. It is negative for d = −4, −7, −8, 24, 28 and positive for d = 5, −3, −11.

The claim for d = −8 looks misprinted. Read literally it fails at x = 3 (Example 3). The sum for d = 8 behaves as stated (negative for every x checked), so "S₋₈" is probably a typo for S₈. Both readings are treated in `SOLUTION.md`.

## In simple terms

Take every whole number n from 1 up to x. Then:

1. **Score it by parity.** Count its prime factors with repeats (12 = 2·2·3 has three). Score +1 if that count and n are both even or both odd, and −1 otherwise.
2. **Weight it by a residue pattern.** Multiply the score by a fixed pattern of +1, −1 and 0 that repeats with period |d| (the Kronecker symbol). For d = −4 the pattern is +1 for n ≡ 1 (mod 4), −1 for n ≡ 3 (mod 4), and 0 for even n.
3. **Add up.** S_d(x) is the running total.

The scores look random, so the total wanders like a random walk. The conjecture says each of these eight walks never crosses zero again after Sun's starting point.

### Example 1: d = −4, x = 10 (the conjecture holds)

- n = 1, …, 10 with Ω(n): 0, 1, 1, 2, 1, 2, 1, 3, 2, 2.
- Parity scores (−1)^(n−Ω(n)): −1, −1, +1, +1, +1, +1, +1, −1, −1, +1.
- (−4/n) = 1, 0, −1, 0, 1, 0, −1, 0, 1, 0.
- Products: −1, 0, −1, 0, +1, 0, −1, 0, −1, 0, so the running totals are −1, −1, −2, −2, −1, −1, −2, −2, −3, −3.
- S₋₄(10) = −3 < 0, and every running total is negative. ✓

### Example 2: d = 5, x = 12 (the claim starts at 11)

- (5/n) for n = 1, …, 12: 1, −1, −1, 1, 0, 1, −1, −1, 1, 0, 1, −1.
- Products with the parity scores: −1, +1, −1, +1, 0, +1, −1, +1, −1, 0, +1, +1.
- Running totals: −1, 0, −1, 0, 0, 1, 0, 1, 0, 0, 1, 2.
- S₅(10) = 0 is the last failure, and S₅(11) = 1 > 0, S₅(12) = 2 > 0. ✓ This is why Sun's threshold for d = 5 is 11.

### Example 3: d = −8, x = 3 (the misprinted case)

- (−8/n) = 1, 0, 1 for n = 1, 2, 3, and the parity scores are −1, −1, +1.
- S₋₈(1) = −1, S₋₈(2) = −1, S₋₈(3) = −1 + 0 + 1 = 0, which is not < 0.
- So the d = −8 claim, read literally, is false at x = 3. For d = 8 the third term is −1 instead, since (8/3) = −1, and the total keeps falling: S₈(3) = −2.

### Why one would believe it

Each sum has a built-in drift of size about √x. Under the Riemann hypothesis for the Dirichlet L-function of (d/·), the main term of S_d(x) is −(1 + √2·(d/2))·Π_{p | d}(1 − 1/p)·√x / L(½, (d/·)). With the known positive values of L(½, ·) this has exactly the sign Sun predicts for each d. Around this drift the sum oscillates, through terms coming from the zeros of the L-function. Sun's thresholds are the points after which he saw no crossing: each one is exactly one more than the last failure below it (for example S₋₃(406758) = 0 and S₋₃(x) > 0 for 406759 ≤ x ≤ 10⁷). This is the same pattern as Pólya's conjecture that Σ_{n≤x} λ(n) ≤ 0, which held up to 906 million before failing.

## Status

**False** (disproved 25–26 December 2026; see `SOLUTION.md`). Five of the eight sign claims fail. The smallest counterexample to the d = −3 claim is x = 9,849,494,810, where S₋₃(x) = 0. The claims for d = −11, 24 and 28 fail first at x = 3,349,673, 8,797,853 and 3,120,515, and the printed d = −8 claim fails at x = 3 (probably a misprint for d = 8). The individual claims for d = −4, −7, 8 and 5 hold for all x ≤ 10¹² and remain open; a heuristic based on GRH and LI predicts that they too fail eventually. No earlier resolution was found (Semantic Scholar citations, arXiv and web, checked 25–26 December 2026).

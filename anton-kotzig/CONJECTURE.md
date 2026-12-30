# Kotzig's perfect 1-factorization conjecture: the smallest open case, K₆₄

## Source

- **Author:** Anton Kotzig (Bratislava, Czechoslovakia, in 1963; later Université de Montréal)
- **Paper:** *Hamilton graphs and Hamilton circuits*, in *Theory of Graphs and its Applications* (Proceedings of the Symposium held in Smolenice in June 1963), ed. Miroslav Fiedler
- **Link:** Publishing House of the Czechoslovak Academy of Sciences, Prague, 1964, pp. 63–82 (the conjecture is on p. 80). Current status taken from T. Maciosowski, *Two Perfect One-Factorizations of K₉₂*, [arXiv:2610.20408](https://arxiv.org/abs/2610.20408) [math.CO], version 1, submitted 14 October 2026.
- **Location in the paper:** p. 80, stated as a conjecture.
- **Evidence given so far (by later authors):** two infinite families, K_{p+1} and K_{2p} for every odd prime p, plus a list of sporadic orders found by computer, most of them of the form q + 1 with q a prime power. The smallest orders were settled one at a time: K₅₂ by Wolfe (about 2008) and K₅₆ by Pike ([arXiv:1810.08734](https://arxiv.org/abs/1810.08734), 2018, about 10⁶ CPU-hours). According to arXiv:2610.20408, the orders up to 100 that are still open are 64, 66, 70, 76, 78, 88, 96 and 100. That paper settled 92 and says its method "says nothing about K64". Related recent work: an asymptotic version of the conjecture (Cheng–Sgueglia, [arXiv:2607.09459](https://arxiv.org/abs/2607.09459), 2026), the full census of K₁₆ (Gill–Wanless, [arXiv:1905.07535](https://arxiv.org/abs/1905.07535)), and all perfect 1-factorizations of K₁₈ with a non-trivial automorphism group (Ivanov–Tertitski, [arXiv:2611.01807](https://arxiv.org/abs/2611.01807), 2026).

## Definitions

For an even number 2t ≥ 4:

- **K₂ₜ** is the complete graph on 2t vertices: every pair of vertices is joined by an edge. It has t(2t − 1) edges.
- A **1-factor** (perfect matching) of K₂ₜ is a set of t edges that covers every vertex exactly once.
- A **1-factorization** of K₂ₜ is a partition of all its edges into 2t − 1 disjoint 1-factors. One always exists.
- The union of two disjoint 1-factors is a set of disjoint cycles of even length, alternating between the two factors.
- A 1-factorization is **perfect** if the union of *every* two of its 1-factors is a single cycle through all 2t vertices (a **Hamilton cycle**). For K₆₄ there are 63 factors, so 63·62/2 = 1953 pairs must each give a Hamilton cycle.
- A **starter** in the cyclic group Z_m (m odd) is a set of (m − 1)/2 pairs that partition Z_m ∖ {0}, such that each difference ±d (d = 1, …, (m − 1)/2) occurs in exactly one pair. A starter S gives a 1-factorization of K_{m+1} on the vertices Z_m ∪ {∞}: F₀ = S ∪ {{0, ∞}} and F_g = F₀ + g. It is perfect exactly when F₀ ∪ F_g is a Hamilton cycle for g = 1, …, (m − 1)/2. Such an S is a **perfect starter**.

No part of the statement is proven for K₆₄.

## The conjecture

> **Conjecture (Kotzig, 1963).** For every t ≥ 2, the complete graph K₂ₜ has a perfect 1-factorization.

In words: the edges of every even complete graph can be split into perfect matchings so that any two of them form one big cycle. The case studied here is the smallest open one, 2t = 64.

## In simple terms

Take 64 people at a round-robin tournament with 63 rounds; in each round everybody plays exactly one game. Then:

1. **Schedule the rounds.** Every pair of people meets exactly once over the 63 rounds.
2. **Compare two rounds.** Start with someone, go to their opponent in round A, then to that person's opponent in round B, then to the round-A opponent, and so on.
3. **Ask for one loop.** The schedule is perfect if, for every two rounds, this walk visits all 64 people before returning to the start.

Such perfect schedules are known for many sizes (for example whenever the number of people is a prime plus one, or twice a prime). The conjecture says one exists for every even number of people. Nobody has found one for 64 people.

### Example 1: K₄ (the conjecture holds)

- 2t = 4, vertices 0, 1, 2, 3; three factors {01, 23}, {02, 13}, {03, 12}. This is the only 1-factorization.
- Factors 1 and 2: 0–1 (factor 1), 1–3 (factor 2), 3–2 (factor 1), 2–0 (factor 2). One 4-cycle. The other two pairs give 4-cycles the same way.
- All 3 pairs give Hamilton cycles, so it is perfect. ✓

### Example 2: K₈ from the starter {1,6}, {2,5}, {3,4} in Z₇ (the conjecture holds)

- m = 7; F₀ = {∞0, 16, 25, 34}; F_g = F₀ + g.
- F₁ = {∞1, 20, 36, 45}. Alternating F₀, F₁ from ∞: ∞, 0, 2, 5, 4, 3, 6, 1, back to ∞. That is all 8 vertices.
- F₀ ∪ F₂: ∞, 0, 4, 3, 1, 6, 5, 2. F₀ ∪ F₃: ∞, 0, 6, 1, 5, 2, 4, 3. Each is one 8-cycle.
- By translation, all 21 pairs of factors give Hamilton cycles. ✓

### Example 3: K₁₀ and the cyclic group Z₉ (a boundary case)

- m = 9 is composite. The CP-SAT model in `cpsat_starter.py` proves that **no** perfect starter exists in Z₉ (status INFEASIBLE, 0.1 s).
- K₁₀ still has a perfect 1-factorization, because 10 = 2·5 lies in the K_{2p} family.
- So the most symmetric construction can fail at a particular order even though the conjecture holds there. This is why each new order needs its own search.

### Why one would believe it

Heuristically, perfect 1-factorizations become more plentiful as t grows. If two random 1-factors of K₂ₜ form a Hamilton cycle with probability about √(π/(2t)), the expected number of perfect 1-factorizations still grows very fast. Every order checked so far (all 2t ≤ 62, and 68, 72, …) has one. The difficulty is finding one: for K₅₆, Pike needed about 10⁶ CPU-hours of random search.

## Status

**Open.** No perfect 1-factorization of K₆₄ is known. The attack is logged in `SOLUTION.md`, which proves a partial result: any perfect 1-factorization of K₆₄ has at most 63 automorphisms, so no symmetry assumption reduces the search below 31 Hamiltonicity conditions.

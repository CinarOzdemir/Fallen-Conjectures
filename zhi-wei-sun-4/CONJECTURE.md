# Sun's Conjecture 2.5(ii): a Firoozbakht-type inequality for Proth primes

## Source

- **Author:** Zhi-Wei Sun (Department of Mathematics, Nanjing University, Nanjing, China)
- **Paper:** *Conjectures involving arithmetical sequences*, in: S. Kanemitsu, H. Li and J. Liu (eds.), *Number Theory: Arithmetic in Shangri-La*, Proc. 6th China–Japan Seminar (Shanghai, 2011), World Scientific, Singapore, 2013, pp. 244–258 ([DOI 10.1142/9789814452458_0014](https://doi.org/10.1142/9789814452458_0014))
- **arXiv:** [1208.2683](https://arxiv.org/abs/1208.2683) [math.CO, math.NT], version 9, submitted 31 October 2013 (first version August 2012)
- **Location in the paper:** Section 2, Conjecture 2.5(ii), with Remark 2.5
- **Evidence given by the author:** Remark 2.5: the first inequality was verified for n = 6, …, 4000, the second for n = 51, …, 3500, and the third for n = 34, …, 3200.
- **Later evidence:** the paper has 49 citing works on Semantic Scholar. Kourbatov (*On the distribution of maximal gaps between primes in residue classes*, arXiv:1610.03340; *Predicting maximal gaps in sets of primes*, Mathematics 7 (2019) 400) discusses Sun's neighbouring Conjecture 2.3 (the Firoozbakht analogue for primes in residue classes), not Conjecture 2.5. A search on 26 December 2026 (Semantic Scholar citations, arXiv, web search, the OEIS entry A080076 for Proth primes) found no later work on Conjecture 2.5.

## Definitions

- A **Proth number** is a number k·2ᵐ + 1 with k odd and 0 < k < 2ᵐ (m ≥ 1). The first ones are 3, 5, 9, 13, 17, 25, 33, 41, …
- A **Proth prime** is a Proth number that is prime. **Pr(n)** is the n-th Proth prime: 3, 5, 13, 17, 41, 97, 113, 193, 241, 257, … (OEIS A080076).
- **PR(n)** = Pr(1) + Pr(2) + ⋯ + Pr(n), the sum of the first n Proth primes.
- The **Firoozbakht-type inequality** at n is Pr(n+1) < Pr(n)^(1+1/n), equivalently Pr(n)^(1/n) > Pr(n+1)^(1/(n+1)). It is the analogue for Proth primes of Firoozbakht's conjecture that pₙ^(1/n) decreases for ordinary primes.

No part of the statement is proven in the paper.

## The conjecture

> **Conjecture 2.5(ii).** If Pr(1), …, Pr(n) are the first n Proth primes, then the next Proth prime Pr(n+1) is smaller than Pr(n)^(1+1/n) (i.e., Pr(n)^(1/n) > Pr(n+1)^(1/(n+1))) unless n = 2, 4, 5. If we set PR(n) = Σ_{k=1}^{n} Pr(k), then PR(n) < n·Pr(n)/3 for all n > 50, and the sequence (PR(n+1)^(1/(n+1)) / PR(n)^(1/n))_{n ≥ 34} is strictly increasing with limit 1.

In words, there are three claims: (a) the Firoozbakht-type inequality holds for every n except 2, 4 and 5; (b) the sum of the first n Proth primes is below n·Pr(n)/3 for every n > 50; (c) the ratios of consecutive n-th roots of PR(n) increase from n = 34 on.

The exceptions matter. The inequality fails at n = 2, 4, 5 because the first Proth primes are very spread out (5 → 13, 17 → 41, 41 → 97). Sun's claim is that these are the only failures.

## In simple terms

Take the numbers of the form (odd number) × (power of two) + 1 in which the odd number is smaller than the power of two. Then:

1. **Keep the primes.** These are the Proth primes 3, 5, 13, 17, 41, 97, …
2. **Compare neighbours.** For the n-th one, ask whether the next one is smaller than the n-th one raised to the power 1 + 1/n.
3. **Add them up.** Compare the sum of the first n with n/3 times the n-th one.

Gaps between Proth primes grow, but the allowed jump Pr(n)^(1/n) shrinks only slowly. The conjecture says the gaps never outgrow it after n = 5, and that the running sum stays below n·Pr(n)/3 after n = 50.

### Example 1: n = 3 (claim (a) holds)

- Pr(3) = 13 and Pr(4) = 17.
- 13^(4/3) ≈ 30.57, and 17 < 30.57. ✓

### Example 2: n = 51 (claims (a) and (b) hold)

- Pr(51) = 17921, Pr(52) = 18433, and 17921^(1+1/51) ≈ 21715.1 > 18433. ✓
- PR(51) = 298461, so 3·PR(51) = 895383 < 51·Pr(51) = 913971. ✓

### Example 3: n = 5 (one of Sun's exceptions)

- Pr(5) = 41 and Pr(6) = 97.
- 41^(1.2) ≈ 86.17 < 97, so the inequality fails, as Sun lists.
- The Proth numbers between 41 and 97 are 49 = 3·16 + 1, 57 = 7·8 + 1, 65 = 1·64 + 1 and 81 = 5·16 + 1, and all four are composite, so the gap is long compared with the size of the numbers. Small cases like this are why Sun excluded n = 2, 4, 5.

### Why one would believe it

Proth primes up to x number about c·√x/log x (Sun's Conjecture 2.5(i), c between 3 and 4). With that density the allowed gap √x·log²x/c is about (log x)/2 times the average gap, so the inequality looks safe, just as Firoozbakht's conjecture looks safe for ordinary primes. Sun checked n ≤ 4000 for the inequality (Proth primes up to Pr(4001) = 653,393,921) and n ≤ 3500 for the sum.

## Status

**False.** Claim (a) fails at n = 9831: Pr(9831) = 4,374,528,001 and Pr(9832) = 4,385,538,049 > Pr(9831)^(1+1/9831) ≈ 4,384,417,142.8. Up to 2⁵⁴ it also fails at n = 18298, 18727, 39078, 254387, 3296543, 6067977 and 6205514. Claim (b) fails first at n = 9716, and at 2,156,748 values of n below 2⁵⁴. Claim (c) holds for all Proth primes below 2⁵⁴ and remains open. The proof and the programs are in `SOLUTION.md`.

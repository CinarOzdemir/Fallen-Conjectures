# Humphries–Shekatkar–Wong's question: do the mod 5 Liouville sums L(x;5,1,3), L(x;5,2,4), L(x;5,3,4) eventually change sign?

## Source

- **Authors:** Peter Humphries (Department of Mathematics, University College London, London, UK), Snehal M. Shekatkar (Centre for Modeling and Simulation, S.P. Pune University, Pune, India), Tian An Wong (Smith College, Northampton, MA, USA)
- **Paper:** *Biases in prime factorizations and Liouville functions for arithmetic progressions*, J. Théor. Nombres Bordeaux 31 (2019), no. 1, 1–25
- **arXiv:** [1704.07979](https://arxiv.org/abs/1704.07979) [math.NT], version 2, submitted 13 August 2019 (first version 26 April 2017)
- **Location in the paper:** Section 1.2 (Prime factorizations), the paragraph between Theorem 1.3 and Theorem 1.4, about Figure 2 ("Combinations of L(x; 5, ·, ·)")
- **Evidence given by the authors:** plots of the six sums L(x;5,a,b) for x up to about 10⁷ (Figure 2); the three sums in question "remain positive up to x ≈ 10⁷".
- **Later work:** the paper is cited by Martin–Mossinghoff–Trudgian, *Fake Mu's* (arXiv:2112.05227), the annotated bibliography for comparative prime number theory (arXiv:2309.08729, entry [319]), Saraeb, *Unimodular fake Möbius functions* (arXiv:2512.18936), and two 2026 papers on "ℓ-generalized" prime-factor counting functions. None of them computes these mod 5 sums or answers the question (checked 26 December 2026: Semantic Scholar citations, arXiv, web search).

## Definitions

For an integer n ≥ 1 and a set S of residue classes mod 5:

- **Ω(n; 5, S)** is the number of prime factors of n, counted with multiplicity, that lie in one of the classes of S mod 5. For example 147775662 = 2·3²·17·79·6113 has the factors 3, 3 and 6113 ≡ 3 (mod 5) in S = {1, 3}, so Ω(147775662; 5, {1,3}) = 3.
- **λ(n; 5, S)** = (−1)^Ω(n;5,S). It is completely multiplicative, with λ(p) = −1 for primes p whose residue mod 5 is in S and λ(p) = +1 for the other primes. The paper writes λ(n; 5, a, b) for S = {a, b}.
- **L(x; 5, S)** = Σ_{n ≤ x} λ(n; 5, S) is its **summatory function**.
- A set S = {a, b} of two classes prime to 5 is **character-like** if λ(n; 5, S) agrees with the Legendre symbol (n/5) on n prime to 5; that is S = {2, 3}. Its **complement** is S = {1, 4}.

For q = 5 and r = φ(5)/2 = 2 classes prime to 5 there are six choices of S. The paper's Theorem 1.3 describes the character-like case and its complement, and Theorem 1.4 shows L(x; 5, a, b) = o(x) for the other four. No sign statement for those four is proven.

## The conjecture

> "For example, with modulus 5 we observe as in Figure 2, that except for the character-like function and its complement, the partial sums tend to fluctuate with a positive bias, except for λ(n; 5, 1, 2), which already changes sign for small x. The remaining three remain positive up to x ≈ 10⁷, which leads us to ask whether they eventually change sign."

The three remaining functions are λ(n; 5, 1, 3), λ(n; 5, 2, 4) and λ(n; 5, 3, 4). The question is whether each of L(x; 5, 1, 3), L(x; 5, 2, 4), L(x; 5, 3, 4) takes a value ≤ 0 (in particular < 0) at some x beyond the small range, the analogue of Pólya's question for Σ λ(n).

In words: four of the six mod 5 sums look positively biased, one of them visibly crosses zero, and the authors ask whether the other three ever do.

The word "positive" is meant loosely for small x: L(x; 5, 2, 4) is 0 at x = 2, 10, 30 and −2 at x = 112 (`small_check.py`). Its last value ≤ 0 is at x = 452. L(x; 5, 1, 3) and L(x; 5, 3, 4) are ≥ 1 for every x ≤ 10⁷. The question is about large x.

## In simple terms

Take every whole number n from 1 up to x. Then:

1. **Sort its prime factors by remainder.** Divide each prime factor of n by 5 and look at the remainder (1, 2, 3 or 4, or 0 for the prime 5). Repeated factors count each time.
2. **Score it.** Fix two remainders, say 1 and 3. Score n as +1 if it has an even number of prime factors with those remainders, and −1 if odd.
3. **Add up.** L(x) is the running total of the scores.

For the classical Liouville function (all remainders chosen) the running total is negative almost all the time, and Pólya asked whether it is always ≤ 0. Here the authors saw three of these totals stay positive up to ten million and asked whether they ever drop to zero or below.

### Example 1: S = {1, 3}, x = 12 (stays positive)

- Primes with remainder 1 or 3 mod 5: 3, 11, 13, ... The scores of n = 1, …, 12 are +1, +1, −1, +1, +1, −1, +1, +1, +1, +1, −1, −1 (for example 6 = 2·3 has one such factor, 9 = 3·3 has two).
- Running totals: 1, 2, 1, 2, 3, 2, 3, 4, 5, 6, 5, 4. All positive. ✓
- L(100; 5, 1, 3) = 12, L(10⁵; 5, 1, 3) = 162, L(10⁷; 5, 1, 3) = 1794.

### Example 2: S = {3, 4}, x = 10⁵ (stays positive)

- L(10; 5, 3, 4) = 6, L(10⁴; 5, 3, 4) = 112, L(10⁵; 5, 3, 4) = 282, L(10⁷; 5, 3, 4) = 2270, and the minimum over 1 ≤ x ≤ 10⁷ is 1 (at x = 1 and x = 3).

### Example 3: S = {1, 2} (the one that crosses early)

- Scores of n = 1, …, 11: +1, −1, +1, +1, +1, −1, −1, −1, +1, −1, −1, so the running totals are 1, 0, 1, 2, 3, 2, 1, 0, 1, 0, −1: zero at x = 2, 8, 10 and negative at x = 11.
- L(1000; 5, 1, 2) = −8 and the minimum over x ≤ 10⁵ is −118 at x = 85896. This sum keeps crossing zero; it is why the authors single it out.

### Why one would believe it

All four sums have a positive drift of size about √x/√(log x), caused by the squares in the Euler product, much as Σ λ(n) has a negative drift of size √x. Around the drift the sums oscillate because of the zeros of the Dirichlet L-function of the complex characters mod 5. Whether the oscillation can beat the drift is exactly what decides Pólya-type questions, and before computation it was not clear for any of the three.

## Status

**Partially resolved.** L(x; 5, 1, 3) does change sign: it is ≥ 1 for all x < 147,775,662, equals 0 at x = 147,775,662 and is −1 at x = 147,775,663; it stays ≤ 0 on a stretch reaching L = −359 at x = 348,980,255. For L(x; 5, 2, 4) and L(x; 5, 3, 4) no sign change occurs for 452 < x ≤ 10¹⁰ (respectively 1 ≤ x ≤ 10¹⁰), and a main-term analysis indicates that none ever occurs; that part remains open. The argument and the programs are in `SOLUTION.md`.

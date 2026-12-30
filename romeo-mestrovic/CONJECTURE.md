# Meštrović's Conjectures 11 and 12: power sums S_{n−1}(n), S_n(n), S_{n−2}(n) modulo n³, n⁴, n⁵ and Wolstenholme primes

## Source

- **Author:** Romeo Meštrović (Maritime Faculty, University of Montenegro, Kotor, Montenegro)
- **Paper:** *On a Congruence Modulo n³ Involving Two Consecutive Sums of Powers*, Journal of Integer Sequences 17 (2014), Article 14.8.4 (received 25 July 2013, published 5 August 2014)
- **arXiv:** [1211.4570](https://arxiv.org/abs/1211.4570) [math.NT], version 1, submitted 17 November 2012, title *A congruence modulo n³ involving two consecutive sums of powers and its applications* (there the two conjectures are numbered 2.9 and 2.10). Journal PDF: [cs.uwaterloo.ca/journals/JIS/VOL17/Mestrovic/mes4.pdf](https://cs.uwaterloo.ca/journals/JIS/VOL17/Mestrovic/mes4.pdf)
- **Location in the paper:** Section 2.2 ("The congruence (3) holds modulo n⁴ for a prime n ≥ 5"), Conjectures 11 and 12 (page 7 of the journal version). The same section has Conjectures 13, 15 and 16 on related congruences.
- **Evidence given by the author:** Conjecture 12 is stated "in view of the above congruence, and our computation via Mathematica 8 up to n = 20000". No range is given for Conjecture 11.
- **Later work:** Semantic Scholar lists one citing paper (Grau–Oller-Marcén, *Generalizations of Carmichael numbers I*, arXiv:1305.1867), which does not treat these conjectures. Web and arXiv searches (26 December 2026) found no proof, counterexample or further computation.

## Definitions

For integers k ≥ 1 and n ≥ 2:

- **S_k(n)** = 1^k + 2^k + … + (n−1)^k is the **power sum** (the paper's notation; the last term is (n−1)^k, not n^k).
- **B_j** are the **Bernoulli numbers**, defined by x/(eˣ − 1) = Σ B_j x^j/j!, so B₀ = 1, B₁ = −1/2, B₂ = 1/6, B₄ = −1/30, and B_j = 0 for odd j ≥ 3. A congruence between rational numbers modulo n^r means that the difference, written in lowest terms, has numerator divisible by n^r and denominator coprime to n.
- A prime p ≥ 5 is a **Wolstenholme prime** if p divides the numerator of B_{p−3}. The only known ones are 16843 and 2124679, and they are the only ones below 10⁹ (McIntosh–Roettger 2007).

The paper proves (its congruence (19)) that for every prime p ≥ 5, S_{p−2}(p) ≡ (p−2)p²B_{p−3}/2 (mod p⁴). Hence a prime p ≥ 5 satisfies p³ | S_{p−2}(p) exactly when it is a Wolstenholme prime. It also proves S_{p−1}(p) ≡ pB_{p−1} (mod p³) and S_p(p) ≡ p³B_{p−1}/2 (mod p⁴) for primes p ≥ 5 (Remark 10 notes that these also hold for "numerous odd composite" n).

## The conjecture

> **Conjecture 11.** Each of the congruences
> S_n(n) ≡ (n³/2)·B_{n−1} (mod n⁵),  S_{n−1}(n) ≡ n·B_{n−1} (mod n⁴)
> is satisfied for none integer n ≥ 2.
>
> **Conjecture 12.** A positive integer n ≥ 2 is a Wolstenholme prime if and only if S_{n−2}(n) ≡ 0 (mod n³).

In words: Conjecture 11 says that the two congruences the paper proves for primes (modulo p⁴ and p³) never hold one power of n higher, for any n. Conjecture 12 says that the divisibility n³ | S_{n−2}(n), which for primes is exactly the Wolstenholme condition, never happens for composite n, so it characterises Wolstenholme primes among all integers.

The hypothesis "n is prime" is what Conjecture 12 is about. The prime case is proved in the paper. The new content is the claim that no composite n satisfies n³ | S_{n−2}(n). The author checked this for n ≤ 20000.

## In simple terms

Take a whole number n. Then:

1. **Add powers.** Raise each of 1, 2, …, n−1 to the power n−2 and add them up.
2. **Divide.** Ask whether the total is divisible by n·n·n.
3. **Compare with primes.** For a prime n this happens only for the two rare Wolstenholme primes known (16843 and 2124679).

The conjecture says that no non-prime n ever passes the test.

### Example 1: n = 7 (the conjecture holds)

- S₅(7) = 1 + 32 + 243 + 1024 + 3125 + 7776 = 12201 = 3·7²·83.
- 7² divides it, as the paper's congruence (19) predicts for every prime, but 7³ = 343 does not.
- 7 is not a Wolstenholme prime, and indeed 7³ ∤ S₅(7). ✓

### Example 2: n = 25 (composite; the conjecture holds)

- S₂₃(25) = 87738144926408413354676487390000 = 2⁴·3·5⁴·73·21031·598127·3184864809521713.
- 25³ = 5⁶ does not divide it (only 5⁴ does), so the composite number 25 fails the test, as Conjecture 12 requires. ✓

### Example 3: n = 16843 (the boundary case: a Wolstenholme prime)

- A direct computation of S_{16841}(16843) modulo 16843⁴ gives 43275561713022099, which is divisible by 16843³ but not by 16843⁴.
- So n³ | S_{n−2}(n) holds here, as it must for a Wolstenholme prime. This is the only n ≤ 20000 that passes the test, which is the evidence behind Conjecture 12.

### Why one would believe it

For a prime p, p³ | S_{p−2}(p) needs the rare event p | B_{p−3}, which happens with "probability" about 1/p. A composite n needs a similar rare event at every prime factor at once, so solutions look very unlikely, and none exist below 20000. Conjecture 11 is believed for the same kind of reason: one more power of n would need an extra coincidence.

## Status

**False.** Both conjectures fail. Conjecture 11 fails at n = 5 (first congruence) and at the Wolstenholme primes n = 16843 and n = 2124679 (second congruence). Conjecture 12 fails at the composite numbers n = 246,407,261 = 157·1569473 and n = 409,407,431 = 59·1559·4451, where n³ divides S_{n−2}(n); 246,407,261 is the smallest composite such n (computer-assisted, given a Bernoulli-number criterion proved by hand), and a third is 564,458,189 = 5309·106321. Disproved 26 December 2026; no earlier resolution found (Semantic Scholar, arXiv, web, checked the same day). The proof and the programs are in `SOLUTION.md`.

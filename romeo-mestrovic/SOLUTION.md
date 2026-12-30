# Disproof of Meštrović's Conjectures 11 and 12

The statement and definitions are in `CONJECTURE.md`. Short version: with S_k(n) = 1^k + … + (n−1)^k and B_j the Bernoulli numbers, Conjecture 11 claims that neither S_n(n) ≡ (n³/2)B_{n−1} (mod n⁵) nor S_{n−1}(n) ≡ nB_{n−1} (mod n⁴) holds for any n ≥ 2. Conjecture 12 claims that n³ | S_{n−2}(n) holds exactly when n is a Wolstenholme prime (a prime p with p | B_{p−3}).

## Result

**Theorem.**
1. The first congruence of Conjecture 11 holds for n = 5, and in fact for every prime n ≥ 5.
2. The second congruence of Conjecture 11 holds for every Wolstenholme prime, in particular for n = 16843 and n = 2124679.
3. The composite numbers n = 246,407,261 = 157·1569473, n = 409,407,431 = 59·1559·4451 and n = 564,458,189 = 5309·106321 satisfy n³ | S_{n−2}(n). So Conjecture 12 is false. They also satisfy the second congruence of Conjecture 11 (Lemma 2).
4. n = 246,407,261 is the smallest composite n with n³ | S_{n−2}(n) (computer-assisted, see Step 4).

This contradicts both conjectures. Each part is a counterexample to an "is satisfied for none n" or "if and only if" claim.

| part of the statement | how it is settled |
|---|---|
| Conj. 11, first congruence | Faulhaber's formula (Step 2), checked at n = 5 by hand and for all n ≤ 200 by `conj11_check.py` |
| Conj. 11, second congruence, n = 16843 | Lemma 2 plus 16843 \| B_16840; checked exactly (sympy B_16842, power sum mod n⁴) |
| Conj. 11, second congruence, n = 2124679 | Lemma 2 plus 2124679 \| B_2124676 (McIntosh–Roettger); p³ \| S_{p−2}(p) recomputed directly |
| Conj. 12 at three composite n | Lemma 1 plus Kummer's congruence (by hand from computed Bernoulli numbers); confirmed by two independent programs straight from the definition |
| smallest composite counterexample to Conj. 12 | Lemma 1 plus three exhaustive searches (Step 4) |

| quantity | n = 246,407,261 | n = 409,407,431 | n = 564,458,189 |
|---|---|---|---|
| factorisation | 157·1569473 | 59·1559·4451 | 5309·106321 |
| (n−3) mod (p−1) for each p \| n | 110, 154 | 44, 862, 2978 | 158, 5306 |
| v_p(S_{n−2}(n)) for each p \| n | 3, ≥ 3 | 3, 3, 3 | 3, ≥ 3 |
| Conjecture 12 says | n³ ∤ S_{n−2}(n) | n³ ∤ S_{n−2}(n) | n³ ∤ S_{n−2}(n) |

## Proof (by hand)

**Step 1: tools.**
- *Faulhaber's formula* (the paper's (1)): S_k(n) = Σ_{m=1}^{k+1} C(k, m−1)·B_{k+1−m}·n^m/m. Odd-index Bernoulli numbers B_j with j ≥ 3 are 0.
- *Von Staudt–Clausen:* the denominator of B_j (j ≥ 2 even) is the product of the primes p with (p−1) | j. It is squarefree.
- *Kummer's congruence:* for a prime p ≥ 5 and even j, j′ not divisible by p−1 with j ≡ j′ (mod p−1), B_j/j ≡ B_{j′}/j′ (mod p). So if p ∤ j·j′, then p | B_j ⇔ p | B_{j′}, that is, ⇔ (p, j mod (p−1)) is an *irregular pair*.

**Step 2: Conjecture 11.**
- First congruence, n = p prime ≥ 5, k = p odd. The terms of Faulhaber's formula with m odd have k+1−m odd and ≥ 3 (or m = k, k+1 with huge powers of p), so only even m count. m = 2 gives (p/2)·B_{p−1}·p² = p³B_{p−1}/2. For even m ≥ 4, v_p(C(p, m−1)·B_{p+1−m}·p^m/m) ≥ 1 + m − v_p(m) ≥ 5, since B_{p+1−m} is p-integral for 4 ≤ m ≤ p−1. So S_p(p) ≡ p³B_{p−1}/2 (mod p⁵).
- By hand at n = 5: S₅(5) = 1 + 32 + 243 + 1024 = 1300 and 5³B₄/2 = −25/12, so S₅(5) − 5³B₄/2 = 15625/12 = 5⁶/12 ≡ 0 (mod 5⁵).
- **Lemma 2.** Let n be odd with gcd(n, 30) = 1. Then S_{n−1}(n) ≡ nB_{n−1} (mod n⁴) ⇔ v_p(B_{n−3}) ≥ v_p(n) for every prime p | n.
  Proof: k = n−1 is even. In Faulhaber's formula, m = 1 gives nB_{n−1}, and m = 2 and the even m ≥ 4 give odd-index Bernoulli numbers, which are 0 (apart from the B₁ and B₀ terms at m = k, k+1, whose powers of n are huge). m = 3 gives (n−1)(n−2)/6·B_{n−3}·n³. For odd m ≥ 5 and p^a ∥ n with p ≥ 7, the valuation is ≥ am − 1 − v_p(m) ≥ 4a. Since p ∤ 6(n−1)(n−2), the difference is ≡ 0 mod p^{4a} exactly when v_p(B_{n−3}) ≥ a. ∎
- For n = p a prime ≥ 7 this reads: S_{p−1}(p) ≡ pB_{p−1} (mod p⁴) ⇔ p | B_{p−3} ⇔ p is a Wolstenholme prime. So 16843 and 2124679 violate the second claim.

**Step 3: Conjecture 12.**
- **Lemma 1.** For n ≥ 5: n³ | S_{n−2}(n) ⇔ n is odd, 3 ∤ n, and v_p(B_{n−3}) ≥ v_p(n) for every prime p | n.
  - *n odd, p ≥ 5, p^a ∥ n.* k = n−2 is odd. The m = 1 term B_k·n and the odd-m terms vanish. m = 2 gives (n−2)/2·B_{n−3}·n², with v_p((n−2)/2) = 0. For even m ≥ 4, v_p ≥ am − 1 − v_p(m) ≥ 3a. So v_p(S) ≥ 3a ⇔ 2a + v_p(B_{n−3}) ≥ 3a. If (p−1) | (n−3), then v_p(B_{n−3}) = −1 and the m = 2 term has valuation 2a−1 < 3a.
  - *3 | n.* (3−1) | (n−3), so v₃(m = 2 term) = 2a − 1, and every other term has valuation > 2a−1. So 3³ᵃ ∤ S.
  - *n even, 2^a ∥ n.* k = n−2 is even. The m = 1 term B_{n−2}·n has 2-adic valuation a − 1, and all other terms have valuation > a − 1 (m = 2 vanishes, m = 3 has valuation ≥ 3a − 1, and m ≥ 4 has valuation ≥ am − 1 − v₂(m) > a − 1). So 2³ᵃ ∤ S. ∎
- Lemma 1 agrees with exact computation for every odd n < 700 (`check_criterion.py`: 474 prime-factor tests, 0 mismatches). It also reproduces the author's search: the only n ≤ 20000 with n³ | S_{n−2}(n) is 16843 (`direct_scan.c`).
- **n = 246,407,261 = 157·1569473.** n − 3 = 157·1569472 + 154, so (n−3) mod 1569472 = 154. Also (n−3) mod 156 = 110. The prime 1569473 divides the numerator of B₁₅₄ (a 152-digit number), and 157 divides the numerator of B₁₁₀ ((157, 110) is a classical irregular pair). Neither prime divides the corresponding index, and neither p−1 divides n−3. By Kummer, v_p(B_{n−3}) ≥ 1 for both primes. Also n is odd and 3 ∤ n. By Lemma 1, n³ | S_{n−2}(n). The same argument for 409,407,431 = 59·1559·4451 uses the irregular pairs (59, 44), (1559, 862) and (4451, 2978).

**Step 4: smallest composite counterexample (computer-assisted).** Let n ≤ 246,407,261 be composite with n³ | S_{n−2}(n). By Lemma 1, every prime factor of n is an irregular prime ≥ 37 (5 and 7 … 31 are regular). Let p be the largest prime factor.
- *n squarefree, p ≤ 20000.* `search_sqfree.c` tests every product of 2 or 3 distinct irregular primes ≤ 20000, and every product of 4 that is ≤ 10¹⁴. Products of 5 such primes are ≥ 37·59·67·101·103 > 1.5·10⁹. The only hit is 409,407,431.
- *n squarefree, p > 20000.* Then m = n/p < 12320 < p, so (n−3) mod (p−1) = m − 3 and the condition at p is p | B_{m−3}. `large_prime_search.py` runs through all 617 squarefree products m ≤ 12320 of irregular primes. For each one it finds every prime p < 6.7·10⁶ (≥ n/37) dividing the numerator of B_{m−3}, and then tests the conditions at the primes of m. Result: exactly two hits, 246,407,261 (m = 157) and 564,458,189 (m = 5309), the second one above the bound (`large_prime_search_output.txt`).
- *q² | n.* Then v_q(B_{n−3}) ≥ 2, and n − 3 ≡ −3 (mod q). By Kummer's congruence modulo q², this is a condition on n mod q(q−1). `nonsqfree_check.py` tests it for all irregular q ≤ 15700 (q² ≤ n). Only q = 6263 has an admissible class, and it forces n/q² ≡ 3289 (mod 6262), so n ≥ 6263²·3289 > 10¹¹.

**Conclusion.** Conjecture 11 fails at n = 5 (first congruence) and at n = 16843 and 2124679 (second). Conjecture 12 fails at three composite n, the smallest being 246,407,261. ∎

## What the argument also gives

Lemma 1 turns Conjecture 12 into a statement about irregular pairs: a squarefree n = p₁⋯p_r (all p_i ≥ 37) is a counterexample exactly when every (p_i, (n−3) mod (p_i−1)) is an irregular pair. For each prime this is a congruence condition on n mod (p_i−1), satisfied with "probability" about 1/p_i. So counterexamples should be infinite in number but sparse: Σ 1/(pq) over pairs of primes diverges like (log log x)². Lemma 2 shows that every such n with gcd(n, 30) = 1 is also a counterexample to the second half of Conjecture 11.

Similar analysis of the related Conjectures 13, 15 and 16 (same paper):
- **Conjecture 15** (n ≡ 3 (mod 4): n³ | S_{(n−1)/2}(n) ⇔ n is a prime with n | B_{(n−3)/2}). The analogue of Lemma 1 holds with B_{(n−3)/2}. But for n = pm the index mod (p−1) is (m−3)/2 + (p−1)/2, which depends on p, so there is no structure to exploit. `search_sqfree.c` (mode 15) found no composite with all prime factors ≤ 20000. It stays **open**.
- **Conjectures 13 and 16** need p² | B_j with j in a class fixed modulo p, a coincidence of "probability" 1/p at each prime factor. Not attacked; they stay **open**.
- **Conjecture 19** held for all even n ≤ 200 and k < 40 (`conj19_check.py`); not pursued.

## How the solution was found

1. **Choosing the target.**
   - My brief was congruence conjectures that might fail at special primes (Wolstenholme, Wieferich, irregular). Congruences of the form "A ≡ B (mod p^r)" for all primes rarely fail there, but "none n", "if and only if" and exact-valuation claims can. Searching arXiv for "Wolstenholme prime" together with "conjecture" led to this paper.
   - The paper is refereed (J. Integer Seq. 2014), cited once, and checked by its author only up to n = 20000.
   - Conjecture 12 was attractive because, through Faulhaber's formula, it reduces to divisibility of one Bernoulli number at each prime factor. That condition depends only on n mod (p−1), so composite solutions can be built from irregular pairs.
2. **Computer experiments.**
   - `direct_scan.c` reproduced the paper: 16843 is the only n ≤ 20000 with n³ | S_{n−2}(n), and 3737 is the only composite n < 16000 with n ≡ 1 (mod 4) and n² | S_{(n−1)/2}(n) (the paper's remark).
   - While checking Conjecture 11 numerically (`conj11_check.py`), I found that its first congruence holds at every prime ≥ 5 (and at composites such as 25, 49, 65). Faulhaber's formula explains this in two lines. The second congruence holds at no n ≤ 200, but Lemma 2 shows that it holds at every Wolstenholme prime, which contradicts the paper's own Conjecture 12.
3. **Reasoning.**
   - Lemma 1 and Kummer gave the irregular-pair criterion. With the irregular pairs up to 20000 computed by `irr_pairs.c`, the search over products of 2 to 4 irregular primes found 409,407,431 = 59·1559·4451 in 8 seconds (table up to 8000).
   - The "one large prime" family, where p | B_{m−3} for a small cofactor m, then gave the smaller 246,407,261 = 157·1569473 and also 564,458,189 = 5309·106321.
4. **Independent verification.**
   - `direct_verify.c` computes S_{n−2}(n) = Σ_{i<n} i^{n−2} straight from the definition, modulo p⁴ (or p³ when p⁴ ≥ 2⁶²), for each prime factor p. It uses no Bernoulli numbers and no lemma. It gives v_p = 3 for 157, 59, 1559, 4451 and 5309, and v_p ≥ 3 for 1569473 and 106321.
   - `verify_decomp.py` (Python) uses a different reduction, the binomial expansion of (jp + r)^k over the blocks of length p, which needs only p modular powers per prime. All seven primes pass p³ | S.
   - Kummer's step was checked with exact Bernoulli numbers from sympy: each p divides the numerator of B_{(n−3) mod (p−1)} and not its denominator. The irregular-pair table agrees with sympy for every p < 400.
   - Conjecture 11 at 16843: S_{16842}(16843) mod 16843⁴ = 55953523720796138 equals 16843·B₁₆₈₄₂ mod 16843⁴ (exact sympy B₁₆₈₄₂). The difference is 13824·16843⁴ mod 16843⁵, so the congruence holds mod n⁴ and fails mod n⁵, as Lemma 2 predicts. At 2124679 I recomputed S_{p−2}(p) ≡ 0 (mod p³) directly.

A plain search over n would never reach 2.46·10⁸: each n costs O(n), and the author's search to 20000 already used Mathematica. The Bernoulli criterion reduced the search to irregular-pair bookkeeping and gave a proof of minimality.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `irr_pairs.c` | C (OpenMP, 4 threads) | irregular pairs (p, k) for 5 ≤ p ≤ P, from Σ r^k mod p² ≡ pB_k | `gcc -O3 -fopenmp irr_pairs.c -o irr_pairs && ./irr_pairs 20000 > irregular_pairs_20000.txt` | 900 irregular primes ≤ 20000; P = 8000 took 19.6 s, P = 20000 not timed |
| `irregular_pairs_20000.txt` | data | output of `irr_pairs.c` (each line: p, then its irregular indices) | — | 2260 lines |
| `search_sqfree.c` | C | Lemma-1 (mode 12) / Conj. 15 (mode 15) search over products of 2–4 irregular primes ≤ 20000 | `gcc -O3 search_sqfree.c -o search_sqfree && ./search_sqfree irregular_pairs_20000.txt 12 1e14` | mode 12: only 409407431 (1 min 43 s); mode 15: none (52 s); outputs in `search_sqfree_mode*_output.txt` |
| `large_prime_search.py` | Python + sympy | one-large-prime family: p \| B_{m−3}, all squarefree m ≤ MMAX made of irregular primes | `python large_prime_search.py 6700000 12320` | hits 246407261 and 564458189 only; about 25 min (not timed exactly); `large_prime_search_output.txt` |
| `nonsqfree_check.py` | Python | non-squarefree case: classes with q² \| B_{n−3}, q ≤ 15700 | `python nonsqfree_check.py 15700` | only q = 6263 (forces n > 10¹¹) |
| `direct_verify.c` | C (OpenMP, Montgomery) | Σ_{i<n} i^k mod p^e straight from the definition | `gcc -O3 -fopenmp direct_verify.c -o direct_verify && ./direct_verify 246407261 246407259 157 1569473` | all three counterexamples confirmed; 26.7 s, 59.0 s, 55.1 s; output in `direct_verify_output.txt` |
| `verify_decomp.py` | Python | p³ \| S_{n−2}(n) through the block expansion (no Bernoulli numbers) | `python verify_decomp.py 246407261 12` | all 7 primes divisible; 48 s for 246407261 |
| `direct_scan.c` | C (OpenMP) | every n ≤ N from the definition (Conj. 12, 13, 15, 16 and the paper's 3737 remark) | `gcc -O3 -fopenmp direct_scan.c -o direct_scan && ./direct_scan 20000` | hits 3737 (remark) and 16843 only; 34.5 s; `direct_scan_20000.txt` |
| `check_criterion.py` | Python + sympy | Lemma 1 against exact valuations for odd n < 700 | `python check_criterion.py` | 474 tests, 0 mismatches |
| `conj11_check.py` | Python + sympy | Conjecture 11 for n ≤ 200, at 16843 (exact B₁₆₈₄₂) and p³ \| S_{p−2}(p) at 2124679 | `python conj11_check.py` | see `conj11_check_output.txt`; 2.7 s (16843), 14.5 s (2124679) |
| `conj19_check.py` | Python | side check of Conjecture 19 | `python conj19_check.py` | 0 failures |

The Python scripts need sympy. Compiled programs are not included; the compile lines are above.

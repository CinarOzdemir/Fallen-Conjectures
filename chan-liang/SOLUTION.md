# Disproof of Chung's Conjecture 5.2

The statement and definitions are in `CONJECTURE.md`. Short version: for odd n > 2 that is not a prime power, the conjecture claims gcd B₁(n) = n·p, where B₁(n) = { C(n,k) : b(n) < k < p^e, gcd(n,k) = 1 }.

## Result

**n = 3¹⁴ + 6 = 4,782,975 = 3 · 5² · 63773 is a counterexample.**

| quantity | value |
|---|---|
| largest prime power ≤ n | p^e = 3¹⁴ + 2 = 4,782,971 (a prime), so p = 4,782,971 |
| b(n) | 4 |
| number of entries in B₁(n) | 2,550,874 |
| gcd B₁(n) | 3² · 5² · 63773 · 4782971 |
| n · p (conjectured value) | 3 · 5² · 63773 · 4782971 |
| gcd B₁(n) / (n · p) | **3** |

It is also the **smallest** counterexample: an exhaustive search over all 44,237,166 odd non-prime-powers n ≤ 10⁸ found exactly one failure, this n.

## Proof (by hand)

**Step 1: p^e and b(n).**
- 3¹⁴ + 2 = 4,782,971 is prime.
- The numbers between it and n are not prime powers:
  - 4,782,972 = 2² · 3 · 398581
  - 4,782,973 = 13 · 97 · 3793
  - 4,782,974 = 2 · 7 · 341641
  - n = 3 · 5² · 63773
- So p^e = p = 4,782,971, b(n) = 4, and the band is 4 < k < 4,782,971. Note that p ≠ 3.

**Step 2: one free factor of 3.**
- C(n,k) = (n/k) · C(n−1, k−1).
- n has exactly one factor of 3, and k coprime to n has none.
- So v₃(C(n,k)) = 1 + v₃(C(n−1, k−1)), where v₃ counts factors of 3.

**Step 3: Lucas's theorem.**
- C(n−1, k−1) is not divisible by 3 exactly when every base-3 digit of k−1 is at most the corresponding digit of n−1.
- In base 3, n − 1 = 3¹⁴ + 3 + 2 = `100000000000012`. That allows only 2 · 2 · 3 = 12 values of k − 1.
- The corresponding values of k are 1, 2, 3, 4, 5, 6 and 3¹⁴+1, …, 3¹⁴+6.

**Step 4: none of the 12 is allowed.**
- k = 1, 2, 3, 4 are ≤ b(n) = 4, so they are outside the band.
- k = 5 shares the factor 5 with n.
- k = 6 shares the factor 3 with n.
- k = 3¹⁴ + 1 = 4,782,970 = 2 · 5 · 29 · 16493 shares the factor 5 with n.
- k = 3¹⁴ + 2, …, 3¹⁴ + 6 are ≥ p^e, so they are outside the band.

**Conclusion.** For every C(n,k) in B₁(n), 3 divides C(n−1, k−1), so 9 divides C(n,k). Hence 9 divides gcd B₁(n). But v₃(n·p) = 1 because p ≠ 3. So gcd B₁(n) ≠ n·p. ∎

(The computer check below shows that the remaining primes behave as the conjecture predicts, so the gcd is exactly 3·n·p.)

## An infinite-looking family

The same argument works for any n = 3^A + 3^C + 3 with A > C ≥ 1, provided all three of these hold:

1. P = 3^A + 2 is a prime power;
2. no prime power lies in (P, n];
3. gcd(3^A + 1, 3^C + 2) > 1.

**Proof sketch.**
- n is odd, and v₃(n) = 1. Since n/3 = 3^(A−1) + 3^(C−1) + 1 (or 3^(A−1) + 2 when C = 1) is not a power of 3, n is not a prime power.
- By (1) and (2), p^e = P, so p ≠ 3 and b(n) = 3^C + 1.
- n − 1 = 3^A + 3^C + 2 has base-3 digits 1, 1, 2 at positions A, C, 0 and zeros elsewhere. The only k with 3 ∤ C(n−1, k−1) are k = 1+j, 3^C+1+j, 3^A+1+j and 3^A+3^C+1+j, for j = 0, 1, 2.
- These are excluded as follows:
  - k ≤ b(n): 1, 2, 3 and 3^C+1.
  - k ≥ P: 3^A+2 and everything from 3^A+3^C+1 up.
  - divisible by 3: 3^C+3 and 3^A+3.
  - The remaining two, 3^C+2 and 3^A+1, each share a factor with n = (3^A+1) + (3^C+2) exactly when condition (3) holds.

`search_family.py` lists the solutions:

| A | C | n | status |
|---|---|---|---|
| 14 | 1 | 4,782,975 | proven (everything checked deterministically) |
| 26 | 1 | 2,541,865,828,335 | proven (3²⁶ + 2 < 2⁶⁴, so the primality test is deterministic) |
| 98 | 1 | 47 digits | 3⁹⁸ + 2 is only a *probable* prime (BPSW) |
| 110 | 1 and 5 | 53 digits | probable prime |
| 126 | 1 and 3 | 61 digits | probable prime |

So at least two counterexamples are proven, and more follow if those large probable primes are prime. Whether there are infinitely many depends on how often 3^A + 2 is prime, which is an open question.

## How the solution was found

1. **Choosing the target.**
   - Earlier attempts in this session kept hitting conjectures that someone had already refuted. So I restricted myself to papers that were only days old and stated their own conjectures.
   - This paper was posted on 7 December 2026, the day before.
   - Conjecture 5.2 was attractive for three reasons:
     - it was only checked up to n = 20000;
     - the paper's own Lemma 3.1 turns it into a fast digit test;
     - the author mentions that the even case has sporadic exceptions, which hints that the odd case might too.
1. **Brute-force search.**
   - I wrote `c52.c` and confirmed that it reproduces the paper (0 failures up to 20000).
   - It found 0 failures up to 2·10⁶. I then started a run to 10⁸.
3. **Reasoning in parallel.**
   - While that ran, I asked what a failure must look like. For a prime q | n, the test fails only if every k allowed by Lucas's theorem is excluded. That is most likely when n − 1 has very few nonzero base-q digits.
   - Working this out for q = 3 gave the three conditions above.
   - `search_family.py` immediately produced A = 14, i.e. n = 4,782,975.
4. **Independent verification.**
   - `fullgcd.c` and `verify_chung_conj52.py` recompute gcd B₁(n) from scratch, prime by prime over all primes q ≤ n, using Legendre's formula instead of the borrow shortcut.
   - I spot-checked with exact big-integer binomials: for example, C(n,7) is divisible by 3¹⁴.
   - The 10⁸ brute-force run then finished. It had found the same n on its own, and nothing else.

The number itself would also have come out of brute force alone within about four minutes. The reasoning added three things the search can't give: the explanation, the hand proof, and the family of further counterexamples.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `c52.c` | C | Exhaustive search over odd non-prime-power n ≤ N. For each prime q \| n, it looks for an allowed k whose base-q borrow count shows q's exponent is not too large (the paper's Lemma 3.1 reduction). Prints `FAIL` lines. | `gcc -O2 -o c52 c52.c && ./c52 100000000` | 1 failure (n = 4782975) among 44,237,166 values; about 4 min, about 400 MB RAM |
| `direct_check_small.py` | Python | Computes gcd B₁(n) with exact binomials for odd n < 1200, to validate the reduction used in `c52.c`. | `python3 direct_check_small.py` | no exceptions |
| `search_family.py` | Python | Searches the structured family n = 3^A + 3^C + 3 for A < 400. | `python3 search_family.py` | A=14, 26, 98, 110, 126 (see table above) |
| `fullgcd.c` | C | Full factorisation of gcd B₁(4782975): every prime q ≤ n and every allowed k, via Legendre's formula. Independent of the paper's lemmas. | `gcc -O2 -o fullgcd fullgcd.c && ./fullgcd` | 3², 5², 63773, 4782971; about 3 s |
| `verify_chung_conj52.py` | Python | Same check as `fullgcd.c`, in numpy, with a final comparison to n·p. | `python3 verify_chung_conj52.py` | ratio gcd/(n·p) = 3; about 10 s |

Python scripts need `sympy` (and `numpy` for `verify_chung_conj52.py`).
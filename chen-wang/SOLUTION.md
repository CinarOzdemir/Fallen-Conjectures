# Disproof of Wang–Krattenthaler's Conjecture 11.5 (modulus 7 "Borwein Conjecture")

The statement and definitions are in `CONJECTURE.md`. Short version: the conjecture claims that for all m and n, d₇ₘ(n) ≥ 0 and d₇ₘ₊ᵣ(n) ≤ 0 for r = 1, 3, 4, 6. Here dₘ(n) is the coefficient of q^m in Pₙ(q) = (q;q)₇ₙ/(q⁷;q⁷)ₙ = Π_{1≤j≤7n, 7∤j} (1 − q^j).

## Result

**n = 2 is a counterexample: d₄₁(2) = +1 with 41 ≡ 6 (mod 7), and d₄₃(2) = +1 with 43 ≡ 1 (mod 7). Both should be ≤ 0 by (11.9).**

| quantity | value |
|---|---|
| n | 2 |
| polynomial | P₂(q) = (1 − q)···(1 − q⁶)(1 − q⁸)···(1 − q¹³), degree 84 |
| coefficient of q⁴¹ (class 6) | **+1** (claimed ≤ 0) |
| coefficient of q⁴³ (class 1) | **+1** (claimed ≤ 0) |
| second counterexample, n = 3 (degree 189) | d₅₅(3) = +1 (class 6), d₁₃₄(3) = +1 (class 1) |
| all n ≤ 100 | exactly these 4 violations of (11.9); (11.10) holds for every n ≤ 100 |

The two coefficients for each n are mirror images: 41 + 43 = 84 = 21·2² and 55 + 134 = 189 = 21·3².

It is also the **smallest** counterexample. The exact check of every n ≤ 100 (`mod7_check.py`) finds none for n = 1, and n = 2 is the least n with a violation. In n = 2 the violating exponents are exactly 41 and 43.

**Companion Conjecture 11.3 (modulus 4).** Its statement lists only two exceptions, c₇₁(5) = −1 and c₇₉(5) = 1 for δ = 1. There is a third:
- For δ = 1 and n = 3, the coefficient of q²¹ in (q;q)₁₂/(q⁴;q⁴)₃ is **+1**.
- Since 21 = 4·5 + 1 and 5 ≤ (6·9 − 8 + 2)/8 = 6, (11.7) demands it be ≤ 0.
- By skew-palindromy, c₃₃(3) = −1, which contradicts the paper's "consequently" sentence.
- For δ = 1, 2, 3 and every n ≤ 100, no other violation occurs besides the listed c₇₁(5).

## Proof (by hand)

**Step 1: set-up.**
- For m ≤ 84, the coefficient of q^m in P₂ is a finite signed count of subsets of S = {1,…,6, 8,…,13}. Each subset T ⊆ S with Σ T = m contributes (−1)^|T|. So d₄₁(2) = #{T: ΣT = 41, |T| even} − #{T: ΣT = 41, |T| odd}.
- Σ S = 84, and T ↦ S∖T sends sum m to 84 − m. Since |S| = 12 is even, it preserves the parity of |T|. Hence d₄₃(2) = d₄₁(2), which is the palindromy.

**Step 2: reduction.**
- It suffices to show d₄₁(2) > 0. Then d₄₃(2) > 0 too, and both are in classes (6 and 1) that (11.9) requires to be ≤ 0.

**Step 3: the count (computer-assisted, but small).**
- The subsets of S summing to 41 are a finite list of 2¹² = 4096 candidates. Expanding the product gives d₄₁(2) = 1.
- Two programs that share no code confirm this value: a product tree of integer polynomials in FLINT, and naive in-place multiplication by each factor (1 − q^j) with Python integers.
- Neighbouring coefficients, from `naive_check.py`, for exponents 35 to 49: 3, −1, −1, −1, 0, 0, **+1**, 6, **+1**, 0, 0, −1, −1, −1, 3.

**Step 4: n = 3 and the modulus-4 case.**
- n = 3: the same two programs give d₅₅(3) = +1 (55 ≡ 6) and d₁₃₄(3) = +1 (134 ≡ 1 mod 7), with 55 + 134 = 189.
- Modulus 4, δ = 1, n = 3: in (q;q)₁₂/(q⁴;q⁴)₃, the coefficients c₄ₘ₊₁ for m = 0,…,13 are −1, 0, −1, 0, −1, **+1**, 0, 0, −1, +1, 0, +1, 0, +1. The sixth (m = 5, exponent 21) lies in the range m ≤ 6 where (11.7) claims ≤ 0.

**Conclusion.** P₂ has positive coefficients in classes 6 and 1 mod 7, so (11.9), claimed "for all m and n", is false. Conjecture 11.5 as stated is therefore false. It is also false as restated in Berkovich–Dhar (Exp. Math. 2025, Conjecture 1.5). ∎

(The computer check shows that n = 2 and n = 3 are the only failures among n ≤ 100. So the corrected statement "(11.9) for n ≥ 4" survives all tested cases, and (11.10) holds for all n ≤ 100.)

## What the argument also gives

- **Status of the rest of the conjecture.** For 4 ≤ n ≤ 100, (11.9) holds exactly. Class 5 has exactly one sign change (from ≥ 0 to ≤ 0) for every n ≤ 100. The empirical α(n), defined as the last m with d₇ₘ₊₅ ≥ 0 divided by 3n², is 0.3023 at n = 100. This matches the paper's 0.302 and the heuristic 0.30214.
- **Why small n fail.** The paper's heuristic (Remark 11.6(2)) has three equally strong saddle points. Their combined main term is bounded away from zero for classes 1, 3, 4 and 6 only in the limit n → ∞. In the middle of P₂ and P₃ the coefficients are tiny (|dₘ| ≤ 6 near m = 42 for n = 2). Lower-order terms can then flip the sign. By n = 4 the main term dominates.
- **Modulus 4.** For δ = 1, the exceptions to Conjecture 11.3 among n ≤ 100 are exactly n = 3 (new) and n = 5 (listed). For δ = 2 and δ = 3 there are none.

## How the solution was found

1. **Choosing the target.**
   - My earlier targets in this session failed. The Schlosser–Zhou Borwein-power Conjectures 20, 21 and 24 had already been resolved (arXiv:2609.22324). The Bringmann–Han–Heim–Kane eta-quotient table rows I found failing had been removed in the journal version.
   - So I first checked citations and later versions before attacking.
   - Wang–Krattenthaler (posted January 2022) has 5 citing papers. Three are 2026 proofs of other Borwein-type conjectures (Third and Cubic Borwein; Berkovich–Dhar mod 3 and mod 5). None touches the modulus 7 or modulus 4 conjecture, and a web search found no later work on either.
   - Conjecture 11.5 was attractive for three reasons. It claims "for all m and n" with no lower bound on n. The paper gives no checked range. And the authors' own heuristic is purely asymptotic.
2. **Computer experiments.**
   - `mod7_check.py` reproduces the paper's constant: α(n) settles at 0.302–0.303 (0.3023 at n = 100).
   - It also immediately showed violations at n = 2 and n = 3 and none after that.
   - `mod4_check.py` reproduces the two listed exceptions c₇₁(5) = −1 and c₇₉(5) = 1, and found the extra one at n = 3.
   - I also checked the Berkovich–Dhar mod 3 (i = 4,…,8, n ≤ 12) and mod 5 (i = 2, n ≤ 40; i = 3, n ≤ 15) patterns. In every row I checked, class 0 had no negative coefficient and each other class changed sign exactly once. Those conjectures were proved in 2026 (arXiv:2610.08496, 2610.11452).
3. **Reasoning.**
   - The question was whether a large-n failure exists. The coefficients with m ≤ 7n agree with the eta quotient (q;q)_∞/(q⁷;q⁷)_∞, which satisfies the pattern up to m = 20000.
   - The middle of Pₙ is governed by the three-saddle main term. It has a fixed sign for classes 0, 1, 3, 4 and 6, so a failure is only plausible for small n.
   - The data confirm this: failures occur only at n = 2 and 3.
4. **Independent verification.**
   - `naive_check.py` recomputes P₂, P₃, (q;q)₁₂/(q⁴;q⁴)₃ and (q;q)₂₀/(q⁴;q⁴)₅ from the raw product by naive multiplication with Python integers, without FLINT or the product tree.
   - It gives the same counterexample coefficients and confirms the palindromy and skew-palindromy.

Computation alone finds the counterexample in under a second. The reasoning supports that n ≤ 3 is the whole story, although that part is numerical evidence (n ≤ 100), not a proof.

## Programs in this folder

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `mod7_check.py` | Python + python-flint | exact product-tree expansion of Pₙ; tests (11.9), counts class-5 sign changes, estimates α(n); asserts degree and palindromy | `python mod7_check.py 1 100` | violations only at n = 2 (exponents 41, 43) and n = 3 (55, 134); one class-5 sign change for all n ≤ 100; α(100) ≈ 0.3023; 46.4 s. Output in `mod7_output_n1-100.txt` |
| `mod4_check.py` | Python + python-flint | exact expansion of (q;q)₄ₙ^δ/(q⁴;q⁴)ₙ^δ; tests (11.6)–(11.8) in the stated ranges; asserts (skew-)palindromy | `python mod4_check.py 1 1 100` (likewise δ = 2, 3) | δ = 1: violations only c₂₁(3) = +1 (new) and c₇₁(5) = −1 (listed); 8.5 s. δ = 2, 3: none for n ≤ 100 (26.4 s, 52.2 s). Outputs in `mod4_output_d*_n1-100.txt` |
| `naive_check.py` | Python (standard library only) | independent recomputation from the raw product by naive multiplication; prints the coefficients around each counterexample | `python naive_check.py` | d₄₁(2) = d₄₃(2) = 1, d₅₅(3) = d₁₃₄(3) = 1, c₂₁(3) = 1, c₇₁(5) = −1, c₇₉(5) = 1; under 1 s. Output in `naive_check_output.txt` |

`mod7_check.py` and `mod4_check.py` need python-flint (tested with 0.9.0). `naive_check.py` needs only the standard library.

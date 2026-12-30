# Fallen Conjectures

This repository holds computer-assisted attacks on published, cited, still-open mathematical conjectures. Each was found, checked against the literature, attacked, verified and written up by Claude Code (Claude Opus 5.5) on one laptop.

Every folder is named after the conjecture's first author and contains:
- `CONJECTURE.md`: the exact statement, source and status;
- `SOLUTION.md`: the result, the proof or counterexample, everything tried (dead ends included) and how it was verified;
- the programs and raw outputs needed to reproduce it.

The workflow is packaged as three project skills in [.claude/skills/](.claude/skills/): `conjecture-hunt`, `conjecture-attack` and `conjecture-writeup`.

## Results

| # | Folder | Conjecture | Source | Result |
|---|---|---|---|---|
| 1 | [chan-liang/](chan-liang/) | Chung, Conjecture 5.2: gcd of central binomial coefficients with coprime indices | see folder | **Disproved** (one failure, n = 4,782,975) |
| 2 | [zhi-wei-sun/](zhi-wei-sun/) | Sun, "On a pair of zeta functions", Conjecture 1.2 | arXiv:1204.6689 | **Disproved** |
| 3 | [zhi-wei-sun-2/](zhi-wei-sun-2/) | Sun, "On a pair of zeta functions", Conjecture 1.3 | arXiv:1204.6689 | **Disproved** (5 of 8 claims) |
| 4 | [zhi-wei-sun-3/](zhi-wei-sun-3/) | Sun, "On aⁿ + bn modulo m", Conjecture 1.1 (aⁿ − n complete mod m for n ≤ 2p_m − 3) | arXiv:1312.1166 | **Disproved** |
| 5 | [zhi-wei-sun-4/](zhi-wei-sun-4/) | Sun, "Conjectures involving arithmetical sequences", Conjecture 2.5(ii): Firoozbakht-type inequality for Proth primes | arXiv:1208.2683 | **Disproved** (claims (a), (b); (c) open) |
| 6 | [zhi-wei-sun-5/](zhi-wei-sun-5/) | Sun, "Conjectures involving arithmetical sequences", Conjecture 2.4: Firoozbakht-type inequality for primes with a given primitive root | arXiv:1208.2683 | **Disproved** (part (ii): a = −3, n = 754,589) |
| 7 | [zhi-wei-sun-6/](zhi-wei-sun-6/) | Sun, "Some new problems in additive combinatorics", Conjecture 4.8(ii): (m+n) \| φ(m)σ(n) for some n < 2m | arXiv:1309.1679 | **Disproved** (smallest counterexample m = 488,603) |
| 8 | [romeo-mestrovic/](romeo-mestrovic/) | Meštrović, power sums S_k(n) mod n³ (J. Integer Seq. 2014), Conjectures 11 and 12 | arXiv:1211.4570 | **Disproved** (Conj. 12: n = 246,407,261; Conj. 13, 15, 16 open) |
| 9 | [chen-wang/](chen-wang/) | Wang–Krattenthaler, Borwein-type sign patterns, Conjectures 11.5 (mod 7) and 11.3 (mod 4) | arXiv:2201.12415 | **Disproved** (fails at n = 2) |
| 10 | [arpad-baricz/](arpad-baricz/) | Baricz–Ponnusamy (Proc. AMS 2013): ν ↦ I_ν(u)K_ν(u) log-convex on (−1, ∞) | arXiv:1010.3346 | **Disproved** |
| 11 | [sergei-kalmykov/](sergei-kalmykov/) | Kalmykov–Karp (Anal. Math. 2017), Conjecture 1: log-concavity of generalized hypergeometric functions | arXiv:1611.06724 | **Disproved** |
| 12 | [chao-ping-chen/](chao-ping-chen/) | Chen–Choi (Math. Inequal. Appl. 2017), Conjecture 1: ln[Γ(1/x)Γ(3/x)/Γ(2/x)²] completely monotonic | DOI:10.7153/mia-20-43 | **Proved** |
| 13 | [christian-axler/](christian-axler/) | Axler (Mediterr. J. Math. 2018), Conjecture 3.4: inequality for θ(p_n)/n for n ≥ 264 | arXiv:1609.07934 | **Proved** (analytic bound above 2·10¹⁰, computation below) |
| 14 | [humphries/](humphries/) | Humphries–Shekatkar–Wong (JTNB 2019): do L(x;5,1,3), L(x;5,2,4), L(x;5,3,4) change sign? | arXiv:1704.07979 | **Partial** (L(x;5,1,3) first changes sign at x = 147,775,662; other two open) |
| 15 | [greg-martin/](greg-martin/) | CPNT Problem List #22 (Martin; Shanks 1959): logarithmic densities for Liouville sums twisted by χ₋₄, χ₋₃ under GRH + LI | arXiv:2407.03530 | **Partial** (numerical: 1 − δ(χ₋₄) ≈ 4.7·10⁻⁵) |
| 16 | [anton-kotzig/](anton-kotzig/) | Kotzig 1963: every K₂ₙ has a perfect 1-factorization (smallest open case K₆₄) | Kotzig 1964; arXiv:2610.20408 | **Partial** (still open; proved every P1F of K₆₄ has ≤ 63 automorphisms) |

**Totals:** 11 disproved, 2 proved, 3 partial.

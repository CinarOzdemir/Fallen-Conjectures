# Overnight campaign, 26 December 2026

17 hunt agents and 1 referee agent worked in parallel across 15 areas, coordinated through `CLAIMS.md` and `DEAD_ENDS.md`. Work stopped twice when the usage limit was hit (about 05:00–08:00 and about 09:10–13:00).

## New results (12 folders: 8 disproved, 2 proved, 2 partial)

"Orchestrator check" means a second, independent check that I (the coordinating session) wrote and ran myself, separate from the agent's own two-method verification.

| folder | conjecture | result | key numbers | orchestrator check |
|---|---|---|---|---|
| `zhi-wei-sun-3/` | Sun, *On aⁿ+bn modulo m* (arXiv:1312.1166), Conj. 1.1 | **disproved** | aⁿ−n: m = 619, a = 184 (class 336 first hit at n = 9141 > 9131); aⁿ+n: m = 479, a = 47 | yes |
| `zhi-wei-sun-4/` | Sun, *Conjectures involving arithmetical sequences* (arXiv:1208.2683), Conj. 2.5(ii), Proth primes | **disproved** (a), (b); (c) open | (a) fails at n = 9831, (b) at n = 9716 | yes |
| `zhi-wei-sun-5/` | same paper, Conj. 2.4(ii), primes with largest negative primitive root a | **disproved** | a = −3, n = 754589, p = 51,459,203 → 51,460,433 | yes |
| `zhi-wei-sun-6/` | Sun, *Some new problems in additive combinatorics* (arXiv:1309.1679), Conj. 4.8(ii), OEIS A248030 | **disproved** | m = 488603 = 699²+2: no n < 2m; least n = 1,439,845 | yes |
| `chen-wang/` | Wang–Krattenthaler (arXiv:2201.12415) Conj. 11.5, "modulus 7 Borwein conjecture" (restated in Berkovich–Dhar, Exp. Math. 2025) | **disproved** | n = 2: coefficients of q⁴¹ and q⁴³ are +1; also n = 3; plus a new exception to Conj. 11.3 | yes |
| `arpad-baricz/` | Baricz–Ponnusamy, Proc. AMS 2013, closing conjecture (ν ↦ I_ν(u)K_ν(u) log-convex) | **disproved** for every u > 0 | u = 2: P₀² = 0.067408 > 0.062479 | yes |
| `romeo-mestrovic/` | Meštrović, J. Integer Seq. 2014, Conj. 11 and 12 (power sums mod n³) | **disproved** | composite n = 246,407,261 = 157·1569473 with n³ \| S_{n−2}(n); Conj. 11 fails at n = 5 | yes |
| `sergei-kalmykov/` | Kalmykov–Karp, Anal. Math. 2017, Conj. 1 (coefficient log-concavity, real shifts) | **disproved** | p=1, q=3, a=3, b=(1/10)³, μ=1, α=β=1/10: δ₁ = −0.06554 | yes |
| `chao-ping-chen/` | Chen–Choi, Math. Inequal. Appl. 2017, Conj. 1 (Gurland ratio completely monotonic) | **proved** | Laplace representation with positive density | referee: CORRECT |
| `christian-axler/` | Axler, Mediterr. J. Math. 2018, Conj. 3.4 (θ(p_n)/n bound for n ≥ 264) | **proved**; 264 is sharp | analytic for p_n ≥ 2·10¹⁰ (BKLNW 2021), computation below | referee: CORRECT, recomputed π(2·10¹⁰) |
| `humphries/` | Humphries–Shekatkar–Wong, JTNB 2019: do three Liouville-type sums mod 5 change sign? | **partial** | L(x;5,1,3) first sign change at x = 147,775,662; the other two hold to 10¹⁰ | yes (own C sieve) |
| `greg-martin/` | CPNT Problem List #22 (log density, Liouville twisted by χ₋₄) | **partial**, numerical, conditional on GRH+LI | 1 − δ ≈ 4.7·10⁻⁵ | no |

Earlier results in this project: `chan-liang/`, `zhi-wei-sun/` and `zhi-wei-sun-2/`.

## Caveats
- `chen-wang/` fails only at small n (2 and 3). The statement says "for all n", so it is false as written, but it may be true for n ≥ 4.
- `zhi-wei-sun-3/` comes from a preprint that only Sun's own papers cite, so it is less credible than the others. The new results have between 1 and 49 citing papers each.
- Minimality claims ("smallest counterexample") sometimes rest on one search program. Each folder's SOLUTION.md says which.
- The two proofs were checked by a referee agent, not by a human. Each folder contains a `REFEREE_REPORT.md`.

## Dead ends
About 60 targets were screened and logged in `DEAD_ENDS.md`. Several areas are heavily mined in 2026, with many targets already resolved by recent preprints: graph spectra, matrix and permanent inequalities (see the GitHub registry ajt60gaibb/OpenProblemsInNLA), real-rootedness and log-concavity, pattern avoidance, and Borwein-type sign patterns. At least five candidates that the agents broke independently had already been broken by papers from September–December 2026.

Nothing was committed.

# Verification standard

A result is settled only when it survives these checks. Write what was checked, and by which program, into `SOLUTION.md`.

## For a counterexample (computer-found)

1. **Two independent methods.** They should share no code and use different algorithms (for example a segmented sieve versus a Lucy/min_25 count; a digit test versus Legendre's formula). They must agree *exactly* at every point both computed. List those points.
2. **Invariant checks** inside each program: totals equal x, counts are integers, symmetric cases agree.
3. **Validation at known values.** Reproduce the paper's numbers and earlier verification bounds before using a program for new territory.
4. **Boundary confirmation.** For the claimed first failure x₀, evaluate x₀ − 1, x₀ and x₀ + 1 exactly. Factor the boundary numbers (sympy) so a reader can check the step by hand.
5. **Exact arithmetic** for anything that decides the claim. Floats are for fitting only.
6. **Smallest claims** need an exhaustive check of everything below. Otherwise, say "smallest known" or give the search range.
7. **One-implementation results** must be labelled as such: "the m = 6 value comes from one program; that program matched brute force exactly at 10¹⁰".

## For a proof (by hand, possibly computer-assisted)

1. State the theorem in full, separately from the conjecture, and say how it relates (identical, stronger, implies, contradicts).
2. Cite each outside theorem by name and number, and check its hypotheses explicitly in this setting: analyticity regions, growth bounds, fixed versus varying moduli, exceptional zeros.
3. Check every nontrivial constant or lemma numerically on small cases. For example, compare a main-term constant with exact sums and look for a ratio tending to 1.
4. Mark computer-assisted steps in the proof and name the program.
5. Look for the degenerate cases (w = −1, p | m, q = p, small n) and handle each.

## Before calling it done

- Re-run the prior-work check: someone may have published meanwhile.
- Re-read the write-up's numbers against the program outputs, line by line.

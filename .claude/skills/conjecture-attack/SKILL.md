---
name: conjecture-attack
description: Methods for settling a specific math conjecture or open question by computer and by analysis. Covers reproducing the paper's evidence, background brute-force searches in C and on the GPU (PyTorch), structural reasoning about what a counterexample must look like, asymptotic main-term analysis that predicts where failures occur, fast exact algorithms (sublinear counting, bisection), finding the smallest counterexample, and independent verification. Use it whenever the user wants a stated conjecture tested, disproved, proved or checked for counterexamples ("can you break this conjecture", "is this still true past 10^12", "check this counterexample"), and as the attack phase of conjecture-hunt.
---

# Attacking a conjecture

The approach that has worked: **run computation and reasoning in parallel**. A brute-force search rarely reaches the scale where a well-tested conjecture breaks, but it is cheap and it calibrates you. Meanwhile, analysis of *what a failure must look like* tells you where to look, and can sometimes prove failure for cases no computer can reach. Then a fast exact method gets you to the predicted place, and independent methods confirm what you found.

Log every experiment in `SOLUTION.md` as you go: what you ran, what it printed, what you concluded. The `conjecture-writeup` skill has the format.

## 1. Pin down the statement and reproduce the evidence

- Write the claim in quantifier form, with every hypothesis and threshold. Decide what a counterexample is, exactly: is it strict or non-strict, real x or integer x? For "count > x/m for all real x ≥ s", a failure at integer n is 3·N(n) ≤ n, because N is constant on [n, n+1).
- Reproduce the author's own numbers (their table, their verification bound, their small cases) with your implementation *before* going further. If you can't, your reading of the definitions is wrong, and everything after would be wasted.
- Hand-check a few tiny cases with an independent tiny script (sympy, exact integers).

## 2. Start a brute-force baseline in the background

- **Use the GPU and the CPU together.** The user has asked for the GPU to be used for brute force, and it is often the faster engine. Before writing a search, ask whether its inner test is the same for every candidate (a modular power, a digit or valuation condition, a polynomial evaluation, a matrix or eigenvalue computation, Monte Carlo sampling). If it is, write a GPU version first or alongside the C one; see "GPU searches" below. Keep C + OpenMP for branching work (backtracking, DFS, SAT) and for sequential running sums, where the GPU is weak. A machine-wide sieve walk can also run on the GPU in chunks while the CPU does something else.
- Write CPU searches in C with OpenMP. Python is fine below about 10⁸. `assets/code/chunked_walk_omp.c` is a tested skeleton: a parallel segmented sieve with exact per-chunk prefix combining that reports the first x where a running quantity hits a bound. Adapt `STEP()` and `START`.
- Time it on 10⁹ or 10¹⁰ first, extrapolate, and launch the big run with `run_in_background`. Keep chunks cache-sized (2²²–2²⁴ numbers per thread). Huge chunks make it memory-bound.
- Record exact outputs at checkpoints. They become the calibration data for step 3 and the cross-check data for step 6.

### GPU searches

- There are two routes, and neither needs nvcc or Visual C++. Check `nvidia-smi` first for another process using the GPU.
  - **CUDA C kernels via CuPy** (`cupy.RawKernel`, compiled at runtime by NVRTC; installed with `python -m pip install "cupy-cuda12x[ctk]"`). This is the default for exact number-theoretic scans: a kernel can branch and loop per candidate, and can do 64-bit modular arithmetic. `assets/code/cuda_kernel_scan.py` is a tested skeleton. It uses Montgomery multiplication with `__umul64hi`, so odd moduli can go up to 2⁶³; NVRTC on Windows rejects `unsigned __int128` `%`. It does Fermat plus deterministic Miller–Rabin and appends hits with `atomicAdd`. It found the known 5597 base-2 pseudoprimes below 10⁹ in 4.7 s, 4× faster than the PyTorch version, and 14884 below 10¹⁰ in 49 s. Adapt the predicate block in the kernel.
  - **PyTorch tensors** (`torch.cuda.is_available()`): quickest to write for uniform elementwise work, linear algebra, eigenvalues and Monte Carlo.
- `assets/code/gpu_batch_scan.py` is the PyTorch skeleton. It runs exact int64 tests on chunks of 2²⁴ integers, sieves primes on the GPU, keeps only the hits and cross-checks a sample of them on the CPU with sympy. Its example, base-2 pseudoprimes, reproduces the known count 5597 below 10⁹ in 20 s on an RTX 5060 Laptop GPU. Adapt `predicate()`.
- Exactness: in PyTorch use int64 only, and keep every product below 2⁶³, so moduli stay below 2³¹; past that, use the CuPy kernel. Don't claim anything computed in float32. Laptop GPUs have little FP64 throughput, so use float64 for prediction work, not for decisive checks.
- Measure the GPU and the C version on the same range before the big run, launch whichever is faster, and give both timings in `SOLUTION.md`. If you choose the CPU, say why in one line (for example "branching DFS, no GPU version").
- In each folder's program table, mark GPU programs "Python (PyTorch, CUDA)" or "Python + CUDA C (CuPy)", so the write-up shows what ran where.

## 3. Ask what a failure must look like

This step decides the campaign. Read `references/playbook.md` for the patterns that have worked, each with a worked example. The main ones:

- **Digit / valuation conditions** (binomial coefficients, gcds, p-adic orders). Lucas's and Kummer's theorems turn divisibility into base-p digits. Failures concentrate where n or n−1 has very few nonzero digits, so build those families directly (3^A + 3^C + 3 broke Chung's conjecture).
- **Signs and biases of summatory functions** (Σ f(n) or the count of n with some property, minus its expected share). Write the Dirichlet series and find its singularities:
  - a factor (1 + a·p^(−s))^(−1) gives poles on a vertical line, hence an exactly computable periodic profile in log_p x;
  - a power ζ(s)^w with complex w gives x·(log x)^(w−1), whose phase *rotates* in log log x, so no fixed sign can last.

  Compute the main-term constant exactly, show it is nonzero, and compare it with your brute-force data.
- **Extremal or graph claims.** Structured families, local search, SAT, or exhaustive generation just past the checked size.

If the analysis says the claim is probably true (the profile stays below the bound, every family behaves), believe it. Log it as a dead end with the evidence and move on, or switch to proof mode if the user allows a proof. Don't keep pushing computation against an analysis that says it's hopeless.

## 4. Predict where, then build a fast exact way to get there

- Use the model to predict the first failure. Example: fit the phase of the main term against log log x on data up to 10¹⁰ and extrapolate where its real part changes sign. For m = 3 this predicted 10^11.7; the truth was 5.6·10¹¹.
- If the prediction is beyond brute force, build an exact algorithm that evaluates the quantity at single points:
  - `assets/code/multiplicative_count.c` counts n ≤ x by the state of a completely multiplicative map (here (Ω mod m, n mod m)) in about x^(3/4) time. It took 17 s at 10¹² versus hours for a sieve.
  - Validate it against brute force at several x, including odd-looking ones, and add an invariant check (the total count must equal x).
- **Bisect** on the sign at single points to bracket the first sign change.
- **Certify gaps between checkpoints** with a Lipschitz bound. If E changes by at most c per step, E(x) > c·h at a checkpoint means no failure in the next h numbers.

## 5. Find the smallest counterexample when feasible

A smallest counterexample is much more convincing than "it fails somewhere around here", and it re-verifies the earlier search range independently.

- Run the exhaustive walk from 1 to just past the bracket. It reports the first chunk where the running value can reach the bound.
- Rescan that chunk sequentially from an exactly known starting value, taken from the other method, to get the exact first x. Then confirm x − 1, x and x + 1 with the fast method, and factor the boundary numbers with sympy.

## 6. Verify independently

Read `references/verification.md`. In short:
- use two methods that share no code and use different algorithms, agreeing *exactly* at every shared point;
- run invariant checks;
- check boundary cases with exact arithmetic;
- for a proof, check every lemma numerically on small cases and every outside theorem's hypotheses explicitly.

Say plainly which results have only one implementation behind them.

## Pitfalls that already cost time

- **64-bit overflow** in products near the limits. `pe*p <= v` overflowed once p³ > 2⁶³, around x ≈ 4.4·10¹². Write `pe <= v/p`. Any "total must equal x" check catches this kind of bug, so always have one.
- **Hand-made numbers are wrong.** A hand-written list of hits had the right count but wrong members. Compute every number that goes into a document.
- **Contention:** two heavy jobs at once slow each other and corrupt timings. Stop your own extra job (by its task id) if a decisive run is going.
- **Idle GPU:** a campaign that ran only CPU jobs although its searches were batchable left the GPU idle and cost hours. Write a GPU version of every large batchable search.
- **Timings:** quote only what you measured. Mark extrapolations as estimates.
- **Browser and PDFs:** the browser pane can't read PDFs. Use `curl` and `pdftotext`, or the conjecture-hunt skill's `paper_text.py`. Semantic Scholar returns 429 when called too fast; the `citations.py` script retries.
- **Floating point in exact claims:** counts, valuations and signs must come from integer arithmetic. Use floats only for fitting and prediction.
- **Slowly converging series:** near a boundary case (like a = 2 in the (−a)^Ω profile), truncated sums can be off in the second digit. Compare truncations at two sizes before trusting a digit.

## When the conjecture survives

A clear negative result is still a result. Write it up as Open or partially resolved, with the strongest evidence and analysis you have (for example "s_a < 1 for every a tested; formula suggests s_a ≈ 1 − 2/a"). Never stretch numerical evidence into a claimed proof.

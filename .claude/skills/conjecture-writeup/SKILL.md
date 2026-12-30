---
name: conjecture-writeup
description: Write, update or finalise CONJECTURE.md and SOLUTION.md for a math conjecture using this project's strict templates. Covers when each file is started, logging experiments and dead ends as they happen, the accuracy rules (compute every number; separate proven, computer-checked, numerical and probable; quote only measured timings), the folder layout with programs, and a final checklist. Use it whenever a conjecture folder is created, progress on an attack should be recorded, or a finished proof or disproof needs its write-up ("write it up", "document the solution", "fill in the templates", "update SOLUTION.md"), and as part of conjecture-hunt.
---

# Writing up a conjecture

Each conjecture gets its own folder with two documents: `CONJECTURE.md` (the statement, for a reader who has not seen the paper) and `SOLUTION.md` (the resolution and all the evidence). The templates are strict on purpose: the files should read alike across conjectures and be checkable claim by claim.

## Templates and examples

- **Templates:** if the project root has `CONJECTURE.md` and `SOLUTION.md` templates (files full of `{{placeholders}}`), use those: they are the user's and may have been edited. Otherwise use `assets/CONJECTURE.template.md` and `assets/SOLUTION.template.md`. Read the HTML comments in the template; they are the detailed rules for each section.
- **Finished examples** in this project, if present: `chan-liang/` (a disproof by an explicit witness with a digit-based proof) and `zhi-wei-sun/` (a general asymptotic theorem plus an explicit smallest counterexample). Skim the matching one before writing; they show the expected density and tone.

## Folder layout

- Name: the conjecture's first author in lowercase with hyphens (`zhi-wei-sun/`).
- Contents: `CONJECTURE.md`, `SOLUTION.md`, every program that produced a quoted number (descriptive names such as `sublinear_count.c`, `scan_m3.c`, each with a header comment saying what it does and how to run it), and the raw output of decisive long runs (`scan_m3_output.txt`).
- No compiled binaries and no scratch files.
- Keep dead-end programs too, clearly named. The template asks for them under "How the solution was found".

## When to write what

1. **As soon as the target is chosen:** write `CONJECTURE.md` with Status **Open** and the evidence known so far. Writing the statement out carefully often exposes a misreading before any compute is spent.
2. **From the first experiment:** start `SOLUTION.md` and keep appending: what you ran, what it printed, what it means, and what you tried that failed. Reconstructing all this at the end loses the dead ends and the order of discovery, which the "How the solution was found" section needs. Leave clearly marked placeholders (for example `SCAN_RESULT`) for numbers still running, and grep for them at the end.
3. **At the end:** fill in Result, Proof and the programs table, set Status in both files, and run the checklist below.

## Accuracy rules (the ones that get broken)

- **Compute every number** in the examples and tables with a program or exact arithmetic, and paste it. A hand-written list of "hits" once had the right count but the wrong members. Run a one-liner to check any list before it goes in.
- **Separate the kinds of evidence:** proven by hand, proven with computer assistance, checked numerically, probable (for example BPSW probable primes). Say which applies to each claim.
- **Timings:** quote only what was measured. Label extrapolations ("about 70 min, estimated from 74 s per 10¹⁰; not timed directly").
- **"Smallest"** requires an exhaustive search below. Otherwise write "smallest known" and give the range searched.
- **One-implementation results** must be labelled ("this value comes from one program only").
- **Status True or False** only after independent verification. Numerical evidence alone leaves it Open.
- **Side results** that you only checked numerically (for example "a related conjecture looks true") must be phrased as such, never as proved.
- **Style:** plain Unicode maths (≤, −, ·, ², ∎), no LaTeX; short direct sentences; explain each technical word the first time it appears.

## Final checklist

Run these before telling the user it is done:

```bash
grep -n "{{\|CASE\|SCAN_\|TODO\|<!--" <folder>/CONJECTURE.md <folder>/SOLUTION.md   # must print nothing
ls <folder>                                                                          # matches the programs table
```

- Every number in both files matches a program output from this session. Cross-check the decisive ones line by line.
- Status agrees between the two files, and with the chat summary.
- Each program in the table really exists, and its "how to run" line works from the folder (compile it once to be sure).
- Rows of numeric tables are in order (by x, by m).
- Links point to real pages (arXiv ids, DOIs).
- The prior-work re-check is recorded with its date.

Then report to the user, including what is not committed (offer to commit; don't commit unasked).

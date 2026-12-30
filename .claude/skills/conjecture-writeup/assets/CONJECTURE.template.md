<!--
TEMPLATE: the statement of one conjecture, written for a reader who has not seen the source.

How to use
- Copy this file into the conjecture's own folder (named after the author, e.g. `chan-liang/`).
- Replace every {{placeholder}}. A "|" inside a placeholder separates choices: pick one.
- A group of CASE blocks lists alternatives: keep exactly one, delete the rest.
- Delete every HTML comment, including the CASE markers.
- Keep every heading, in this order. Drop something only where a comment says you may.
- Aim for about 70 lines.

Rules
- Take the source details, statement, definitions and evidence from the source itself, not from memory.
  Keep the source's numbering and notation.
- Quote the claim with all its hypotheses. Do not strengthen, weaken or tidy it. If it is ambiguous
  or looks misprinted, say so under "The conjecture" and state which reading you use.
- Compute every number in the examples with a program or exact arithmetic. Never guess one.
- Use plain Unicode maths (≤, −, ·, ², √) and no LaTeX.
- Short, direct sentences. Explain each technical word when it first appears.
- No proof or disproof goes here. It goes in `SOLUTION.md`.
-->

# {{Author surname's Conjecture number | name of the conjecture}}: {{descriptive phrase naming the object studied and its key condition}}

## Source

- **Author:** {{full name}} ({{department}}, {{institution}}, {{city}}, {{country}})
- **Paper:** *{{exact title}}*
- **{{arXiv | DOI | Link}}:** [{{identifier}}]({{url}}) [{{subject class}}], version {{v}}, submitted {{D Month YYYY}}
- **Location in the paper:** Section {{number}} ({{section title}}), {{Conjecture | Question | Problem}} {{number}}
- **Evidence given by the author:** {{what was checked and up to what bound, which special cases were proved, or "none stated"}}

## Definitions

For {{the objects the claim is about, with their range or class}}:

<!--
One bullet per term or symbol, ordered so that each uses only earlier ones. Bold the term.
Say which other quantities it determines. If a known theorem gives a quantity its meaning,
name the theorem and the usual name of the quantity. Give a friendly name to any range, set
or construction that is used more than once, and use that name from then on.
-->

- **{{term or symbol}}** is {{definition}}. {{what it determines}}
- **{{term or symbol}}** is {{definition}}. {{meaning, with the theorem that gives it}}
- The **{{friendly name}}** is {{definition}}.
- **{{symbol for the main object}}** is {{definition}}.

<!-- What is already proven. If nothing is, write "No part of the statement is proven in the paper." -->

The paper proves ({{Theorem | Corollary number}}) that {{the known part: a bound, a direction, or a special case}} when {{hypotheses}}.

## The conjecture

> **{{Conjecture | Question | Problem}} {{number}}.** For every {{hypotheses}},
> {{the claimed statement}}.

<!-- Keep the source's logical form: "for every", "there exists", "if and only if", and so on. -->

In words: {{one sentence saying what is claimed and how it goes beyond what is already proven}}.

<!--
Explain the hypothesis a reader would find arbitrary: what happens without it, with counts,
examples or a known family. If nothing is known about that, say so. Delete this paragraph only
if no hypothesis needs explaining.
-->

The hypothesis "{{restricting condition}}" matters. Without it {{what is known to happen, with the source's theorem number}}.

## In simple terms

<!-- Restate everything with no new notation, starting from an object a school student can picture.
Two to four steps, each opening with a bold verb phrase. -->

Take {{a familiar object}}. Then:

1. **{{Build or restrict it.}}** {{how}}
2. **{{Select what matters.}}** {{what is kept and what is thrown out}}
3. **{{Measure or ask.}}** {{the quantity or property the conjecture is about}}

{{What is already known, in these everyday words.}} The conjecture says that {{the claim, in the same words}}.

<!--
Three worked examples:
  1. the smallest interesting instance that satisfies the hypotheses, with every step computed;
  2. a second instance, different enough to show the pattern is not special to the first;
  3. a boundary instance: preferably one outside the hypotheses where the claim fails. If none
     is known, use an extreme or degenerate instance and say what makes it delicate.
The examples are small instances chosen for understanding. They are not the resolution.
Each lists the parameters, then the objects, then the result, then how it compares with the claim.
-->

### Example 1: {{instance}} (the conjecture holds)

- {{parameters derived from the definitions}}
- {{the objects obtained}}
- {{each computed value, broken down far enough to check by hand}}
- {{result compared with the claim, numbers substituted}}. ✓

### Example 2: {{instance}} (the conjecture holds)

- {{parameters and objects}}
- {{representative values}}
- {{result compared with the claim}}. ✓

### Example 3: {{instance}} ({{why it is a boundary case}})

- {{parameters and objects}}
- {{result}}, which {{how it compares with the claim}}.
- {{What this shows about why the hypotheses are what they are.}}

### Why one would believe it

<!-- One paragraph: the heuristic reason, then the evidence, saying which is which. No proof. -->

{{What would have to happen for the claim to fail, why that seems unlikely, and what has been checked.}}

## Status

<!--
Keep exactly one CASE. Use True or False only when `SOLUTION.md` holds a complete argument
that has passed independent verification. Numerical evidence alone leaves it Open.
-->

<!-- CASE: not yet resolved -->
**Open.** {{What has been checked so far, or "Nothing checked yet."}}
<!-- END CASE -->
<!-- CASE: the claim is false -->
**False.** {{The counterexample or the reason, in one sentence, with how the truth differs from the claim.}} The proof and the programs are in `SOLUTION.md`.
<!-- END CASE -->
<!-- CASE: the claim is true -->
**True.** {{The method or key idea in one sentence.}} The proof and the programs are in `SOLUTION.md`.
<!-- END CASE -->
<!-- CASE: only part is settled -->
**Partially resolved.** {{Exactly what is now settled.}} {{Exactly what remains open.}} The argument and the programs are in `SOLUTION.md`.
<!-- END CASE -->

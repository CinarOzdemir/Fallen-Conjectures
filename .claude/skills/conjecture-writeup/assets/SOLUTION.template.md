<!--
TEMPLATE: the resolution of the conjecture stated in `CONJECTURE.md`, with the evidence for it.

How to use
- Copy this file into the same folder as that conjecture's `CONJECTURE.md` and its programs.
- Replace every {{placeholder}}. A "|" inside a placeholder separates choices: pick one.
- A group of CASE blocks lists alternatives: keep exactly one, delete the rest.
- Delete every HTML comment, including the CASE markers.
- Keep the headings in this order. Drop a section only where a comment says you may.
- Aim for about 115 lines.

First decide two things. Every CASE group depends on one of them.
- OUTCOME
    TRUE     the whole statement is proved, every case and every hypothesis.
    FALSE    the statement is refuted.
    PARTIAL  anything less: a special case, one direction, a weaker bound, or a result
             that assumes something unproven.
  If there is only numerical evidence, nothing is resolved: do not write this file.
- ARGUMENT
    WITNESS  one explicit object settles it (a counterexample, or an example for an existence claim).
    GENERAL  the argument covers a whole class (a proof, or a refutation without an explicit object).

Rules
- Report only programs that were actually run, with the results and timings observed.
- Keep four things apart: proven by hand, proven with computer assistance, only checked
  numerically, and only probable (e.g. probable primes). Say which is which.
- Cite every outside theorem by name and check that its hypotheses hold here.
- Claim "smallest", "sharp", "first" or "new" only if it was checked, and say how.
- The hand argument must stand without the programs, and every step must be checkable on paper.
  If a step can only be done by computer, say so in that step and name the program.
- Justify every "is not", "cannot" and "shares" claim (e.g. by showing the factorisation).
- Use plain Unicode maths (≤, −, ·, ², ∎) and no LaTeX.
-->

# {{Proof | Disproof | Partial resolution}} of {{Author surname's Conjecture number | name of the conjecture}}

The statement and definitions are in `CONJECTURE.md`. Short version: for {{hypotheses}}, the conjecture claims {{statement}}, where {{only the definitions needed to read that sentence}}.

## Result

<!-- Open with the answer in one bold sentence. Then the CASE that matches ARGUMENT. -->

<!-- CASE: ARGUMENT = WITNESS -->
**{{variable}} = {{closed form}} = {{value}} = {{decomposition}} is {{a counterexample | a witness}}.**

<!-- Rows: each parameter from the definitions, the size of what was checked, then what was found
and what the conjecture says. Keep the last row only if the two can be compared by one number. -->

| quantity | value |
|---|---|
| {{parameter}} | {{value}} |
| {{parameter}} | {{value}} |
| {{size of the object checked}} | {{count}} |
| {{actual quantity or property}} | {{value found}} |
| {{what the conjecture says}} | {{value claimed}} |
| {{comparison, e.g. actual / claimed}} | **{{value}}** |

<!-- Minimality: keep exactly one of these two sentences. -->

It is also the **smallest** one: an exhaustive search over all {{count}} {{kind of objects}} up to {{bound}} found exactly {{number}}, {{which}}.

Whether it is the smallest is not known: {{what was and was not searched}}.
<!-- END CASE -->
<!-- CASE: ARGUMENT = GENERAL -->
**Theorem.** {{The exact statement proved, with all hypotheses, self-contained.}}

<!-- Say how this statement relates to the conjecture: identical, stronger, weaker or its negation. -->

This {{is exactly | implies | is a special case of | contradicts}} the conjecture{{, because ...}}.

| part of the statement | how it is settled |
|---|---|
| {{case, direction or range}} | {{lemma, theorem or computation that settles it}} |
| {{case, direction or range}} | {{lemma, theorem or computation that settles it}} |
<!-- END CASE -->

<!-- CASE: OUTCOME = PARTIAL (delete for TRUE and FALSE) -->
**Still open:** {{exactly what is not settled}}. The argument stops there because {{the precise obstacle}}.
<!-- END CASE -->

## Proof (by hand)

<!--
Four steps, each with a bold title of the form "Step k: name." followed by bullets.
  1. Set up: fix the object or notation and verify every basic property the rest relies on.
  2. Reduce: turn the claim (or its failure) into a simpler, equivalent or sufficient condition.
     Say whether it is equivalent or only sufficient.
  3. Apply the key tool: a classical theorem or the central lemma, and list exactly which
     cases it leaves.
  4. Discharge every remaining case, one bullet per case or group. No "similarly" unless the
     argument really is identical.
Use more steps only if the argument needs them. State each lemma before proving it.
-->

**Step 1: {{set-up}}.**
- {{fact that needs checking, with its justification}}
- {{why no other choice or value qualifies, one sub-bullet each}}
- So {{what is now fixed}}. Note that {{any side condition the conclusion relies on}}.

**Step 2: {{the reduction}}.**
- {{identity, inequality or equivalence, with its reason}}
- {{what it gives in this situation}}
- So it is enough to show {{reduced condition}}, where {{notation}}.

**Step 3: {{name of the key theorem or lemma}}.**
- {{the statement or criterion it gives}}
- {{how it applies here, shown concretely}} That leaves {{the number or classes of cases}}.
- They are {{list}}.

**Step 4: {{what is true of every remaining case}}.**
- {{case}}: {{reason it is settled}}.
- {{case}}: {{reason it is settled}}.

**Conclusion.** {{What the steps force, chained back to the statement of the Result in one or two sentences.}} ∎

<!-- Add one bracketed sentence if the computer gives more than the hand proof (an exact value, a
sharper bound, the cases left open). Delete it otherwise. -->

({{The computer check below shows that ...}})

## {{An infinite-looking family | Generalisations | What the argument also gives}}

<!--
Rerun the argument with the specific values replaced by parameters, and list exactly the
conditions it used. Delete this whole section if nothing generalises.
-->

The same argument works for any {{parametrised form | wider class}} with {{constraints}}, provided all of these hold:

1. {{condition}};
2. {{condition}}.

**Proof sketch.**
- {{why such objects satisfy the conjecture's hypotheses, including edge cases}}
- By ({{condition numbers}}), {{what is fixed as in Step 1}}.
- {{the reduction and the complete list of cases}}
- These are settled as follows:
  - {{reason}}: {{cases}}.
  - {{reason}}: {{cases}}.
  - The remaining {{cases}} are settled exactly when condition ({{number}}) holds.

<!-- The script sentence and table apply when instances were searched for. Delete them otherwise. -->

`{{search script}}` lists the solutions:

| {{parameter}} | {{parameter}} | {{instance}} | status |
|---|---|---|---|
| {{value}} | {{value}} | {{value, or its size if long}} | proven ({{why the check is rigorous}}) |
| {{value}} | {{value}} | {{value, or its size if long}} | {{what is only probable or unchecked, and which test}} |

So {{what is proven}}, and more follows if {{unverified assumption}}. Whether {{the natural further question, e.g. there are infinitely many}} depends on {{the open question}}.

## How the solution was found

<!--
First person, honest and specific, including dead ends and approaches that failed.
Say what each method contributed. Keep the four items; if one did not happen, say so in it.
-->

1. **Choosing the target.**
   - {{what was tried earlier, what went wrong, and the selection rule adopted}}
   - This paper was posted on {{date}}, {{how long before the work}}.
   - {{Conjecture number}} was attractive for these reasons:
     - {{e.g. limited evidence}};
     - {{e.g. a lemma or structure that makes it testable}};
     - {{e.g. a hint about where it might break or why it should hold}}.
2. **{{Computer experiments | Brute-force search}}.**
   - I wrote `{{program}}` and confirmed that it reproduces the paper ({{what it reproduced}}).
   - It found {{observation}} up to {{bound}}. {{what I did next}}
3. **Reasoning{{ in parallel}}.**
   - {{the question I asked about what a proof or a failure must look like, and the insight}}
   - {{how that led to the conditions, the lemma or the construction}}
   - {{the first concrete success}}
4. **Independent verification.**
   - `{{checker}}` rechecks {{what}} from scratch, {{method}}, without relying on {{the shortcut or lemma used to find it}}.
   - I spot-checked with exact arithmetic: for example, {{one concrete check}}.
   - {{Any later run that finished, and whether it agreed.}}

{{What computation alone would have found, and how fast.}} The reasoning added {{what the computer can't give}}.

## Programs in this folder

<!--
One row per program in the folder, and no row for a program that is not there.
Cover every role that applies:
  search or experiment; direct check from the raw definitions on small cases (validates any
  shortcut); search of the generalised family; independent verification of the main result by a
  different method; a second implementation of that verification.
For a proof with no witness, the checks test each lemma and the theorem on small cases.
Numerical tests support a proof; they are never part of it unless a step says so.
Write any "|" inside a cell as "\|".
If no program was run, replace the table with one sentence saying so.
-->

| file | language | what it does | how to run | result / time |
|---|---|---|---|---|
| `{{file}}` | {{language}} | {{range and test, naming any lemma it relies on}} | `{{compile and run command}}` | {{result}}; {{time}}, {{memory if notable}} |
| `{{file}}` | {{language}} | {{raw-definition check on small cases}} | `{{command}}` | {{result}} |
| `{{file}}` | {{language}} | {{independent verification, and what it is independent of}} | `{{command}}` | {{result}}; {{time}} |

{{Dependencies, saying which script needs which, or "No dependencies beyond the standard library."}}

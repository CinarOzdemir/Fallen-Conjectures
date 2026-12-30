# Sourcing conjectures

## Contents
- Where good targets live
- Crowded areas (high collision risk)
- Search recipes
- What makes a conjecture fragile (the rubric)
- Worked selections

## Where good targets live

The sweet spot is an explicit conjecture in a refereed paper that is 2–10 years old, supported only by computation, and engaged with by at least one later paper that did not resolve it.

- **"Based on our computation" conjectures in number theory and combinatorics.** Look for exact formulas, fixed signs, thresholds and "for all n ≥ N" claims. Phrases to search: "we conjecture", "based on our computation", "verified for", "numerical evidence", "computations suggest".
- **Follow-up verification papers.** A paper that says "we verified Conjecture X up to 10¹¹" confirms that X is credible, cited and open, and tells you exactly how far brute force has gone. Example: Mossinghoff–Trudgian (IJNT 2021) verified Sun's 2016 conjectures to 10¹¹, and the target fell at 5.6·10¹¹.
- **Prolific conjecturers whose claims are explicit and computational**, for example Zhi-Wei Sun. Their papers often state many precise claims checked only to modest bounds.
- **Problem lists and "open problems" sections** of surveys, and community lists such as the *Comparative Prime Number Theory Problem List* (arXiv:2407.03530).
- **The references of a paper about a related conjecture.** Following one paper's bibliography led from Johnston–Leong–Tudzi (2024) to Sun (2016) to the conjecture that fell.

## Crowded areas (high collision risk)

As of late 2026, AI-assisted groups mine some sources systematically and post counterexample papers weekly. A target from these is more likely to be already solved, or solved by someone else while you work:

- OEIS "Conjecture:" comments (mined by datasets such as "OEIS Open", arXiv:2608.11941);
- Graffiti / *Written on the Wall* and AutoGraphiX graph conjectures (attacked by reinforcement-learning and search papers);
- chemical graph index conjectures (Sombor, ABS, …), which get resolved quickly and are usually true;
- Erdős problems and famous named conjectures.

Not forbidden, but check these extra hard. Before choosing a field, skim recent counterexample titles there to see what is being hit:

```
python arxiv_search.py 'ti:counterexample AND ti:conjecture AND cat:math.NT' --from 2026 --titles --max 200
```

## Search recipes

`scripts/arxiv_search.py` takes arXiv's query syntax. Abstracts are TeX, so search for words, not symbols: `abs:Omega` will miss "\Omega(n)".

```
# conjectures with numerical support, number theory, 2018-2024
python arxiv_search.py 'abs:conjecture AND abs:"numerical evidence" AND cat:math.NT' --from 2018 --to 2024 --max 200
python arxiv_search.py 'abs:conjecture AND abs:computations AND (cat:math.NT OR cat:math.CO)' --from 2019 --to 2024
python arxiv_search.py 'abs:"we conjecture" AND abs:"for all" AND cat:math.CO' --from 2020 --to 2024
# follow-up verification papers (gold: credible + cited + open)
python arxiv_search.py 'abs:"verified" AND abs:"conjecture of" AND cat:math.NT' --from 2018
# a specific author's conjectures
python arxiv_search.py 'au:"Zhi-Wei Sun" AND abs:conjecture' --max 100 --titles
```

Then, for each promising hit:

```
python paper_text.py <arxiv_id> --out <scratchpad>/papers      # exact statement + line numbers
python citations.py arXiv:<arxiv_id>                            # cited? by whom?
```

When `paper_text.py` prints the line numbers, read the statement *and* the remarks around it with `sed -n A,Bp`. Remarks like "the case m = 19 seems much more sophisticated" are often the best hint you will get.

## What makes a conjecture fragile (the rubric)

Score each candidate from 0 to 2 on each line. The best targets score high on the first four and have no red flags.

| criterion | why it matters |
|---|---|
| Universally quantified and testable: "for all x ≥ s", "always >", exact formula, fixed sign, explicit threshold | One counterexample settles it. Thresholds that are really the last failure the author happened to see (like s(m) = 4040389) are especially fragile. |
| Evidence only numerical, to a bound that is small in the natural scale | Biases and sign patterns often move on a log x or log log x scale: 10¹¹ is only log log x ≈ 3.2. Exact formulas over digit structure fail at rare configurations far beyond the checked range. |
| Analysable structure | A lemma that gives a fast test; Lucas or Kummer digit conditions; p-adic valuations; a Dirichlet series whose singularities give the main term. Structure tells you where to look and can prove failure even beyond computation. |
| Author hints at exceptions nearby | "Exceptions exist in the even case", "m = 19 seems to change sign": the pattern may be an artefact of small numbers. |
| Credible and cited | The user wants a real target, and a follow-up paper gives you the best bound to beat. |

**Red flags**, which usually mean skip:
- the statement is purely asymptotic ("~", "O(·)", "lim"), so finite data cannot refute it;
- it is an existence claim, which needs a proof of absence to refute;
- it is equivalent to or implies RH-type statements, so failure needs zero computations or linear-independence assumptions;
- it is famous;
- the statement is vague;
- the computation that would be needed is far beyond what was already done, and you see no structural leverage.

## Worked selections

- **Chung's Conjecture 5.2** (`chan-liang/`): the claim gcd B₁(n) = n·p for all odd n was checked to 20000. The paper's own Lemma 3.1 gave a fast digit test, and the author noted sporadic exceptions in the even case. It fell at n = 3¹⁴ + 6, by reasoning about base-3 digits, with brute force confirming. Weakness of that choice: the paper was days old and uncited.
- **Sun's Conjecture 1.2** (`zhi-wei-sun/`): seventeen fixed-sign claims for #{n ≤ x : m | n − Ω(n)} − x/m, checked to 10¹¹ by a follow-up paper. Selberg–Delange gives a main term with phase rotating in log log x, so no fixed sign can last. It fell for all m by proof, and explicitly for m = 3 at x = 559,634,345,838.
- **A rejected candidate:** Johnston–Leong–Tudzi's conjectures on Σ (−a)^Ω(n). An exact limiting-profile formula showed they are very likely true, so it was logged as a dead end. The time was not wasted: their bibliography led to Sun.

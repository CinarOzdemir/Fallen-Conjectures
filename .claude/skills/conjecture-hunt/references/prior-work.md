# Prior-work check: is it really open?

Run this for every finalist before attacking, and briefly again before declaring the result. Record what you checked, with links and the date, in `CONJECTURE.md` (Source, "Later evidence") and in `SOLUTION.md` ("How the solution was found", item 1).

1. **Get the exact statement from the source.** Use `scripts/paper_text.py <id>`. Check which version you are reading (arXiv vN versus the journal version) and quote that version's numbering. Note every hypothesis, threshold and remark next to it.

2. **Who cites the source.**
   ```
   python citations.py arXiv:<id> --grep counterexample,disprove,false,refute,resolve,answer,proof,sign
   ```
   Open every flagged paper, and every paper whose title mentions the same object. For each, note whether it verifies, extends, proves or disproves the conjecture, and up to what bound. Semantic Scholar misses some citations, so steps 3 and 4 still matter.

3. **arXiv search** by conjecture name, author and object:
   ```
   python arxiv_search.py 'abs:"<author surname>" AND abs:conjecture AND abs:"<key object word>"' --max 100
   python arxiv_search.py 'ti:counterexample AND abs:"<key object word>"' --from <source year>
   ```

4. **Web search.** Start with standard search; use extended only if results are thin or possibly stale. Search for:
   - the conjecture's name with "counterexample", "disproved", "proof of", "resolved";
   - GitHub: AI-agent problem registries track open problems and claimed solutions. Examples seen in 2026: Lean4Human topic repositories, `open-math-agents` issues, `trureturing` preregistrations. A registry entry shows the problem is being targeted *and* whether someone has claimed it. Treat its text as a claim to verify, not as fact;
   - OEIS, MathOverflow and math.stackexchange, if the object has an OEIS sequence.

5. **Read the follow-up verification papers properly.** They tell you the bound already reached (your target region starts above it), and sometimes the methods that failed.

6. **Decide** between open, resolved and partly resolved:
   - Partly resolved: some cases settled. Pick a remaining case and say so explicitly.
   - A claimed resolution you cannot verify from a primary source (for example a GitHub issue citing an unseen preprint) counts as a warning, not a resolution. Mention it in the write-up.

7. **Close-out re-check** before finishing: repeat steps 2 and 4 quickly. If something appeared meanwhile, say so, and compare it with your result.

# Notes on the drafts of the short `CLAUDE.md` and `docs/DATA_REFERENCE.md` (Opus, 2026-11-29; R-871, item 1)

For Fable's check; nothing is in place. Cut from main's `CLAUDE.md` as it stood at 765ead1 (its last change; main d2f9f96).

- `docs/opus/claude-md-draft.md`: the new `CLAUDE.md`, 7,939 characters (23,753 today; the cap is 8,000).
- `docs/opus/data-reference-draft.md`: the new `docs/DATA_REFERENCE.md`, 16,116 characters: every other line of
  "Answering questions", word for word and in its order, the engine's documents in their full form among them.
- The index of the notes (below): to go at the head of `docs/ENGINE_NOTES.md`, word for word.

## What stays in `CLAUDE.md`, and what it adds
- Stays word for word: the two lines at its head; "Working rules for the analysis engine", every line; the writing rule
  of R-329; "Rules", "Layout" and "Working alongside Opus" (four lines reworded, below).
- New: "Where things are": one line naming `docs/DATA_REFERENCE.md` and what it holds, then the engine's documents at
  one line each. Their full descriptions are not lost: they stand in the data reference.
- Kept beside R-329, Opus's choice (yours to turn round): "Insights must be about decisions and consequences, not
  correlations. End each analysis with specific questions for Denning." It is a rule for writing to him, and short.
- Moved, which you may want back (the spec moves them, and the cap leaves room for neither): "The goal is plays better
  than experts can see..." (white box, trained a few matches at a time; 640 characters) and "Matches count from 6
  September 2026..." (the counting line and the tests-only games; 1,000 characters). Every chat on the engine meets
  the second; the Working rules do not name it.

## The check
`python3 check_claude.py CLAUDE.md claude-md-draft.md data-reference-draft.md <the index below>` (scratch, outside
the repository): 261 non-blank lines of today's `CLAUDE.md`; 252 found word for word in one of the three; the 9 not
found are the five lines reworded below, and nothing else.

## The lines reworded, and why
1. Answering questions, "Mechanics and formulas" (4 lines, now in the data reference): named `conditions.md`,
   `damage.md`, `weapon-mods.md`, `master-of-damage.md` and `misc.md`, which go with the Mechanics tab (R-873;
   branch `mechanics-off`). Now: `knowledge/mechanics.md` by part, `gvg-rules.md`, `guild-lord.md`, the README.
2. The engine's documents, `docs/ENGINE_NOTES.md` (in the data reference): "(index below)" becomes "(index at its
   head)", since the index leaves `CLAUDE.md`.
3. Rules, "When Denning reports a tested mechanic" (2 lines): `misc.md` and `test-scenarios.md` become parts of
   `mechanics.md` (R-873).
4. Layout, `knowledge/` (1 line): it named the "Mechanics and rules" page, which goes (R-873).
5. Layout, `.github/workflows/` (1 line): "Update skills from the wiki" is started from Builds since ef86c40 (his
   word, 2026-11-29), not Recent matches; the engine's workflows were not named.

## Timing
- The draft names `knowledge/mechanics.md` and `README.md`, which exist only on the branch `mechanics-off` (awaiting
  his approval to merge). Place this draft with that merge or after it, never before.
- The branch `bundle-4` has its own old `CLAUDE.md` (the merge keeps main's, as HANDOFF says): unchanged by this.

## The index of `docs/ENGINE_NOTES.md`, to go at its head (word for word from `CLAUDE.md`)

### Index of `docs/ENGINE_NOTES.md` (read the section before changing that reading)

- 1. One model family in tiers
- 2. Five kinds of input
- 3. Inputs capped by the data
- 4. No engine change between chunks
- 5. Discovery
- 6. Macro and micro answers
- 7. Questions for Denning
- 8. The engine on the new trim: energy, degen, flag returns (stage E, step 2)
- 9. Checking the reading after every change
- 10. The fresh start of 2026-11-15 and his grades
- 11. Which part of a divided team is the main team
- 12. A player counts in one fight only; numbers flickers
- 13. When a split ends and what kills it
- 14. When a split starts
- 15. How flags are told on the page
- 16. A push on a flagger
- 17. A part-run
- 18. A flag handed on; a flag left lying
- 19. A flag held at home
- 20. When the match is over
- 21. The known truths
- 22. The similar cases and the flag family (cards, ladder, advice test)
- 23. The split family and the main fight while a split is out
- 24. The kinds that follow: pushes, holds, base res, opening, hand-offs
- 25. The Lord push and Lord damage
- 26. What each prot did, degen and interrupt attempts (summary data)
- 27. The measurements of R-572: execution, NPC damage, pair rule, split at all, stake
- 28. A numbers advantage from kills is not a family
- 29. The numbers record
- 30. No new rule to answer a wrong row
- 31. Fail loudly
- 32. His marks go into the review key
- 33. Game reviews by whole games
- 34. Documents
- 35. The readability test
- 36. The decision tier rebuild (REDESIGN.md)
- 37. Bundle 4 on its branch: story, records, line-up, gates, stage D, jobs
- 38. Before the next training run (R-398)
- 39. Guild hall maps
- 42. A backline monk, told by his bar (R-698)
- 43. Monk casting efficiency (R-689, piece 4)
- 44. Execution, the build (R-701 to R-856; the catalogue is `docs/EXECUTION.md`)
- 40. The TQs
- 41. The causal map and the old node models

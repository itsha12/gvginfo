# Readability test, 2026-11-29 (morning): result

Run again by Opus after the second trial (ENGINE_NOTES section 35). A fresh session that had not seen the build read
five files alone: `knowledge/model.md` as `modelpage.py` writes it at `bundle-4` cf2e024 (the branch's own copy is from
2026-11-24 and lacks 7d91def's page fixes), the trial's families section (`section.md`, run 46269439967), six Flag
advice cards (main's `flag_cards.json` at d8bf5e8, the first two cards of the first three games), main's
`execution_rows.json` (Men v Crew, the first two groups), and the match report's file for Men v Crew made by the
exporter at `match-report` 72a0e08. Same instructions as on 2026-11-28.

**Verdict: does not pass, but much closer: about 70% reads cleanly (a third on 2026-11-28).** Gone since then: the
advice is now said in every test; both looks have their verdict; the runner classes agree; units on the cards; the
death sums add up; team deaths match the players'. Opus checked each claim below against the files.

## Not faults (the test's own set-up)
- The report's flag moments differ from the cards in price and verdict (play 241: card +17.8, report +22.5): the
  exporter was tried on the development set alone (82 matches), so its similar cases and prices are fitted on 82, the
  cards' on 564. On the full run they will be the same. The report's date (2026-10-03, `recent.json`, the site's) and
  the cards' (2026-10-02, the engine's UTC start day) differ: the report keeps the site's, as the Recent matches row.
- `up_after` is whose next flag is up the field, not who is ahead (the reader took it for the lead); the page says
  "X's next flag is already up". The match report file's fields are read by the page, which names their sides.

## Faults, most important first
1. **Fable, cards (`cases.card`)**: "What followed, 180 s on" names their flag going in or back after the 180 s (play
   at 4:53: "Men's flag in at 11:36"; play at 12:23: "returned, 17:14"). Either say "after the window" or cut it.
2. **Fable, model page glossary**: flag lead "seconds the team is ahead"; the cards and report give it in flags (the
   tally of R-408). Waits for (c) only if the old kinds' flag lead really is in seconds: then say both.
3. **Fable, execution rows (`review.py execution`)**: `faults` is the record's count, not the lines shown (Mesmer 2:20:
   4 against one miss line; 3:41: 4 against two). The group line "Crew killed with 4 of its 15 spikes" where three of
   Men died in 0:00 to 3:13; its damage figures read swapped (Men 82 a living player a 10 s, Crew 17, yet Crew made
   every kill). Ranger 2:04: "212 in 0.5 s, most of the 186 health he had" (212 is all of it, and more).
4. **Fable, card at the edge**: HC's card 2: "Second look, 30 s in, still nobody sent" where the runner went exactly 30 s
   later.
5. **Fable, model page, old node models (waits for (c))**: Lord damage acts on "healing on own pit NPCs and Lord", then
   calls it a reaction; fight outcome's "players within one spike, own minus enemy" against the win model's "enemy
   minus own"; the carrier's seconds to the stand is execution in one node and state in two; flag answer's "enemy
   deaths during the answer" reads backwards untagged and is a fix; "Control received (... on the runner)" in nodes
   with no runner; "who is winning the fight" no unit; the win model "33 variables in use", 20 listed.
6. **Fable, families section**: a family's case count is not the sum of its tests (splits 1,950 against 1,831 in its
   four tests; opening 1,122; flags 5,690); "a flag in hand" in the flag family's title has no test (held, R-554);
   play for 28:00 "-1.0 (-1.8 to -0.3; reads backwards)" where the rule elsewhere says "worse"; the floor for "too few"
   not said (30 a side); "he graded Classic" names nobody.
7. **Opus, match report**: a pact kill's two deaths can land in "Deaths outside the key moments" apart; `stand` holds
   "Run again, or not?" on a run-again card (the page already leaves it out).

## What passed
The families section's figures (every advice split sums to its clear count; the 14 better, 31 no clear difference, 15
too few tally); every card's similar-spots gap and its chance before, change and after; base res and boost timings
across cards and report; every death's Sum line; the death penalty's maximum health; the report's team deaths; on the
model page, supported or rejected against twice the spread throughout, and every node's rows, cases and score.

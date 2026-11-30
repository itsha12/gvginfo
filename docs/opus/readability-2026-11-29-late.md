# Readability test, 2026-11-29 (late night): result

Run by Opus after the fifth pass of words (HANDOFF "Next" 1; ENGINE_NOTES section 35), narrow, as HANDOFF asked, with
no run of the engine. Read from main at 6066c42 (engine `bundle-4` 6de1048): `data/model/flag_cards.json` (63 cards)
and `data/model/execution_rows.json` (the three games: Men v Crew, RACK v hdm, Men v NwAy), only what this pass changed
against the fourth pass (main 36aa454): 28 strings in the cards (9 heads, 18 `changed` notes), 120 in the rows (79
death lines, 39 texts) and four new sentences in the rows' `about`. The reader was this Opus session, which had not
seen the build but had read the night test's report, so it knew where the last faults were.

**Verdict: passes on what this pass changed, in this reader's view; four small faults in the words, none moving a
play, and none, in Opus's view, a reason to hold the merge (his call, R-886).**

## Fixed since the night test (checked)
- Night fault 1, overkill: every one of the 31 sums with every part in the record now says "the last damage went N
  past nought (overkill)", and N agrees with the sum in all 31 (health at the start + healed + given back - landed).
  Every "would have saved" and "not enough" in those deaths agrees with N (closest: 24:00 the AoB Derv, a shield's
  104 against 101, saves; 7:26 RACK's Mesmer, Patient Spirit's 35 against 39, "4 short").
- Night fault 3: every `changed` note's "is now" agrees with its card's reading (32 notes with a reading checked;
  옷옷옷옷 v RACK 2:13 now "the data favours holding off", as its card says). Only one card has no reading (Men v hold
  17:53, "an unusual spot"), and no note claims "no reading" any more.
- Night fault 5: "Crew's Mesmer's Shadow Shroud was on him" reads right; "Attempted, failed: a Blessed Light begun
  ..." with the `about` saying the replay does not name who began it; "the start of the damage" in place of "its
  start" (used only on deaths with no spike, "the first big hit" only on spikes); the heads' "against the N health he
  had as it began"; the `about` now says why a head can hold less than its Sum (27:06's 151 against 199).
- Night fault 6's boost: every head with the other team's cap seconds later now says "(lost to that cap)" (9 heads, none
  missed).
- Night fault 7 (Opus's): the report's opening moment now runs to the last of both teams' first flags, as the rows'
  group does (`match-report` fae6b19). Not yet seen in a file: it takes effect at the exporter's next run, on the
  rebuild's plays file. The page shows the words, not `t1`, so nothing on screen changes meanwhile.

## Faults, most important first (all checked; words only)
1. **Fable, rows: no figure to check a verdict against where the replay missed a part.** The `about` says each "would
   have saved" or "not enough" is counted against the overkill figure, but a Sum with health or damage "not recorded"
   carries no such figure, so its verdicts cannot be checked by a reader. Four deaths, about 17 verdicts: RACK v hdm
   5:20 the 8 Monk, 6:15 the Mesmer (Shielding Hands' 17 "not enough" while 34 and more save), 7:07 the Prot (an
   interrupt's 40 saves), 7:44 the 7 Monk. Suggest the Sum say what a prot or a heal had to make up there too, or the
   `about` say how such a death's verdicts are counted.
2. **Fable, rows: 27:20 Men v Crew, the 8 Monk, the line's reason against its Sum.** The Guardian line now says the
   save is not told because "by the replay's record he was at nought before the second he died", but its Sum gives the
   other kind ("did not record 37 of the health he got back ... and 49 of the damage he took", which balances:
   209 + 518 + 37 - 715 - 49 = 0) and not the "these parts come to N under nought and reach it before the second he
   died" that the other five such lines carry (Men v NwAy 4:35, 5:15, 14:55, 15:09, 15:23). One of the two to match.
3. **Fable, rows (tiny): 12:06 Men v NwAy, NwAy's Stand Mes.** 227 + 99 - 284 = 42, the Sum says "41 of the damage he
   took": rounding, one point.
4. **Fable, cards (small): HC v Team 10:23** (https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map).
   "HC holds the stand (Team caps 1 s later, HC caps 4 s later), boost in 39 s (lost to that cap)": two caps, and
   "that cap" reads as the last named, HC's own, where it is Team's cap that takes HC's boost.

## Not raised (his word or held)
"Flags level" at 옷옷옷옷 v RACK 1:41 and 2:13 (the tally fault, R-889); "blocking nothing" under Success (R-888); a
death under a situation it took no part in (now said in the `about`).

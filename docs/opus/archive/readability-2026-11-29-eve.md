# Readability test, 2026-11-29 (evening): result

Run again by Opus after the pass of words (ENGINE_NOTES section 35; HANDOFF "Next" 1). A fresh session that had not
seen the build read five files alone: `knowledge/model.md` as `modelpage.py` writes it at `bundle-4` de6fae0 (not
committed); the families section (`learning.py families --strict` at de6fae0, on the third trial's files); six Flag
advice cards (main's `flag_cards.json` at de6fae0, the first two cards of the first three games); main's
`execution_rows.json` (Men v Crew, the first two groups); and the match report file for Men v Crew, written by the
exporter (`match-report` 52e354f) on a plays file of de6fae0 (`moments.py all` in the chat: 524 matches, 24,570
moments, 0 errors; the third trial's winchance; 519 files, `reports` e7adb68). Same instructions as before. The
report page reads the new file with no script errors.

**Verdict: does not pass; about three quarters reads cleanly (two thirds this afternoon, 70% this morning).** The
families section passes whole (all 60 tests: parts add to "clear", verdicts match their 90% ranges, "too few" under 30
a side, the tally 14 / 25 / 1 / 20). Fixed since the afternoon and not raised again: morale against deaths (the reader
found -60 is four deaths and the pact death, as R-884 says); the fault counts (rows, head and report agree: 11 deaths
with a fault, each death's count equals its fault lines); the 12:23 verdict's two comparisons; "+0.0"; "(120
cases)"; 90% ranges; energy pairs; "Crew's Mesmer's Shame".

## Not faults (the test's own set-up, or checked and wrong)
- The rows' group 3 (3:38 to 4:32) "Crew killed 3 with its 3 spikes" with two deaths shown: the Prot at 4:05 and the
  Paragon at 4:13 are in group 4 (4:01 to 4:18), which the sample left out. The groups' windows overlap.
- "7 v 8" at 2:22 and "6 v 8 from 3:50": the reader assumed no resurrection. The replay has Men 8 alive at 2:20 and
  at 3:10, so the Ranger and the Mesmer were brought back by a skill; the counts are right. (The rows and the report
  never say a player was resurrected, which is why it looks wrong: a small point, below.)
- `up_after` ["Men"] when Crew gained: it is "whose next flag is already up the field", which the page says.
- The report's date against the cards' and rows': known.

## Faults, most important first
1. **Fable, cards: a verdict where the held-out test shows no gain (checked).** Every card's similar-spots line ends
   with the team's verdict at 180 s ("Team held off: against what the data favours"). The families section's tests
   for their run at 180 s are "no clear difference" (+0.5, -1.5 to +2.3 read at 15 s; +0.8 read at 30 s); only 60 s
   read at 15 s is "better". The card's own text never says it is a reading, not advice; only the file's `about` does
   (CLAUDE.md: say so whenever a verdict is shown). Suggest the card carry it, or the verdict follow a horizon whose
   test is "better".
2. **Fable, cards: the chance of winning without its cause.** Men v Crew 4:01: Crew 8 v 6, holding the stand, ahead
   by 0.5 flags, Men at -60 morale, and "Crew's chance of winning 32%". It is team strength (Men started at 84.3%), but
   the card does not say so. Suggest the strength gap or the chance at 0:00 in "The spot".
3. **Fable, cards: the flag lead's change (not checked).** 4:01: Men's flag is returned at 4:18, Crew holds the stand,
   and "flag lead change -0.58 flags for Crew" (4:53: -1.04). A player cannot tell what moved the lead when nobody
   capped. Say what moves it (the tally of R-408), or check it. The model page's lead in seconds (as before, (c)).
4. **Fable, death lines (checked).** "Enemy good play: the Mesmer put the Shadow Shroud on him" (3:41; and at 2:20
   "the Mesmer had Shadow Shroud on him"): the other team's player without its name, which de6fae0 gave the trigger
   line only; it reads as Men's dying Mesmer. "Success: Prot cast Shield Guardian ... blocking nothing" (2:04): a
   success that did nothing. "Attempted, failed: Blessed Light (cancelled)" names no caster. 27:20: "49 less than the
   parts give, taken in the order they landed" still cannot be read by a player (209 + 518 - 715 = 12): say what is
   left over in game terms or leave the figure out. Role labels "Air Ele 2", "Monk 5 (WoC)" are not in the rows'
   `about`. A resurrection by a skill is never said (see "Not faults").
5. **Fable, Deep Wound in the sum (a mechanic question, not checked).** 2:04, the Ranger: "186 health of 565 ... 100
   from Deep Wound" counted as landed. The reader holds that Deep Wound lowers the maximum only, so at 186 of 565 it
   costs no health, and without it the sum is +95. EXECUTION.md's health model takes it from health and gives it back
   as it ends ("the sum balances only so"); if that is the tested mechanic, the row should say so. With "Nothing
   missed" beside it, as this afternoon (the reason is not in the record).
6. **Fable, model page (wait for (c); as before, in short).** Lord damage's "What to act on" lists healing on own pit
   NPCs (called a reaction on the next line) and an "of which healers" with no parent; "players within one spike" own
   minus enemy (fight outcome) against enemy minus own (win model); new: input counts one over the listed inputs
   (power play 25 against 24, run outcome 23 against 22, run defence 22 against 21, by the reader's count); group
   labels that do not fit ("on the runner" in power play, split effect and collapse; "Scoreboard" holding who is
   where); the carrier's seconds to the stand execution in one node and state in two; backwards curves listed to act
   on (casts while Dazed, split size, enemy deaths during the answer; a longer way to the stand with a faster
   capture); collapse timing's "-1537.9" s; the win model's "33 variables" with 20 shown; "flat" with importance 0.174.
7. **Fable, small.** The 4:01 card has no second look and does not say why; game 1's first card "sends a runner"
   without the class; "damage a living player of its own every 10 s" (say "per living player, per 10 s"); "Read from
   the defending team's:" wants "side"; at 2:04 a 0.5 s burst is "too fast" where other rows put the line at 0.45 s.
8. **Opus, report file:** its fields (`at`, `occ`, `over_by_then`, `lone_deaths` holding the pact pair, bars as skill
   ids) are named on the page, not in the file. Not changed: nobody reads the file but the page.

## What passed
The families section whole; the six cards' gaps, changes in chance, calls against their times, boost and flag times
across cards; morale (Men -60 is four deaths and a pact death, -90 six; Crew +80 eight boosts); Men's 15 deaths in the
rows and the report, per player too; `with_faults` 11; every "would have saved" against its margin; the report's
moment chances against its series (68.2 to 48.7, 19.5); the 27:06 sum; the model page's caps and most input counts.

# Readability test, 2026-11-29 (night): result

Run again by Opus after the fourth pass of words (HANDOFF "Next" 1; ENGINE_NOTES section 35). Limited, as Fable asked:
the families section passed whole this evening and the model page waits for (c), so neither was read again. A fresh
session that had not seen the build read three files alone: six Flag advice cards (main's `flag_cards.json` at
fd84362, the first two cards of the first three games, as before); main's `execution_rows.json` for Men v Crew, all
six groups (two before); and the match report file for Men v Crew, written by the exporter (`match-report` fd3135e,
which now carries the cards' new words: the chance at 0:00, a late runner named, the "No second look" note) on a plays
file of fd84362 (`moments.py all` in the chat: 524 matches, 24,570 moments, 0 errors; the third trial's winchance; 519
files, `reports` 0951ca1). The page reads the new file with no script errors. The reader was told what he has ruled
(R-885, R-886, the flag lead's tally) and the open question on "blocking nothing".

**Verdict: does not pass; about three quarters reads cleanly, about 85% once fault 1 is fixed.** Every fault is in the
words: no fix below moves a play. Fixed since the evening and not raised again: the card's chance with its chance at
0:00 (4:01, "32% (16% at 0:00)"); the 4:01 card's missing second look now said why; a late runner named; "per living
player of its own, per 10 s"; "Crew's Mesmer" named in "put the Shadow Shroud on him".

## Faults, most important first (checked unless marked)
1. **Fable, rows' sums: overkill is never said.** The rows' `about` gives the rule "health at the start + healed +
   health not recorded - landed - damage not recorded = his health at the end (nought on a death)". Twelve of the
   fourteen sums in Men v Crew go under nought and say nothing of it: 0:42 the 7 Monk, "265 health of 540 ... 412
   landed ... 132 healed" (-15); 2:04 the Ranger (-5); the rest -4 to -101. It is the last hit's overkill, but a
   reader has to work that out, and every "would have saved / not enough" figure rests on it (each agrees once he
   does). Suggest the sum say "(N past nought)", or the `about` say the last hit is counted whole.
2. **Fable, 27:20 the 8 Monk: "the sum does not balance" where it does.** "Guardian would have stopped 96 damage;
   whether that would have saved him is not told: the sum does not balance." The Sum beside it, with the health and
   damage the replay did not record, comes to nought: 209 + 518 + 37 - 715 - 49 = 0. Say why the save is not told in
   the line's own terms (the replay missed too much to tell), as the "Sum:" line now does.
3. **Fable, cards: a `changed` note against its card.** 옷옷옷옷 v RACK 2:13 (RACK decides): `changed` says the first
   look's reading "was 'no clear difference' and is now 'no reading'", but the card has a reading ("the data favours
   holding off ... by 5.6 win points") and the verdict "the answer the data favours". One of the two is stale.
4. **Fable, cards: the flag lead "level" at 1:41 and at 2:13 (not checked).** 옷옷옷옷 v RACK: at 1:41 RACK's Hammer
   sets off; at 2:13 RACK's flag is 2 s from going in and both cards say "flags level". By the `about` (a flag counts
   for as much of its run as it has behind it) the lead should have moved. It may be 옷옷옷옷's own flag moving too.
5. **Fable, death lines (small).** "Enemy good play: Crew's Mesmer had Shadow Shroud on him from -0.7 s to 0.3 s after
   the first big hit" (2:20; and 24:00) reads as the Shroud on Crew's Mesmer; 3:41's "put the Shadow Shroud on him"
   reads right. "Attempted, failed: Blessed Light 0.5 s after the first big hit (cancelled)" still names no caster
   (2:04; 3:41; 27:06's "Spirit Bond 3.8 s after its start", where "its start" is unclear). The head "212 in 0.5 s,
   more than the 186 health he had" (2:04) reads as the burst alone killing him where 131 was healed in it and Deep
   Wound and degen did the rest (27:20 the same). 27:06's head "151 landed" against its Sum's "199 landed (151 in
   hits, 48 from their NPCs)": the head leaves the NPCs out without saying so.
6. **Fable, small (not checked).** 26:48 the Prot listed under the back-door split though not in it; the Lord play's
   "keeps 4" at 27:11 with three of Men's dead since 26:48 (a resurrection may explain it); cards at 2:13 and 11:32 give
   "boost in 32 s" where the other team caps 2 or 4 s later. The "blocking nothing" success: his open question.
7. **Opus, report file:** the opening moment's `t1` is 1:47 where its words run to 3:13 (the rows' group ends at
   3:13). Not changed yet: the page shows the words, not `t1`. The report's date against the cards' and rows': known.

## What passed
Men's 15 deaths and the 11 with a fault in the rows and the report, per player too, every death's fault count against
its lines and "Missed:" lists; every group's "killed N with its N spikes" against the deaths in its seconds (the pact
death left out); morale (Men -60 at 4:01 is four deaths and the pact death, -90 six; Crew +80; RACK -15 after one
death); base res times in all three files; Crew's boost times across cards and moments; every flag time across cards
(the 11:32 and 11:36 cap, the 12:23 and 12:26 cards); every change in chance against the series, and every "by X win
points" within 0.1; every "would have saved / not enough" against its margin once overkill is worked out (24:00 104
against 101 saves, 26:48 33 against 52 does not); Deep Wound's 100 used the same way throughout.

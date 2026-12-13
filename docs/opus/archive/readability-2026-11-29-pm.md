# Readability test, 2026-11-29 (afternoon): result

Run again by Opus after the third trial (ENGINE_NOTES section 35). A fresh session that had not seen the build read
five files alone: `knowledge/model.md` as `modelpage.py` writes it at `bundle-4` 0ed4b7f; the third trial's families
section (`section.md`, run 46294479726); six Flag advice cards (main's `flag_cards.json` at 6881960, the first two
cards of the first three games); main's `execution_rows.json` (Men v Crew, the first two groups); and the match report
file for Men v Crew written by the exporter today (`match-report` 97f6fbe, on the trial's plays). Same instructions as
on 2026-11-28 and this morning.

**Verdict: does not pass; about two thirds reads cleanly (70% this morning, a third on 2026-11-28).** The families
section is nearly clean. Fixed since the morning and not raised again: "most of the 186" (now "more than"); the
second look's words; the cards' "goes in later" wording. Opus checked every claim below against the files; claims
that were the test's own set-up are listed apart.

## Not faults (the test's own set-up, or already known)
- The rows' group 3 "Crew killed 3 with its 3 spikes" shows two deaths: the third and fourth (Prot 4:05, Paragon
  4:13) are in group 4, which the sample left out (two groups were sent). Groups are numbered by situation, so 1 then 3.
- The report's date (2026-10-03) against the cards' (2026-10-02), and their two engine labels: known (this morning).
- The section's "521 matches" against the model page's "506": the old node models were last trained on 506.
- "A split of four or more, 90 s on: +5.0 points (90% +0.0 to +10.0): better": the range is +0.016 to +10.01, above 0,
  so the verdict is right; one decimal shows it as +0.0. A display point (below, Fable's).

## Faults, most important first
1. **Fable, cards: morale against deaths (checked counts; cause not found).** Men v Crew, the card at 4:01: "Men -60
   (the eight summed; a death is -15)". By then Men have five deaths (0:42, 2:04, 2:20, two at 3:41), which is -75;
   at 4:53, seven deaths and "-90" (-105). Either the morale reading misses a death (the pact kill at 3:41, or a
   death and its res in the same base res), or the card's rule sentence leaves something out. Engine reading: yours.
2. **Fable, counts of faults (checked).** The rows count only "Missed" and "Late" lines (`review.py execution`); the
   report counts every fault line it shows (shield set, trigger fault, positioning, cast into an interrupt: his word
   for the report, 2026-11-29 midday), so Men's 7 Monk at 0:42 is 4 in the rows and 6 in the report; the AoB Derv at
   24:00 is "Nothing missed" in the head (the engine's) and 1 in the report (a shield set line). The engine's head
   says "Missed:" of missed chances only. Opus's suggestion: the rows and the head count every fault line, as the
   report does; or the head says "Missed chances:" so the two words differ. The rows' `with_faults` (10) against the
   report's eleven deaths with a fault is the same cause.
3. **Fable, the model page's flag lead in seconds (as this morning).** The glossary and the win model give flag lead
   in seconds; the cards and the report give it in flags (R-408's tally). Waits for (c) only if the old models' lead
   really is in seconds: then say both units and which is which.
4. **Fable, a verdict beside its own figures (the report's card, 12:23, Crew: run again or not).** "no clear
   difference (0.4 win points, -2.0 to +2.9). Crew held off: against what the data favours." The 0.4 is the gap of the
   two best answers; holding off is 5.3 below the best. The reader cannot tell which comparison each half speaks of.
   Say "the two best answers: no clear difference; holding off: 5.3 below the best, against what the data favours".
5. **Fable, death rows' names and pairs (checked).** "The Mesmer" is Crew's in "into the Mesmer's Shame" and Men's in
   "Mesmer threw Power Spike" in the same row (0:42); the dying Mesmer at 2:20 is "Mesmer available to cast" without
   "himself"; "Prot" as a player reads as a skill ("Prot available to cast"); "sufficient energy (56 to 56)" and "(30
   to 51)" are never explained (least and most energy in the window, gvg.report's model). Suggest the team on every
   other player's role ("Crew's Mesmer"), "himself" always, and "energy 30 to 51".
6. **Fable, death sums (checked one).** 27:20, Men's 8 Monk: "Sum: 209 health of 550; 715 landed ...; 518 healed; 49
   less than the parts give": 209 + 518 - 715 = 12, so what the 49 is the difference of is not said. 27:06: the head's
   "kept at or under 225 health from 27:02" against the sum's "241 health" (the sum starts before the first hit,
   7d91def). The 2:04 Ranger counts 100 from Deep Wound as landed with "Nothing missed", though a Deep Wound left on
   him is a missed chance where a removal was ready (it was not: say so in the row).
7. **Fable, model page, old node models (wait for (c); as this morning, in short).** The runner class read as a scale
   against the glossary's "one reading per class" (the run nodes, "peaks around 7"); "What to act on" lists reactions
   and the other side's inputs (Lord damage's healing on own pit NPCs; kill conversion's target healers; flag answer's
   enemy deaths and fastest answer); fight outcome's "own minus enemy" against the win model's "enemy minus own"; run
   defence's "enemy snares against own speed"; split answer's nearest defender reads backwards; pit NPC loss and Lord
   damage with one row definition and different row counts (50,165 on 504 matches, 56,335 on 485); a win model input
   with importance 0.174 and direction "flat"; Mobility execution in one node and state in two; the worked example
   in "How to read the tables" (-28.8 / +27.9) not matching the fight outcome table (-31.5 / +30.4).
8. **Fable, families section and cards (small).** One decimal makes a range above 0 read "+0.0" (split of four, 90 s);
   "(120 cases)" on every card's similar spots with no word for what it counts; the cards' ranges not said to be 90%;
   the opening tests numbered 3, 4, 1 with no 2; "at 5:00" not said to be the match clock; "the minute before ...
   already differed, -1.9" with no unit; "add one 1" and "-dirty" unexplained.
9. **Fable, card at 2:13 (옷옷옷옷 v RACK).** "main fight RACK 3 v 옷옷옷옷 8" while 옷옷옷옷's 8 Monk has just set
   off running and the two groups stand at the stand and in 옷옷옷옷's own pit: the glossary leaves runners out of a
   main group; check whether the 8 counts him.
10. **Opus, match report (fixed, `match-report` 52e354f, files `reports` 83407c3):** a pact kill's change in win
    chance was added twice where both deaths carry the one reading (Men v Crew 3:41: -10.0 where the line falls 5.0;
    351 pact kills, 33 with two different readings still added); a player's build label ended in the family's
    professions (Blessed Light Mo/A on a Mo/W; Hundred Blades W/Rt on a W/A): now the player's own. Not fixed, the
    page's to say: which team `start_chance` and the series are (the first team's: the page draws the line under
    that team's name), `swing` in the deciding team's sign, `lone_deaths` holding a pact death beside its cause (the
    page shows them as one event); the page names them, the file does not.

## What passed
Every advice breakdown in the section adds to its "clear in" figure; the test counts by family (16, 12, 12, 12, 8)
and the tally (14 better, 25 no clear difference, 1 worse, 20 too few); the floor of 30 a side; the old kinds' case
counts against the model page; boost and base res times across cards and report; each player's deaths and the team's
15; most death sums and every "would have saved" checked; the cards' gaps and chances before, change and after;
Crew's card chances as 100 less the report's series; supported or rejected against twice the spread throughout.

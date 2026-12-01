# Readability test, 2026-12-01: round 1's checkpoint (result)

Run by Opus at round 1's checkpoint (ENGINE_NOTES section 35; HANDOFF "Next" 3) on `knowledge/model.md` as the Train
batch wrote it (run 46674645824, main 520e408). The reader was a fresh agent given that one file and nothing else (no
repository, no rulings, no engine). Its own words follow, unedited, after Opus's reading of them.

**Opus's reading:** passes with faults. Seventeen parts: 2 explained whole, 14 explained with a term or figure missing,
1 not explainable. None of the faults moves a play; all are in the words `modelpage.py` writes (Reading's lane, a word
pass at round 2's checkpoint, R-903). Opus checked the reader's two largest:
- **The "fails" rows with a clear range** (a prot stripped before the first big hit, +10.4, +5.0 to +15.5; an
  interrupt ready and the skill went off, +4.6, +1.1 to +8.3): the run's log shows why: they are right in 7 and 8 of
  the 10 groups of matches, and a check passes only in 9 or 10. The page does not print the groups column, so the
  rule cannot be followed from the page. The fix: print the groups beside each verdict.
- **"64,450 results" in the deaths model** are the moments followed by a death in the next 10 s (one death counts in
  every moment of its last 10 s), not deaths. The page should say so.
- **1,012, 1,011 and 1,009 matches:** read, in the deaths model, in the win model. The page gives no reason for the
  difference (Opus has not looked for it either); it should name the matches left out and why.


**Verdict: passes with faults.** One part (the interrupt-on-a-burst row) cannot be explained from the page. Most other parts can be explained, but each has at least one undefined term or a figure that does not fit.

All counts on the page were checked. The 60 family tests come to 18 + 28 + 4 + 10. In every row the Advice counts add up to the Matched denominator. The "too few to call" rows are exactly the rows with fewer than 30 matched cases.

## Parts

| # | Part | Mark | One-line reason |
|---|---|---|---|
| 1 | Intro ("The model: structure") | PARTLY | It says "nothing else is fitted", yet the stand-in is called "a small model". "which it reads" has an unclear "it" |
| 2 | How to read this page | EXPLAINED | better/worse/no clear difference/too few are all defined |
| 3 | Glossary | PARTLY | The flag tally's 0.35/0.8/1.3/1.7 scale, "lead in aggressiveness" and "R-904" are not explained |
| 4 | Families: summary line | PARTLY | "graded Classic", "known truths" and "plays" (as a count) are not defined |
| 5 | The flag family | PARTLY | "without the flag only held at home" is not defined. It is unclear what the "15 s / 30 s" are measured from |
| 6 | A numbers advantage | PARTLY | "fall to footmen", "run a flag for a backup" and "players on the way" are not defined |
| 7 | The answer to a split | PARTLY | "add one", "mirror" and "fewer than the split" can only be guessed |
| 8 | The main fight while a split is out | PARTLY | "fall to footmen" again. The rest reads |
| 9 | The opening | PARTLY | "hold it 15 s or more" at the stand is not defined. It is unclear whether 5:00/8:00 is the decision time or the read time |
| 10 | Families total line | EXPLAINED | 18/28/4/10 adds up to the 60 rows |
| 11 | Execution intro | PARTLY | The pass/fail rule is clear, but two rows break it. "waits" points to another document |
| 12 | On the spikes and bursts | PARTLY | Shadow Shroud is called "the attack's good play" without saying whose skill it is. R-numbers are not explained. One "fails" row contradicts the rule |
| 13 | The interrupt on a burst on a hurt player | NOT EXPLAINABLE | 26% against 26%, a difference of +4.6 whose range lies wholly above 0, "should kill more", "not a fault", yet "fails" |
| 14 | Kept in danger | PARTLY | "kept in danger" is not defined |
| 15 | The deaths model | PARTLY | Its "64,450 deaths" does not fit the execution totals. The sign of enemy interrupts is unexplained. "AUC" is not glossed |
| 16 | The win model | PARTLY | 33 variables are claimed but 20 are listed. No row is marked "a reaction". There are no curves. The pit row has a "-" direction |
| 17 | What waits | PARTLY | It points to docs/REDESIGN.md. "discovery of new variables" is not defined |

Counts: EXPLAINED 2, PARTLY 14, NOT EXPLAINABLE 1.

## Explanations

1. **Intro.** The engine answers two questions about a moment in a match. Macro: was the team's decision (run a flag, answer a split, push) the one that did best in the most similar moments of other matches? Micro: why did a kill attempt land or fail? There are two statistical models beside them. One gives each team's chance of winning, the other the chance that each player dies in the next 10 seconds.
2. **How to read.** Each test compares teams that followed the advice with teams that did not, on matches the advice never saw. It is "better" when the 90% range of the gain lies wholly above zero, and "too few to call" under 30 cases on a side. A reading counts as advice only once its test reads better.
3. **Glossary.** Every decision is priced in "win points", the change in the chance of winning (0 to 100). That chance comes from the "stand-in", a small model built from seven quantities: strength gap, flags, death penalty, morale boost, pit NPCs lost, Lord health and the Lord-damage lead. The terms for the flag lead, morale, the stand and the boost clock, time down, the main group, spikes (400+ damage in 3 s) and distances are defined in game terms. The flag-tally conversion figures (0.35 = half a flag, and so on) have no stated unit.
4. **Families summary.** 1012 matches were read with no crash. All 323 of Denning's hand-graded situations and all 15 "known truths" came out as he read them. What a "Classic" grade or a "known truth" is, the page does not say.
5. **Flag family.** When the enemy's morale boost is 30 s away, the nearest cases almost always say to run a flag. Teams that did were 6 to 10 win points better, which is the strongest result on the page. When the enemy runs a flag, sending your own runner is advised and gains about 1 to 2 points, clear at some read times only. Running again straight after your own cap shows no clear difference past 60 s.
6. **Numbers advantage.** When you are down players from kills, the advice to stay and fight or retreat to the pit gains about 2 points over 60 to 90 s. When you are up players from kills, pushing into their base for NPCs (or falling back and resetting later) gains 2.4 to 3 points. The cases where players are away or still walking back are too few, or show no clear difference.
7. **Answer to a split.** Against a one-man split, sending a defender gains 7 points at 180 s. Against a three-man split, the advice of one defender is worse by 2 to 3 points at 60 to 90 s, so that advice is wrong there. Most other rows are too few or show no clear difference.
8. **Main fight while a split is out.** When you are losing the main fight with your own split out, sending more to the split helps at 60 s (+2.3). When you are losing the main fight with their split in your base, collapsing on the split helps at 60 s (+1.4). When you are winning the main fight with your split out, bringing players back is worse (-3.6 and -6.3).
9. **Opening.** Holding at the stand with a flag gains about 5 points read at 5:00 and fades by 8:00. Handing on the first flag, or splitting from the gates against sending all eight to the stand, shows no clear difference.
10. **Total.** Of the 60 tests, 18 are better, 28 show no clear difference, 4 are worse and 10 are too few to call.
11. **Execution intro.** Of 31,760 spikes and bursts, one in three killed, and 6,533 deaths had no spike. Each "kind" is a condition, for example a stance up on the target, checked for whether it goes with more or fewer kills the way it should.
12. **Spikes and bursts.** Blocks on the target cut kills (-5.8). Leaving Deep Wound on the target while a removal was ready raises kills sharply (+27). Interrupting or knocking down the target's monks raises kills (+9 to +10). Strips that take a prot or heal raise kills (+5 to +13). Why Shadow Shroud on the target is "the attack's good play" is not said.
13. **Interrupt on a burst.** It counts bursts where an interrupt was ready and the enemy's skill still went off. Beyond that the row cannot be explained from the page (see faults).
14. **Kept in danger.** When a player was in danger, a ready prot not cast on him raised the death rate from 13% to 36%. A ready heal not cast raised it from 11% to 43%. These are the largest effects on the page, and both pass.
15. **Deaths model.** It predicts whether a player dies in the next 10 s, and is much better than health alone (AUC 0.93 against 0.79). The risk rises with enemies near, low health, death penalty, dead own healers and a stronger enemy. It falls with allies and own healers near.
16. **Win model.** It predicts the winner every 15 s. On unseen matches it is right 85% of the time against 77% from strength alone. Morale (the DP and boost gap) is by far the biggest input, followed by pit knights, the stand, Lord damage and Lord DPS, time down and the deaths model's fight reading.
17. **What waits.** These readings are not yet used: flag cards with too few matches, execution kinds that fail their check, the decision to split at all, and discovery of new variables.

## Word faults

1. Intro: "Two models are fitted beside them ... Nothing else is fitted." This contradicts Glossary: "the stand-in ... a small model of a position". Also "the deaths model, which it reads as who is winning the fight" has no clear referent for "it".
2. Glossary, stand-in: "(R-904)" is a ruling number with no meaning given.
3. Glossary, stand-in and 28:00 tiebreak: "the lead in aggressiveness" is not defined. The win model calls the same thing "Lord damage dealt so far".
4. Glossary, flag tally: "about half a flag from 0.35, a flag from 0.8 ..." does not say what 0.35 is a value of.
5. Glossary: "boost clock", "the usual", "value (of an enchantment or hex)" and "health ceiling" are defined but never used on the page. The nearest cases say "the boost timer" instead.
6. Families summary: "graded Classic", "15 known truths" and "58,719 plays" are not defined (plays only loosely).
7. Families table key: "Advice = the call the nearest cases favoured, by how often it was each call" is ambiguous. Only from "967 ... 376 of 1,274" can one tell the counts are how often each call was advised, not made. "of the cases where the advice was clear" removes nothing: every row's Advice sum equals the denominator.
8. Flag family: "without the flag only held at home" is not defined.
9. Flag family: "our answer read at 15 s" does not say what the 15 s are measured from.
10. Numbers and main fight: "fall to footmen", "run a flag for a backup" and "players on the way" are not defined.
11. Split answer: "add one", "mirror" and "fewer than the split" are not defined.
12. Opening: "hold it 15 s or more, or cap without holding" does not say what holding at the stand is. "at 5:00 on the match clock" sits in the column "the second the result is read at", so it is unclear whether that is the decision or the read.
13. Numbers: "-0.0 points" is odd notation.
14. Execution: "a spike: a prot stripped before the first big hit ... +10.4 (+5.0 to +15.5) | fails". By the page's own rule (it should kill more and the range lies wholly above 0) this should pass.
15. Interrupt on a burst: "7,585 (26%) | 392 (26%) | +4.6 (+1.1 to +8.3) | fails". The share is equal, yet the difference is +4.6. The direction is the expected one, yet the check fails. "not a fault" sits beside "Should: kill more".
16. Execution: R-740, R-831, R-751, R-725, R-849, R-835, R-839, R-840, R-836 and R-805 are ruling numbers with no meaning given.
17. Execution: "Standing: a fault by his ruling" puts "his" (Denning) beside "on him" (the target) in the same row. Ambiguous.
18. Execution: "Shadow Shroud on him ... context: the attack's good play" does not say whose skill it is or why it helps the attack.
19. Execution: "a monk of his stopped at the spike" does not say what "stopped" means (interrupted? knocked down? out of energy?).
20. Execution counts: the with+without sums are 31,745 (Shadow Shroud, monk stopped, monk knocked down) against 31,760 spikes and bursts read. 15 are unaccounted for.
21. Execution: "the 16,944 times a player was kept in danger" does not define "kept in danger".
22. Deaths model: "64,450 deaths" does not fit Execution. 31,760 spikes and bursts at 33% killed (about 10,500) plus 6,533 deaths with no spike is about 17,000. 64,450 is probably rows labelled "dies within 10 s", not deaths.
23. Match counts differ with no reason given: 1012 (families, execution), 1011 (deaths model), 1009 (win model).
24. Deaths model: "AUC" is not glossed. "enemy interrupt skills: +2.6 at 0..0.5; -3.8 at 8.5..11; peaks ... +11 around 1" means more enemy interrupts give a lower chance of dying, which is counter-intuitive and unexplained.
25. Win model: "33 variables in use", but only 20 are listed and the page does not say the list is the top 20.
26. Win model: "a line marked 'a reaction' reads backwards", but no line is marked "a reaction". The pit row ("own players in the enemy pit minus enemy players in the own pit: -") is the likely candidate and is left unexplained.
27. Win model: the importance scale says "0.8 is large, 0.1 small", but the units ("log-odds") are not explained in GvG terms. There are no curves, only a direction sign. Pairing rows have a blank direction with no note.
28. Win model: "(... lord.py)" is a code identifier in a variable name.
29. What waits: "discovery of new variables on the families" is not defined. The list itself is only in docs/REDESIGN.md.

# Fable Analysis 53, read 1: the hypotheses lead's batch 4 (13 Dec)

Nothing built, nothing on GitHub. Main at 68e7e391. One read-only recount was run on the lead's own extract (`chk1.py`
in this session's scratchpad folder `fa53`; its figures are in section 1, item 1).

**The five things that matter most:**
1. **His turn has a number, and it is the band he already ruled.** With the stand ours, our back-up flag at the stand and
   their flag still at home, the tally reads about 1.8 to 1.9. Fifteen seconds after they pick up it reads about 1.3.
   Past that it is a plain flag up (about 1.05). So his shape is "the tally at 1.3 or over with our back-up at the
   stand": R-408's "a flag and a half from 1.3" is its lower edge, and his "1.5" is its middle. No new figure is needed.
2. **His turn itself is still not tested.** The lead compared holding the back-up in hand with putting it down. By his own
   ruling (R-1099) both are a full back-up, so that is not a decision, and it showed no difference. Whether teams in the
   shape get eight against seven and make kills is batch 5's first test.
3. **Sending nobody to a split of two or three costs about half a pit NPC in 90 s** (+0.52, holds three ways, opening
   splits out). That is the size of record. The three smaller answers lean the same way.
4. **Nothing else in the batch names a call.** A snare on their runner delays the cap by seconds and stops no flag. Pulling
   damage out when a player down shows no difference. T4 shows no difference. T3 and T12 hold on what they measured, but
   neither measured his call (below).
5. **Nothing joins round 8. One item and one count are added to round 9's list. One question goes to him** (his second
   commentary), with the number for his turn to read.

## 1. Each test against the checklist

| Test | Count first | Fair comparison | Fight held alike | Inside one match | Shuffled labels | Cases read | Four verdicts | Selection said |
|---|---|---|---|---|---|---|---|---|
| 1. The back-up flag at the stand | yes | **no** (not a decision, R-1099) | numbers, minute, tally band; fight state on half | yes | yes | 20; **10 match the label** | yes | partly |
| 2. Down a player, damage kept in or pulled out | yes | yes | numbers, minute, both teams' damage and monks; fight state on half | yes | yes | 20, all match | yes | yes |
| 3. TB without opening splits | yes | yes | as batch 2; fight state on half | yes | yes | batch 2's 50 (41 past the opening) | yes | yes |
| 4. A snare at a push, on the run's time | yes | used against unused: yes; **landed against missed: no** | numbers and minute; fight state on half | yes | yes | 30; 26 match | **one graded too high** | partly |
| 5a. T3, who carries the flag in | yes | **not on his call** (below) | numbers, minute, tally band; fight state on half | yes | yes | 20; a fight in view in 10 | graded as a trade too soon | yes |
| 5b. T4, the usual defender carrying | yes | weak (label mixed with flag timing) | yes; fight state on half | yes | yes | 20; arrival in view in 4 | yes | yes |
| 5c. T12, a just-back player runs | yes | yes on the run; the gain side not measured | yes; fight state on half | yes | yes | 20; runner matches in all | yes; **the cause given is not shown** | yes |
| 6. Row 6, a split answered early or late | yes | weak (47 late; arrival read in 3 of 20) | too few with the fight state | yes | yes | 20 | yes | yes |

Fa51's two rules were applied throughout (results counted again from the end of a stretch; openings apart). The fight
state is still held on 554 of the counted games only.

### Item 1. The back-up flag at the stand (R-1149). The count and the number stand; the comparison is not his question.

**The number, from my recount.** The lead's "just picked up" read the last unbroken carry of their flag, so a flag handed
on or dropped and taken up again counted as new (the readers saw this: 40 to 75 s old in two cases). I counted their
flag's age from the last second it was at home. Every arrival of our flag at the stand with the stand ours, past the
opening, 130 s or more left (973):

| Their flag at our back-up's arrival | Arrivals | Tally: lower quarter, middle, upper quarter | R-408's band |
|---|---|---|---|
| still at home | 178 | 1.66, **1.84**, 1.92 | two flags (from 1.7) |
| out 15 s or less | 96 | 1.17, **1.32**, 1.43 | a flag and a half (from 1.3) |
| out 16 to 40 s | 289 | 0.96, **1.07**, 1.19 | a flag |
| out over 40 s | 410 | 0.86, **1.00**, 1.10 | a flag |

- **His shape is 274 arrivals, not 329:** 178 with theirs at home and 96 with theirs out 15 s or less. About 55 of the
  lead's "just picked up" were older flags. That is why a quarter of the lead's held cases read under 1.05.
- **The number is mostly how the tally is built, and that is the point.** The tally is 1 for the stand, plus the share
  of our next run done, less the share of theirs (`common.LEAD_*`, `Moments.lead_value`). A back-up at the stand is a
  run nearly done; their flag at home is nothing done. So the shape reads about 1.85 by construction and falls as their
  runner walks. The measured fall puts 15 s after their pickup at about 1.3, which is the band edge he ruled.
- **So: his shape is the tally at 1.3 or over with our back-up at the stand.** The engine already has both parts. He
  asked whether the math says 1.5 or another number: it says 1.3 to 1.9, 1.5 in the middle.
- **What teams do in the shape (theirs at home, 178), 10 s on:** the back-up lies on the ground at the stand in 117; it
  is carried on in 51; it is held in hand at the stand in 3. Teams mostly put it down.

**Held in hand against put down: no difference, and not a decision.** R-1099 already says a full back-up is "a flag in
hand, or safe on the ground, right next to the stand". The test agrees. Its labels are weak: 6 of 10 held and 4 of 10
dropped cases match the replay. A mislabelled test pulls toward no difference, so this one could not have shown a
difference had there been one. Nothing more is owed on it.

**Not tested: his turn.** Whether a team in the shape has eight at the fight against seven, and what it kills. Batch 5,
first.

### Item 2. Down a player: damage kept in against pulled out. Means what it seems: no difference.

- All 20 cases match. The +0.72 own deaths for pulling out shows only with the fight state held, on half the games; the
  cells and one match show +0.13 and +0.02. **Not filed as a result.**
- Pulling out is mostly what a badly beaten team does (2 against 6, 4 against 8), going for the flag or to defend. Half of
  the kept-in cases had nowhere to pull out to (base or backside defence).
- **Fa51's down side of the ratio is not explained by this choice.** That figure (a met ratio on the side down goes with
  +0.6 to +0.9 own deaths) stays a fact about those fights. It names no call. The queue's "down one: stay or fall back"
  stays where DIRECTION leaves it: there is no reading of a fall back that was chosen.

### Item 3. TB without opening splits. Means what it seems.

- **Nobody sent: +0.52 pit NPCs lost in 90 s, holds three ways** (+0.38 with the fight state on half, +0.58 inside one
  match; 152 answers). This replaces fa51's +0.70, which was partly opening splits.
- **Fewer than came (two or more): +0.25, leans.** Fa51 graded it holds; without openings it is under shuffled labels
  inside one match (+0.27 against 0.33). Corrected here.
- The 8 Monk alone (+0.32) and one other player alone (+0.29): leans, as fa51.
- Main-fight kills for nobody and for the 8 Monk alone: leans. H25 stays a trade.

### Item 4. A snare at a push on their runner. One grade lowered.

- **Used against ready and unused: no difference on the run's time or on flags.** H16 (b) is closed: no difference.
- **Landed against used and none landed: the lead wrote holds (-0.12 of their caps inside 30 s). I grade it leans.**
  - It is not a choice. Whether a snare lands is execution.
  - The two sides are different skills from different places. "None landed" is nine times in ten one skill (Harrier's
    Grasp; not looked up by me), and three of its ten cases were used at the stand with the cap inside 10 s. "Landed" is
    mostly Pin Down. How far the runner was from the stand at the push is not held, and it decides the cap inside 30 s.
  - Inside one match the 60 s figure runs the other way for landed against unused (+0.19).
- At 60 s and on the flag lead two minutes on there is no difference on any cut. **A landed snare delays their cap by
  some seconds and stops no flag: leans.** Row 15 is filed as that.
- Four of 30 pushes read name a player who was not carrying (seven with fa51's three).

### Item 5a. T3: the flag carried in by a weapon character. Holds on what it measured; that is not his call.

- The figures hold three ways: the carrier's team makes 0.13 of a kill fewer in 40 s, and the flag is in inside 30 s
  11 to 14 points more often.
- **But a fight was in view in only 10 of the 20 cases**, and the weapon carriers read were their teams' set runners on
  plain cap runs. His calls (M10, M23, C20) are about a weapon character taking the flag up inside a fight. This pool is
  "who the runner is", not that.
- The kill figure agrees with R-1086 (a carrier is not an attacker). The faster cap is most likely a clean run, not a
  gain from the choice.
- **Filed: holds on plain runs; his call not tested.** Not filed as a trade until the narrowed cut is run.

### Item 5b. T4: the usual defender carrying when a split comes. No difference.

The label is mixed with flag timing ("he carries" is the middle of a normal run; "he does not" is often "nobody
carries"), and the split's arrival is in view in 4 of 20. No difference, and a weak test. Nothing more is owed until the
arrival second is counted (section 2).

### Item 5c. T12: a just-back player takes the next flag. The time holds; the cause given is not shown.

- A just-back runner's flag takes 14 to 21 s longer from pickup to cap, three ways. Flags two minutes on: no difference.
  Captured and own deaths do not hold inside one match.
- **The lead's cause, "the walk from base", does not follow.** The clock runs from the pickup on both sides, and both
  pick up at the flag spawn. In the first case printed (OG at 4:03) the just-back Air Ele carried for 15 s, dropped, and
  the Mesmer capped: the time is a hand-on. More likely causes are a hand-on and a runner with no run skills. Not counted.
- **His line's gain is not measured:** the main fight kept at strength while the resed player brings the flag.
- **Filed: leans. Costs seconds, no flags; the gain side not tested.**

### Item 6. Row 6: a split answered within 15 s against about 60 s. Too few.

47 late answers, 24 with the fight state. The arrival is confirmed in 3 of 20 prints, and 642 answers start before the
recorded arrival. The "-0.35 pit NPCs inside one match, holds" is not filed. Too few, and it waits for the arrival count.

## 2. What becomes an engine reading, and in which round

**Round 8: nothing.**

**Added to fa51's round 9 list (its items 1 to 3 stand):**
4. **TB's size on the answer to a split.** On every stored answer to a split of two or three past the opening, what teams
   usually lost in pit NPCs in 90 s by the answer: nobody +0.52 (holds); fewer than came, the 8 Monk alone, one other
   alone as leans with their sizes. A stored fact beside the decision, as fa51's item 2; no play reads it (R-496) and no
   line shows it (R-1046).
5. **A count, not a build: the split's arrival second.** How many stored arrivals agree with the groups at that second,
   on the development set, and how many answers start before their split's arrival. TB, T4 and row 6 all rest on it.
   The Reading lane counts; nothing is mended until the count is read (WRONG-TURNS 76: a measurement that became a build).

**Checks for the Reading lane (faults he did not rule on, R-452), to go with fa51's item 3:**
- the push on a flagger names a player not carrying: seven cases now (fa51's three, and Men 0:42, BcS 1:16, Book 14:48,
  chic 9:38 of item 4);
- `flagstate` reads a flag in hand at the stand where the carries show no carrier: Apes v Book 12:53, Men v Team 5:07.

**Not yet, with what each waits for:**
- His shape (R-1149) as a stored fact: after batch 5's test. The tally at 1.3 or over with the back-up at the stand
  already tells it, so no new reading is needed for the test.
- Items 2, 4, 5 and 6: nothing.

## 3. What is next

**Batch 5, in this order, every test with its cases read before the hand-in:**
1. **His turn: stay and play eight against seven in the shape.** The shape by their flag's true age (at home, or 15 s or
   less since it left home), our back-up at the stand, the stand ours. Count first, and hand the count in before any
   comparison:
   - how many stand in each main fight at +10, +20 and +30 s (is it eight against seven, and for how long);
   - where the back-up's carrier is at those seconds (in the main fight, at the stand away from it, on his way home);
   - where their runner is.
   Then, only if the count gives two sides of 30 or more: the carrier in the main fight against not, on kills and own
   deaths in 60 s, the cap-back after their cap, and the flag lead; and the same team's kills a minute in the shape
   against the seconds just before it (stand ours, theirs at home, our next flag still on its way), inside one match.
   Held: numbers, minute, the fight state, their flag at home or out.
2. **T3 narrowed to his call:** a weapon character takes the flag up inside a fight (handed on or picked up with a fight
   in reach), against a caster or monk doing the same. The same results. If either side is under 30, "too few".
3. **T12's other half, small:** during a just-back player's run, how many stand in that team's main fight against the same
   team's other runs; and the 17 s split by a hand-on and by the runner's kind.
4. **H10 once more,** on fa51's narrowed spot, only if room.

**Then, by R-1145: his second commentary and/or a new blind set.** After batch 5 the queue holds nothing else that the
record can find and that tests a call of his. I did not read every queue row to its end; the lead's handover lists
only the three above. A commentary takes him time, so it is asked now (section 5).

## 4. The lines for `docs/fable/RESULTS.md`, word for word

To be added after the section "Batches 2 and 3" and before "Filed 5 to 7 December":

```
## Batch 4 (13 December; run on today's engine; source `docs/fable/fa53-read-1.md`, section 1, and the lead's hand-in `docs/opus/hypotheses-15.md`, which it corrects)

Where the hand-in and the read differ, the read's verdict is the one here. The fight state is held on 554 of the counted
games only ("on half").

**"1.5 flags up", his turn from running again to staying (R-1149): the number.** With the stand ours and our back-up
flag at the stand, the tally (R-408) reads about 1.8 to 1.9 while their flag is still at home (178 arrivals: a quarter at
1.66 or less, the middle 1.84, a quarter at 1.92 or more). With their flag out 15 s or less it reads about 1.3 (96
arrivals: 1.17, 1.32, 1.43). With their flag out longer it is a plain flag up (about 1.05). So his shape is the tally at
1.3 or over with our back-up at the stand: R-408's "a flag and a half from 1.3" is its lower edge and his 1.5 its
middle. The tally is built to count a run nearly done, so the figure follows from the shape. In the shape with theirs at
home, ten seconds on, the back-up lies at the stand in 117 of 178, is carried on in 51 and is held in hand there in 3.
**A fact, not a verdict. His turn itself (stay and play eight against seven) is not yet tested.**

**The back-up held in hand against put down at the stand: no difference** (kills, own deaths, flags, the cap-back; 146
against 183). Not a decision: both are a full back-up by R-1099. A weak test: 10 of 20 cases read match their label.

**Down a player at the main fight, damage dealers kept in against pulled out: no difference** (369 pulled out against
2,148 kept in; openings and a damage dealer leaving to run the flag kept apart). Pulling out shows +0.72 own deaths in
the minute only with the fight state held, on half the games; not filed. Teams pull damage out when they are losing
badly. The ratio's down side (batches 2 and 3: a met ratio on the side down goes with more own deaths) is a fact about
those fights and names no call.

**Who answers a split of two or three, without opening splits (902 answers in 416 games; pit NPCs lost in 90 s against
sending as many or more). These are the sizes of record; they replace batch 2's.**

| Answer | Pit NPCs lost in 90 s | Stands how | Verdict |
|---|---|---|---|
| nobody (152) | +0.52 | numbers held; fight state held (+0.38, on half); inside one match (+0.58) | **holds** |
| fewer than came, two or more (134) | +0.25 | numbers held; fight state held (+0.23, on half); inside one match +0.27, under shuffled labels | **leans** (batch 2 said holds) |
| the 8 Monk alone (93) | +0.32 | numbers held only | **leans** |
| one other player alone (91) | +0.29 | numbers held only | **leans** |

Main-fight kills for nobody (+0.31) and for the 8 Monk alone (+0.52) lean: gone with the fight state held and inside one
match. The 8 Monk alone against one other alone: +0.55 main-fight kills, leans; H25 stays a trade.

**A snare at a push on their runner (H16 (b) and queue row 15; 726 pushes with their flag out, 632 with a snare used).**
- Used against ready and unused: **no difference** on the seconds to their cap, their caps inside 30 and 60 s, or their
  flag lead two minutes on. H16 (b) is closed.
- A snare that landed (282) against one used that did not (350): their cap inside 30 s 12 points less often; against
  unused, about 7 s longer to their cap. No difference at 60 s or on the flag lead. **Leans: a landed snare delays their
  cap by seconds and stops no flag.** Not a choice (landing is execution), and the runner's distance from the stand at the
  push is not held.

**T3, the flag carried in by a weapon character against a caster or a monk (2,568 against 4,821): holds on plain runs.**
The carrier's team makes 0.13 of a kill fewer in 40 s, three ways (as R-1086: a carrier is not an attacker); the flag is
in inside 30 s 11 to 14 points more often; own deaths no difference. A fight was in view in half the cases read and the
weapon carriers were set runners. **His call (a weapon character taking the flag up inside a fight) is not tested;
not filed as a trade.**

**T4, the usual defender carrying the flag when a split comes (151 against 1,471): no difference.** A weak test: the
label is mixed with flag timing.

**T12, a player just base-resed or home from a split takes the next flag (676 against 809): leans.** His flag takes 14 to
21 s longer from pickup to cap, three ways; flags two minutes on, no difference; captured and own deaths do not hold
inside one match. The cause of the seconds is not counted (a hand-on or the runner's kind; both runs start at the
spawn). The gain his line names, the main fight kept at strength, is not measured.

**Queue row 6, a split answered within 15 s against about 60 s: too few** (47 late answers; 24 with the fight state).
The split's arrival second is confirmed in 3 of 20 cases read.

**Not reached:** H10 once more.
```

Also, in the "Batches 2 and 3" section, one line to add under TB's table: `Sizes without opening splits: see batch 4,
which replaces these.`

## 5. What goes to him

**In full, because there is one thing to answer (R-1027).** One result to read, then one question. Times are on our
clock; Tolkano's can run about ten seconds earlier.

### The result, in the words to give him

> **Your "1.5 flags up".** You said the turn is when we hold the stand, have a back-up flag in hand close to the stand,
> and they have not picked up or have just picked up, and that you were not sure the math says 1.5.
>
> It does, near enough. On the flag tally (the stand counts as one flag, a flag on its way counts for as much of the run
> as is done):
> - with their flag still at home, that position reads about 1.8 to 1.9;
> - fifteen seconds after they pick up, it reads about 1.3;
> - after that it is a plain flag up.
>
> So your turn is the tally at 1.3 or over with the back-up at the stand. 1.3 is where your band "a flag and a half"
> already starts, and 1.5 is the middle. Nothing in your bands changes.
>
> It comes up about 270 times in 1,007 games. Teams put the back-up down at the stand about two times in three and carry
> it on with the team about one time in three.
>
> Two moments of it:
> - Team against Crew from 11:03: Team's Ritualist holds the back-up from 9:57 to 13:28 with all eight together, and
>   Crew do not pick up until 11:40 (https://tolkano.com/match/1789076456246415, 11:03);
> - MBP against RV from 2:42: MBP's Mes/A brings the back-up up to the push, and MBP kill three of RV in the next 70
>   seconds (https://tolkano.com/match/1793779467239045, 2:42).
>
> Whether staying there wins the eight against seven is not tested yet. It is the next test.

### Question 1. Will you commentate a second match now, mark a new blind set, or both?

**Why it is asked.** You ruled the queue first, then a second commentary and/or a blind set (R-1145). The queue has one
more batch in it. A commentary takes you time, so it is better asked before that batch ends than after.

- a) A second commentary: one long eight against eight game that goes to a Lord push or to 28:00, called by you as you
  did the first three.
- b) A new blind set to mark on the site.
- c) Both.
- d) Neither yet: ask again when the next batch is read.

**Recommendation: a.** Your first three commentaries cover the first ten minutes of three games, and every session has
read them, so they are a check and not a test. A long game is the only place you would call a stay (your turn above) and
the late game, and it is the only thing the engine has not seen. A blind set can follow from what that commentary turns
up.

**Not sent to him:** held against put down (not a decision); item 2; the snare's figures; T3, T4, T12 and row 6 (none
names a call); TB's new size (it is on the results page, `#/model/results`, when Opus adds the lines); any report
sentence.

## 6. WRONG-TURNS row 77

**Right under D.** The row is a specification sent to be built without R-512's examples run through it, and the rule it
carries (checklist 12) is D's own merged rule. Its "no count" half also fits A, but one pattern a row is enough.

## 7. Decided by Claude in this read (R-899)

- The number for R-1149's shape is filed as a fact: 1.3 or over on the tally with the back-up at the stand. No new
  cut-off; R-408's band edge is used as it is.
- Their flag "just picked up" is counted from the last second it was at home, not from the last carry.
- Held in hand against put down is not a decision (R-1099) and is closed.
- Item 2 is no difference; the +0.72 on half is not filed; the ratio's down side names no call.
- TB: "fewer than came" is leans, not holds; nobody's +0.52 is the size of record.
- A landed snare against a missed one is leans, not holds; H16 (b) is closed as no difference.
- T3 is filed as "holds on plain runs", not as a trade, until the narrowed cut.
- T12's cause ("the walk from base") is not filed.
- Row 6's inside-one-match figure is not filed.
- Round 9's list gets item 4 (TB's size, a stored fact) and item 5 (the arrival count, a count only).
- Batch 5's order as in section 3.

## 8. Not checked

- No case was read against a replay by me. I read the lead's hand-in whole, item 1's output and 20 case lines, five of
  its prints and one of T12's. The other prints were not opened.
- My recount uses the lead's `sec.pkl` and its arrival rule as written; only their flag's age is told differently. The
  readers found some "put down" arrivals are a flag already lying near the stand; I did not mend that, so the 141
  put-down arrivals with theirs at home hold some of those.
- The two moments in section 5 are from the lead's prints, not opened on Tolkano by me. Both links come from
  `data/tolkano_ids.json` by the lead's script.
- `docs/opus/hypotheses-15.md` was taken as equal to `hyp-r4.md`, which says it is copied whole.
- Harrier's Grasp: not found in `data/skills.json` by my search; what kind of skill it is is not stated here.
- The scripts for items 2, 3 and 6 and T4 were not read line by line; items 1, 4 and 5 were read in part.
- The test queue beyond its head and the rows this batch touches.
- R-1099's text was read as `docs/DEFINITIONS.md` gives it.
- No second Fable session has read this cold.

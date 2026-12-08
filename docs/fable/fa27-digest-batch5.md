# Fable Analysis 27, batch 5: round 5's trial read (7 December 2026, night)

Read: the trial's result (run 47969441591, `trial-output` ff9b30f6, coverage.md), `r5-checkpoint.md`, the kill-ratio
table and page (krtable2.txt, krpage.txt), the run and stay tables from the stored record (item1, item2, item3,
sel.txt), `r5-9.md` batch 4, `r5-10.md` and its 62 pairs, set 3's ten situations as they stand on the site,
`commentary-pick.md`, and `docs/opus/unpriced-actions.md` on its branch. Nothing run on the engine; nothing committed.

## 1. Round 5: merge it

Round 5 may merge to main. It moved no play (all 1,010 matches the same as round 4's), all 323 of his marked rows
pass, the 15 known truths hold, and the readability test passed. What it adds is two stored records that nothing reads
yet: the kill ratios with both teams' kill rates, and every decision (flag run, double run, the wait after a cap,
split, answer, flag on the ground, flag in a fight). The cache fault found on the way (one match's casts handed to
another) is the kind that would have spoiled figures quietly: it is right that it was fixed before the merge and is in
the notes.

Nothing in round 5 gives him rows to mark: no play changed. What goes to him is in sections 2, 4, 5 and 6.

## 2. For Denning: his ratio table, as the data has it

He asked: "What about the table of like monk ratios? Are we going to see an updated version of that at some point?"
This is it, from the stored record over 1,010 matches. Kills a minute, the team with the ratio first, then the other
team, in the same seconds. "Edge" is the first less the second (R-1090).

| His line | Our kills a minute | Theirs | Edge | Seconds, matches | What it says |
|---|---|---|---|---|---|
| 5 damage and 3 monks each, eight on eight | 0.62 | 0.62 | 0 | 85,632 s, 275 | a kill each way every 1.6 minutes: things die |
| 4 damage and 3 monks each | 0.21 | 0.21 | 0 | 56,050 s, 435 | a kill each way every 5 minutes: a third the rate. His "four on three monks is not expected" holds |
| 5 damage on 3 monks, a player up | 0.91 | 0.10 | +0.81 | 74,802 s, 606 | the clearest edge in the table |
|   of that: their runner away | 0.62 | 0.18 | +0.43 | 20,697 s, 333 | half the edge of a dead player |
|   of that: one of theirs dead | 0.97 | 0.07 | +0.90 | 14,665 s, 294 | |
| 4 damage and 3 monks on 3 monks, a player up | 0.31 | 0.05 | +0.26 | 21,205 s, 441 | an edge, but slow: one kill in three minutes |
| 5 damage and 2 monks against 4 and 3 | 0.67 | 0.37 | +0.30 | 12,785 s, 332 | the fifth damage dealer beats the third monk |
| 6 and 2 against 5 and 3 | 0.90 | 0.78 | +0.12, not clear | 13,474 s, 96 | fast both ways; too few matches to say who gains |
| 2 damage and 1 monk each, three on three | 0.23 | 0.23 | 0 | 22,566 s, 214 | little dies |
| the same, one of their damage gone (three on two) | 0.39 | 0.05 | +0.34 | 11,621 s, 304 | he ruled "a chance": the data has a clear edge, but a kill takes 2.5 minutes |
| 3 damage on 2 monks | 0.29 | 0.19 | not clear | 626 s, 40 | too thin to read |
| 2.5 and 1.5 against 3 and 1 | 0.26 | 0.32 | not clear | 3,001 s, 59 | too thin to read |

Three things the table shows that his ratios alone do not:

1. **The ratio sets how fast things die; two other things set who dies.** At five and three each, eight on eight:
   - by their lower backline monk's energy: 12 or under, we kill 1.76 a minute against 0.58; 13 to 28, 0.81 against
     0.58; 29 to 38, level; 39 and over, 0.41 against 0.66.
   - by kills so far in the match: a team behind or level kills 0.32 and loses 0.83; one to three kills up, 0.75
     against 0.32; four or more up, 1.57 against 0.18.
   The second is the larger. It holds in every line of the table. A team four kills up with four damage on three
   monks (0.70 a minute) kills faster than a team level with five on three (0.32).
2. **"Kills ahead" is two things mixed: the better team, and death penalty on the other.** The record cannot yet
   tell them apart. Until it can, "the kill expected here" must be read at the team's own kills-ahead state, or the
   stronger team will always read as beating expectation and the weaker as failing it. That is the first job of
   round 6's ratio work (section 7).
3. **A runner away is worth about half a dead player.** Five on three with their runner out: edge +0.43. With one of
   theirs dead: +0.90. This is the flag-run cost again, seen from the ratio side.

One mend I decided (he may overrule): where the two teams have the same ratio the edge is nought by arithmetic, so
"even" covers both five-and-three each (0.62) and four-and-three each (0.21), which are different games. The stored
name for an even cell now carries its rate as well. No wording is asked of him.

## 3. The run and the stay, now read from the stored record

The stored record reproduces the earlier figures: the team a body down loses 0.42 a minute against 0.24 (edge +0.19;
63,102 s, 808 matches), rising with the seconds away and with a weapon character running, and largest when its monks
are low.

One new reading on the stay, which he should have before he relies on the stay's figures. Inside the stays the engine
stores (2,226 of them), with their eight alive at the start:

| Seconds of the stay | The other team loses | The staying team loses | Edge | Seconds, matches |
|---|---|---|---|---|
| 8 on 7, their runner out | 0.68 | 0.13 | +0.55 | 16,248 s, 398 |
| 8 on 8 (their runner back, or not yet gone) | 0.69 | 0.34 | +0.35 | 30,196 s, 508 |

A team that stays is already winning its fights eight on eight by +0.35 a minute: teams stay when they are the team
on top. So of the +0.55 at 8 on 7, about +0.20 is the extra body and the rest is who stays. That +0.20 matches the
run's cost from the other side (+0.19). The two readings agree: **a body away is worth about one kill in five minutes
of it**, more for a weapon character, more against low monks.

Not to be put to him as a finding: the edge "rising the longer the stay lasts" (from +0.21 in the first 10 seconds to
+1.60 past a minute). A stay lasts because it is going well; that figure is who is left, not what staying longer buys.

The count of decisions (R-913, in coverage.md): a team is in no stored decision for 17% of its seconds; neither team
for 7.7% of match seconds. "Flag run" covers 61% of a team's seconds because it runs from the set-off to the cap, the
carrier standing with his team included: the seconds he is away, where the cost sits, are a small part of it. The
model page should say so in those words.

## 4. For Denning: when is it one fight (his answer, and what it settles)

His answer: "Row 1: the way you read new it is correct. Row 2 the way you read new is correct. Not sure if that helps
for the one fight."

It does, and it goes against what I recommended. I recommended (a), the two main teams whole. He reads both rows the
other way: at Men v RACK 15:20 the four who chased the monk are a fight of their own and the door is 3 v 5; at Men v
hold 10:40 the three by the split are the defence, and the two at the other door are not. So **numbers are counted
where players are fighting each other**, not by which team they belong to. That is (b). My recommendation was wrong
(WRONG-TURNS 45: I took two of his older marks as his rule; he made those marks on the old reading's page).

What that means for the build, decided by me unless he overrules:
- The new grouping (fights by who acts on whom, the narrowed test) is the right root. It stays behind its switch
  until the rows pass.
- Its one real fault is that a fight ends when both teams stand off for 12 seconds with nobody casting on the other
  (66,512 player-seconds). A stand-off is still the fight. A fight ends when its players walk apart or die (his own
  R-464, leaving is dated from walking away), not when they go quiet. That is built next.
- The main team (R-335) is kept for one use only: who is away from it (the runner, the split). It no longer counts
  the numbers of a fight.
- After that, each of his marked rows that still reads differently is read by me, one by one, and where the new
  reading looks right it goes to him with its replay and time, as these two did. No row is changed without him.

## 5. For Denning: who is the split when both teams have players out

This is the question I owed. In 82 games there are 62 moments where both teams have a group away from the main fight
at once. The engine names "the split" by who left first. That is wrong in his own example:

- **Crew v hook, 4:22 to 5:08** (https://gvg.report/report/07b6b99a-d32b-5ab2-a6a0-542a1045f980#map). He called it
  "hook splits four again; Crew defends with five". Crew's five had left their base first (3:10), chasing hook's first
  split home, so the engine reads Crew as the split and hook as the answer. hook's four are the ones walking up the
  back lane toward Crew's base; Crew's five walk toward hook's four.

Three tells were tried on all 62. Who left first agrees with the other two on only 13. On 49 of the 62 one group was
already out answering an earlier split. On 25, both groups were headed for the other team's base.

Two questions, each with a moment to look at:

**5a. Two groups each going to the other's base.** NwAy v hook, 0:24 to 1:48
(https://gvg.report/report/dae60f33-00a0-5b98-ae10-69a8b5424269#map, from 0:04): hook send four (both Eles, the
Ritualist, the 8 Monk) and NwAy send four (AoB Derv, Hammer, Stand Mes, 7 Monk), four seconds apart, each to the
other's base.
- (a) Both are splits, and neither is an answer: a base trade. Each team's defence is whoever it left at home.
- (b) One is the split and the other the answer, even here (say which, and by what).
- (c) Something else.
I recommend (a).

**5b. A group that went out to answer, then follows the split home.** Crew v hook again: Crew's five drive hook's
four out of Crew's base at 3:00, follow them to hook's back door (3:52), walk back to the middle, then meet hook's
second split on the back lane at 4:28 and push it to hook's back door, crossing onto hook's side at 5:04. When, if
ever, does Crew's five become a split of its own?
- (a) Never while the group it is chasing is in front of it: it is the answer until that group is dead or back with
  its team. If it then stays on their ground and hits their NPCs or their base, it is a split from that second.
- (b) From the second it crosses onto their side.
- (c) From the second it first hits their NPCs.
- (d) Something else.
I recommend (a): it is his "Crew defends with five", and it names a group by what it is doing, to the enemy's group
or to the enemy's base, not by when it left.

## 6. For Denning: set 3, the commentary game, the Opus branch

**Set 3: keep it and mark it; do not draw a new set.** His marks on set 3 are his own judgement of ten split moments,
and the split is exactly where the engine is weakest and where round 6 works (sections 4 and 5). They are the test for
that work, the same way his two answers this evening were. What the pages show is mostly raw from the replay (who is
alive, where each player stands, death penalty, monk energy, NPCs, flags, the last 30 seconds): none of that moved.
Nothing on them uses the kill ratios, the run's cost or anything named this week. Round 5 moved no play at all.
Four kinds of line do come from engine readings: who is on the split and when it reached their base, "their answer",
"main group of N", and "the main fight right now". On these:
- "Their answer" is written as "within reach of the split", which is how he counted it this evening (three, not five).
- **Situation 6 is the one to check before he marks it** (Crew v hook, 5:08,
  https://gvg.report/report/fae27012-dd9a-5d52-a821-89a22a89d957#map). The page says Crew's split is hitting hook's
  Warrior 1 and Ritualist, lists hook's Warrior 1, Prot and Stand Mes standing in hook's pit, and says "Their answer:
  nobody yet". Those three lines do not sit together.
- I cannot prove line by line from here that the other nine read the same on round 5's engine: that needs the page's
  generator run again. Job for one Opus builder, read-only: make the ten pages again on `engine-round-5` and list
  every line that differs. Situations 1 to 5 and 7 to 10 he can mark now; a line that turns out different is shown to
  him beside his mark, and only that situation is drawn again.

**Commentary game: hold v cope, Corrupted Isle, 25 September, 27:53**
(https://gvg.report/report/3b9c897a-99fb-59ed-ad6f-1c2ae0348745#map). It serves the reading best because it holds
the most of what round 5 just stored and cannot yet judge: about ten runs a side in the first 14 minutes, hold a flag
down from 4:00 to 8:00 and climbing a cap at a time to two up by 11:19 (running while behind, where the data says the
run costs most), then hold not running again for 13.7 minutes at about 1.1 up, and an end on Lord damage. His voice
on each "run again or keep eight" between 8:52 and 14:17, and on why hold sat from 14:17 rather than going for 1.5,
is what I have no data for. Its weak point is few 8 v 7 stays once ahead (one push 8 v 6 at 17:24). If he is willing
to do a second, OG v Team (https://gvg.report/report/102d8727-2bd9-5765-aee1-4935fff0e27c#map) is the one for the
stay itself: 8 v 7 at 10:34 and 11:18, then 17 minutes at 1.5 up. With only five caps in the game it tests little of
the flag exchange, which is why I put it second.

**The Opus branch (`claude/opus-unpriced-1338c1`): keep the document, delete the branch.** It lists what the replays
record that the win model does not price (health lead in a fight, hexes on the enemy monks, interrupts, knockdowns,
res left, and more), each tested. Its figures are read off the win chance, which is under review, so none is put to
him now. But it is the candidate list for the one fit when that comes, and several of its items (hexes on monks,
health lead, energy) are execution readings we will want before then. On a branch it will be lost at a clean-up.
Merge the one file to main as documents only, with a first line saying its figures are on the win model's price and
are not cited until the one fit.

## 7. "Gaining on flags" (R-1081), and round 6's lead

**Gaining on flags cannot be read from what is stored.** The decisions record has each run's set-off, pickup and cap,
so it can say afterwards who capped first. His meaning is in the moment: "we are further ahead in our run than the
other team is in theirs". That needs each carrier's seconds to the stand at carrying speed, by the second, when both
flags are out. Job for one builder, read-only first: over the 1,010 matches, every second both teams have a runner
out, each runner's seconds to the stand and the difference; then his calls at Men v HC 9:49, Crew v hook 3:45 and the
chain calls in hdm v Men read against it, with what followed (who capped first, by how much, what the tally did).

**Round 6, in order** (Reading only; no report wording):
1. The fights by acts, with the stand-off mended (section 4), then his rows read one by one.
2. Who is the split (section 5), on his two answers; then the facts that read the largest group moved onto it (14c).
3. The ratio's expectation at the team's own state: kills ahead taken apart into the stronger team (the rating before
   the match) and death penalty on the monks, so "expected" means the same for a strong and a weak team.
4. Gaining on flags stored by the second (above).
5. Then, and only then, the first reading that uses the records: a decision set beside what it usually buys (a run
   with its cost at that ratio, monk energy and kills-ahead state; a stay with its edge), and the execution side where
   the usual did not come. Put to him as a new kind before it is built.

## Decided by Claude this batch (for him to overrule)

- Round 5 merges with its two records stored only.
- An even cell's stored name carries its rate (section 2).
- A stand-off does not end a fight; the main team is kept only for who is away (section 4).
- The stay's edge by seconds into it is not reported as a finding (section 3).
- WRONG-TURNS 45: recommending the two main teams whole from two marks he had made on the old page.

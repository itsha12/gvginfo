# The main team on the new groups, and a split told from where it is going (a design, for Denning before anything is built)

Fable Analysis 28, 8 December 2026. For `docs/fable/round6-main-team-design.md`. Nothing here is built. It changes a
reading Denning has marked rows on, so it goes to him first (R-899). Section 7 holds the two questions for him, in
full. No report wording, no win chance.

Read for it: `Moments.main_team`, `_over` and the head of `attempts` and `_purpose` in `moments.py` (main); ENGINE_NOTES
11; R-335, R-355, R-364, R-392, R-421, R-487, R-502, R-506, R-513, R-560, R-561, R-1091 to R-1094; the builder's
hand-ins for item 2 (parts b and c). **Evidence:** the builder's count of where the split record and the stored names
disagree (item 2, part d) is in section 3a.

## 1. What the main team is for

A report says "the main team" in almost every decision: who is on a split is everybody on the enemy's ground who is
not with the main team (R-364); the numbers of a fight are told where a main team stands (R-351); a team held in its
base, a push, the answer to a split, all start from it. Today 87 marked split rows, 49 numbers rows and 38 pinned
rows are read through it.

## 2. What the engine does today, and what is actually wrong with it

The judgement (`main_team`) is his rulings, one on top of another:

| When | The main team is | His ruling |
|---|---|---|
| All but two of the living team stand together | that group | |
| The team divides evenly (four and four) | the group on the stand side, the one that has been running the flags; monks only break a tie | R-335, R-355 |
| Both even groups stand along the flag path | neither is a split: a push team and a defence team | R-487 |
| It divides unevenly | the larger part: five or more and two bigger than any other; or the larger part at home | R-421, R-487, R-513 |
| Its base is held in by the enemy's main team | the part at home; those who leave are a split at once | R-506 |
| The main team's players are dead | still theirs: a split stays a split | R-392 |
| The main team went round the back | still the main team | R-502 |
| A split is joined by the rest through the same door | from then the main team's push | R-560 |
| Players stay at the enemy's door while the larger part forms elsewhere | from then they are the split | R-561 |

Those lines are not the fault. Twelve of his rows failed the moment the judgement's answer was replaced (item 2,
part c). The faults are in what it is asked of:

1. **Its own groups.** Every two seconds it chains a team's players by nearness (1,600) from nothing. A player 1,400
   to 1,600 from the rest is in the group one reading and out the next, and the name jumps from one group to
   another with him.
2. **Who has parted is guessed from movement.** At a divide it looks 30 s and 60 s ahead for which part walks
   away. The runner, and players walking back from the base res, are told from the rest by special cases.
3. **It cannot say why.** Nothing records which of the lines above gave the answer at a second, so a wrong row
   cannot be traced to a ruling.

Two attempts this week to cure fault 1 by putting the judgement on the new groups failed, and they failed for one
reason, which is the finding of this design:

**By the rule for merging (R-1094, a monk in casting range), a team in an ordinary eight against eight is several
groups.** Its front line stands 1,600 to 3,400 from its own monks (measured on his marked stand fights). So "the
group with the monks" and "the group at their backline" came out as two teams, the judgement saw a divided team
where he sees one, and it named a lone runner.

R-1094 is his rule for when two groups that **were apart** have become one. It was never a rule for when a team
comes apart. The design below takes that literally.

## 3. The design

**A team comes apart by going to different fights or different places. It comes together by a monk's reach.**

1. **A team's parts.** Players of a team in the same fight are one part, however far the front line is from the
   monks. Players in no fight are a part with those they stand with. Two parts are one again by R-1094: a monk of
   either in casting range of one of the other's players, held 12 s. This uses item 1's fights. It therefore waits
   on his answer to the knot question already with him (when is a small group inside a fight a fight of its own):
   whichever way he answers decides what a part is here too.
2. **Errands come out first.** The engine already reads, each second, why a player is away: dead, running a flag,
   going back, on a split, defending (round 4's state). A runner, a player walking back from the base res and a
   dead player are not parts to be judged. That replaces the special cases of fault 2, and it is R-502's line (the
   runner and the player with him do not become the main team).
3. **His rulings, asked in a fixed order, of those parts.** The table of section 2, top to bottom of this list: a
   held base (R-506); a dead main team (R-392); the rest joining a split, or the larger part forming elsewhere
   (R-560, R-561); an uneven divide (R-421, R-487, R-513); an even divide (R-335, R-355; push team and defence team,
   R-487); his guide of the base last, as a guide. No line is new, and no distance or count in them is changed.
4. **A change must hold 12 s, and it says which line made it.** The name moves from one part to another only when
   the lines have given the other part for 12 s, dated from when that began (R-579). Every change is stored with
   the ruling that made it. A row that reads wrong can then be traced to a ruling, or to a part.
5. **A split is told from where it is going.** The split record's own unit stays: an attempt runs from the second
   its first player leaves his team until its players are back, dead or home. Players who leave for the enemy's
   ground by the same way are one split, though they travel a screen apart (NwAy's four at NwAy v hook 0:04; HC's
   Hammer, Ranger and Prot at HC v Team 12:38). What the new groups add is stored beside it, judged by nothing: in
   how many groups the split is travelling, and from when it is one group. His own point is why it matters: until
   they are together, each could be turned on.
6. **The names** (main, split, answer, in reach, base trade) are then read from 3 and 5, not from where players
   happen to stand. Item 2's stored names stay as they are until then, marked not ready.

**What does not change:** his rulings; the split record's start and end; R-1091 to R-1094.

## 3a. The evidence: the split record beside the stored names (development set, item 2 part d)

Of 960 split plays that name a defence, read beside the names at the same seconds:

| | Agree | Differ |
|---|---|---|
| Who is on the split | 765 | no split in the names 86 (in 47 of them the names call those players the main team); more players in the names 63; fewer 46 |
| Who answers it | 510 of 874 | 364 |
| Its first second | | the names start it more than 12 s earlier in 558 (middle 26 s), because they date it from the parting |
| Its last second | | the names end it more than 12 s later in 435 |
| His marked split rows (86 plays on 77 rows) | same players 74; same answer 48 of 82 | answer differs on 34 |

What it says for this design:
- **The split record is the better judge of when a split starts and ends, and stays the unit** (step 5). Dating a
  split from its parting runs half a minute ahead of the record, and ahead of his own call at Crew v hook 0:15
  (the names say 0:00). Step 3 of item 2, which I asked for, overshoots; it stays in the stored names and is not
  carried into this design.
- **The main team's name is the largest single cause of a split not being read** (47 of 86), which is the fault this
  design is for.
- **The answer is where the two differ most, and on his own marked rows: 34 of 82.** His rows were marked on the old
  count of an answer (defenders within 1,250 of the split). R-1093 changed that count to the defenders fighting it
  or giving ground in front of it. Before the answer is moved onto the new count, those 34 rows are read one by
  one against the replay, and each that reads differently goes to him with its link and time. This is a step of
  the build, ahead of any switch.

## 4. How it is tested

- His marked rows first: with the fights switch on, no Classic row that passes may fail (R-494). The eight that
  fail today are the knot question's and the short list of starts.
- The named cases, each with its seconds: situation 6 whole (Crew's four the split from 4:40, the front group the
  main team to 7:10; hook's main team one group through 5:00 to 5:28); Men v hold 10:30 to 11:08 (the three who
  come by the front are the main team, never the five, R-560) and 19:38 (R-561); HC v Team 12:32 to 13:22 (R-560);
  옷옷옷옷 v RACK 9:52 (R-506); hold v Men 4:52; Men v HC 7:14 to 7:34; NwAy v hook 0:04; Crew v hook 07b6b99a 0:15.
- The count: how often the name changes, and how often for under 12 s, against today's 1,642 and 650.
- Before any of it is built, two read-only counts on the engine as it is, so the build starts from what is true
  and not from my reading of the code: (a) for every change of the main team's name on the development set, which
  line of the judgement made it, and how many are the chain moving a player (fault 1); (b) the builder's count of
  where the split record and the stored names disagree.

## 5. What it costs and what could go wrong

- It moves plays. Every split, numbers and pinned row is scored again, and any row that differs is read against
  the replay before it goes to him.
- It rests on the fights. If the fights are wrong about a part, the main team is wrong with them. That is why it
  comes after his knot answer and after the fights are switched on, not beside them.
- The order of the lines in step 3 is the judgement's order today, with one doubt, which is question 1 below.

## 6. Decided by Claude (his to overrule)

- A team comes apart by fights and places, and together by R-1094; R-1094 is not used to divide a team.
- Errands (dead, running, going back) are taken out before the main team is judged.
- A split travelling apart is one split from its first player's leaving, with the number of groups stored beside.
- Every change of the main team's name stores the ruling that made it.

## 7. For Denning: two questions

**Q1. An uneven divide where the smaller part has the flags: which is the main team?**

Two of your rulings can point different ways, and I want to be sure the engine has their order right.
- R-487 and R-421: the main team is usually the larger group. At five and three, the five (SKT's five pushing
  NwAy's front door, NwAy v SKT 14:50).
- R-335, and your account of Crew v hook
  (https://gvg.report/report/fae27012-dd9a-5d52-a821-89a22a89d957#map, 4:40 to 5:07): Crew's four at the back door
  are the split and the main team is at the front, though the four were the larger group until Crew's Mesmer
  capped and joined the front at 5:07. When I filed that as R-1093 I wrote "whichever is larger". Those two words
  were mine, not yours.

The engine today reads it this way: the runner counts with the part he comes back to, so Crew v hook is four and
four, an even divide, and the flag side decides. At a real five and three the five are the main team, even if the
three are the ones running flags.
- (a) Yes, as the engine has it: size decides an uneven divide, with the runner counted where he returns; the flag
  side decides only an even one. *Recommended.* It is what your rows have been marked on, and "whichever is larger"
  comes out of R-1093.
- (b) No: the group with the flag job is the main team at any sizes, so five at their back door with three running
  flags at the stand is a split of five.
- (c) It depends on something else (say what: where the five are, whether the base is held, what the build is).

**Q2. Should this be built in round 6, or in the next round?**

Round 6 as you agreed it holds the fights, which groups are which, the kill expected at a team's own state, gaining
on flags, and the design of the first reading from decisions. The main team was meant to be a small piece of "which
groups are which". It has turned out to be a rebuild of a reading that most of your marked rows pass through.
- (a) The next round, as its first item. Round 6 ends at its trial with what is built: the fights and the names
  stored behind their switch, off; the kill terms and the flag facts stored and read by nothing; item 5's design
  with you. *Recommended.* This design needs your knot answer and the fights switched on before it can be built
  rightly, and a round closes with one trial and one marking.
- (b) In round 6, before its trial. The round then waits on your knot answer and on this build, and its trial moves
  plays.
What to weigh: under (a) no play moves in round 6, as in rounds 4 and 5, and the next round opens with the two
changes that do move plays (the fights switched on, then this). Under (b) you see changed rows sooner, in a
larger round.

## 8. Checked, and not checked

Checked against: the rulings named at the top, read in the register; `main_team`'s code line by line against the
table of section 2; the builder's measured distances (front line to own monks) and its three reasons for part c's
failure. Not checked: his marked rows one by one against the order in step 3 (the row score is that check, and it
comes with the build); `attempts` and `_purpose` beyond their heads; whether round 4's reasons for being away are
right often enough to carry step 2 (count (a) of section 4 will show how much rests on them); R-502's text, taken
from DEFINITIONS and the code's notes.

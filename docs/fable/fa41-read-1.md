# Fable Analysis 41, read 1: the name as a build, who defends a split, s1-20, the place of a fight, round 8's checkpoint (12 December 2026)

**The answers.**
1. **The name can be built now**, by an Opus builder on a branch, with a stop: variant D with three changes
   (section 1). His answer (a) and card 22's own words settle what outranks what; no question goes to him.
   Neither variant held 322 and 0, and nobody yet knows why twelve rows moved, so the build's first work is the
   trace, and it hands in at 322 and 0 or with every failing row traced. It adds no clause of its own.
2. **Casting range is the test of a fight, not of a defender.** My predecessor's design point 3 fails his rows
   (42 of 65 against today's 58) and I withdraw it. Today's reading is nearly right; it has two faults, both the
   same kind: it does not ask what fight a player was already in. The design is in section 2. **The Fable
   builder step is still not ready to brief**: one more Opus print, of three small readings laid on today's.
3. **s1-20: drop the check, build nothing.** The check was Claude's misreading of his mark. His words call
   NwAy's split "correct identification"; the check asked for no split of NwAy's. Section 3.
4. **Item 3 (the place a fight is named at): hold, out of round 8.** The 20 s majority is the wrong reading.
   His three marks agree with each other once read as "the place at the second he was shown". Section 4.
5. **The checkpoint:** section 5. **For Denning: no question.** Three things for him to know, section 6.

**Is the question right?** In three places, no.
- "Which variant is the build" assumed S or D was near. Both fail Classic rows (15 and 13), twelve of them
  shared, none traced. The choice between S and D is settled by his answer; the open matter is the twelve.
- "The case he did not settle" (ohno's five at card 22, named on the flag path, then round the back) is
  settled. His own words on that card are "5v4 split backdoor", and the question he answered (a) to named that
  game at those seconds. What was missing is the line between R-502 and R-1123, and that is a reading of two
  rulings he has given, not a new ruling (section 1).
- "s1-20 no longer holds" assumed the check was his. It was not.

**Read whole:** the brief; `fa40-handover.md`; `fa40-read-1.md`; `r8-name-variants.md`; `r8-split-print.md` and
the card rows of `print.md` section (c); `r8-push-place.md`; `fa39-handover.md`; HANDOFF on main (85f7e2b9);
R-1108, R-1110, R-1111, R-1120 to R-1124; key rows s1-20, p5-8, p5-12, p5-14, p5-16, p5-20, p5-21, p5-22.
**Read in part:** `r8-death-facts.md` (A4, A5, B6; not parts 2 and 3). **Not read:** any engine code, any
replay, the comparison files of the variants, `names_*.txt`, the 18 lost rows' raw figures beyond the summary,
`fa36-read-4-commentary.md`, `.claude/discussion/`. **Run by me:** one print of eight key rows.

## 1. The name

### What outranks what

His rulings give two things that looked opposed. They are about two different teams:
- **R-502: a team that goes round the back together is still the main team** (HC v Team, six at the back door;
  BcS v hook 20:22, six at hook's back door).
- **R-1123: a team that divides, the larger part round the back and a part on the flag: the part round the
  back is the split.** (hdm v hook 0:08; ohno v NwAy 1:10; and before it Crew v hook 4:40, Apes v cope 6:28,
  hdm v Men 26:10.)

**One test tells them apart, and it uses no new number: was the team together (all but two in that part) when
the part came onto the other team's ground round the back?** If yes, the name went with it and stays with what
is left of it there (R-502). If no, it is a split, whatever its size and whatever it was called before
(R-1123), until the rest come to its fight (R-560, R-1094) or the team is together again.

- ohno v NwAy: five of eight when they reach NwAy's back door. Divided. A split. The name passes to the Prot
  and 7 Monk at the stand. Card 22's open check (ohno's split of five by the back door against four) is met.
- hdm v hook 0:08: five from the first second. A split. The three at the stand are the main team.
- BcS v hook 20:22 and HC v Team: six. Together. The main team.

So the builder's finding 2 ("step 1 outranks step 4") is mended by the order, not by a new rule: round the back
is read before "who the group was".

### The order, at every reading of a team

0. **Together** (all but two in one part): that part is the main team wherever it goes (R-502).
1. **A base held in** (R-506, R-1112): the part at home is the main team; those who left are the split, to the
   end.
2. **Round the back** (R-1123): a part mostly on the other team's ground by its back door or in its base,
   which was not the together team when it came there, is a split. It neither takes nor keeps the name.
3. **Who the group was** (R-1113, R-579, R-392): among the parts left, the one holding more than half of the
   named group keeps the name. The named group is the name as it last settled, never the reading before.
4. **At home** (R-513): the larger part at home is the main team.
5. **Size**, among parts on the flag path, a lone runner counted with the part he returns to (R-1108).
6. **An even divide only:** the flags, then the monks (R-335).

Three changes to variant D as measured:
- **Step 2 moves above step 3**, with the together test at arrival (above).
- **The dead count with their part until they are resed** (R-392: a dead main team stays the main team). The
  name moves when players walk, not when they die. This is what keeps Apes's five a split to the end at Apes v
  cope 9:22 to 9:46 (R-1112): the three at home fall to one, and under D size then handed the name to five
  players who were being routed in cope's base. With step 2 above and the dead counted, it does not.
- **Round 7's first-minute rule goes back in** (in the first minute, the part nearer the stand 30 s on). It is
  R-1123 at the opening, when no group has a history and no flag is up: the part going to the stand is the main
  team, the part going round the back is the split. hdm v hook 0:08 is the case. Rows he marked rest on it. The
  measure dropped it only because my predecessor's list did not name it.

**"Held in":** the builder's definition stands (the enemies in the base are at least half of their living team
and at least as many as the part at home). It is R-1112's four of eight and R-506's five in one line.

### The build (Opus, one step, with a stop)

- Branch `r8-name`, cut from `r8-push-place` 80ae67ed (so the chase is out under it). It writes
  `moments.py`'s main-team judgement only. Nobody else writes that file until it hands in.
- Start from `r8-name-variants/scripts/mkvar.py`'s D, with the three changes.
- **First work: the trace.** For every Classic row that fails: his words, round 7's play, the new play, the
  name at the play's start and end both ways, which step gave each name, and which reading of the name (of the
  forty or so) moved the row.
- **The stop.** The builder mends only where the code departs from the seven lines above. A row that fails
  because the seven lines give a different name than his mark needs comes back to a Fable read, traced. No
  clause, window or cut-off is added to pass a row (R-465).
- **Tests** (all printed, reading by reading where a name is asked):

| Test | What must be told |
|---|---|
| push v True 597fe160 9:10 to 9:56; RACK v chic bb669b6f 13:24 | the five at their own back door keep the name |
| Apes v BcS 617aa3df 20:50 (card 11), 24:06; Team v hook 90810e04 11:50 | BcS's four; the five at home; the four at hook's back door (at home) |
| OG v cope 84586253 11:40 (card 17) | no fight of its own at the stand; the name does not walk to two |
| Apes v cope ce7e957d 6:26 **to 9:46** | Apes's five a split throughout, the routed seconds included |
| hdm v Men 26:10 (R-1113) | the split that grows stays the split |
| BcS v hook 9d84b1e6 20:22; HC v Team (R-502) | the six at the back door are the main team |
| hdm v hook 8bf4ffae 0:08 to 2:20 | the three at the stand are the main team; hdm's five a split |
| ohno v NwAy a0d60daa 1:10 to 1:50 (card 22) | ohno's five a split by NwAy's back door against four; the name on the Prot and 7 Monk; "four of NwAy on two of ohno at the flag stand" unchanged |
| HC v Team 13:20 to 14:20 (R-487, his older mark) | printed beside his mark; the variants moved it from 14:08 |
| Every Classic row; set p5 | 322 and 0; cards 6, 7, 8, 11, 17 and 22 met, each named |
| Against round 7's plays | every moved play listed by kind, as the measure did |

- Two stretches still name the smaller part by the runner rule (True's 6:38 at push v True; Team v BcS 19:16).
  They are not mended; they go on his marking list.

## 2. Who defends a split

### What the print says

Today's names meet his words at 58 of 65. The design by casting range meets 42. It loses 18 because **his
defenders stand in the base while the split is at the door**, further off than a spell reaches (9 rows), or
arrive late (4), and because it **adds players who are in range and doing nothing** (4, and card 8's Mesmer).

In GvG terms both are plain. A defender is a player sent to answer the split, or left at home against it. He
may stand at the Lord while the split kills footmen 2,000 away: he is still the defence. And a main-team
player who happens to stand within a spell's reach of the split, while his team fights in its own base, has
not been sent anywhere. R-1110 says which players are in one fight. It does not say whose job a split is.

### Today's two faults, and one mend for both

- **Card 6** (옷옷옷옷 v Team 17:28): today names Team's Hammer and 7 Monk. They are in range of the split for
  25 s, but the Hammer acts on other enemies 7 s against 2 and the 7 Monk 2 against 0. He says they are in the
  field fight.
- **Card 8** (Men v hold 10:40): today names the Mesmer. He acts on nobody in the window. Every player of his
  team at home is within a chained spell's reach of the split. He says the Mesmer is in the main fight.
- **Card 14** (BcS v hook 6:30): today leaves out the Prot, who stands in the split's fight for 14 s, in range
  of no other enemy, healing its defenders for 9 s.

The one reading under all three: **a player stays in the fight he was in until he leaves it** (R-579,
R-1093: "a defender who walks off to another fight has left"; the same holds the other way).

**The design.** A split's defenders are the players of the other team who:
1. were at home, or came home, when the split came, and are in no other fight (today's reading, kept: the
   base, not the range); **or**
2. are in the split's fight, in reach of the split and of no other enemy, and act on it or keep its defenders
   alive (card 14's Prot);

**and never** a player who was in another fight of his team when the split's fight began and has not left
that fight: he acts there more than on the split (card 6), or he acts on nobody and has not moved to the
split (card 8). A monk healing across from the main fight stays out (s1-21): he stands in the main fight.

**One split or two** (R-1124). Two only on the evidence he ruled on: groups at two doors of the other team's
base, or at two places on its ground, for 12 s. A group still in the field is on its way and joins when it
arrives. A group at its own base is not on the split: it has not left yet, or has gone home (R-513). At Men v
RACK 18:14 RACK's Ranger at the other front door is the joiner of 18:28, which the row already says. So
"two bases" in the print (21) shrinks to the cases with two groups on the other team's ground; the builder
counts them.

### The print before the brief (Opus, no engine change; the scripts exist: `j2.py`, `an.py`)

On `r8-push-place`'s plays (so card 1 is told), at the 65 rows and cards 1, 6, 7, 8 and 14:
- **Today's rule, said in GvG words** from the code: what makes a player a defender now.
- **T1:** today, less a named player who acts on other enemies more than on the split.
- **T2:** T1, less a named player with no act on the split and no aid to a defender who, in the 12 s before
  the split's fight began, was in another fight of his team and has not left it.
- **T3:** T2, plus a player not named today who is in reach of the split and of no other enemy for 12 s and
  acts on it or aids a defender.
- For each: rows meeting his words; every row gained or lost against today, with its figures.
- The two-door and two-place splits by the rule above: how many, each listed with its link and time.

**The pass line:** none of today's 58 lost; cards 1, 6, 8 and 14 met; card 7 two groups. If it passes, the
next Fable read writes the Fable builder's brief (the split record: who is on it and from when, one or two,
its defenders), built on `r8-name` after the name hands in. If it does not, the rows come back traced; nothing
is tuned to pass them (R-465).

## 3. s1-20 (NwAy v hook dae60f33, 3:04 to 3:54): drop the check, build nothing

The card showed: "NwAy's split by the back door, one player at a time (four in all), 1 v 3. Met: nobody
died." He wrote: "Incorrect, this is not met. Correct identification of the situation but hook's number 1 dies
at 3:50. Was this picked up?"

So he called NwAy's split **correct**, and the fault he named is the missed death. The check filed with it
("no split of NwAy's there; the split is hook's, chased out") is Claude's reading and says the opposite. The
key's own note calls it "for him to correct".

- **The key:** the `none` check comes out. In its place: NwAy's split is told in the window, and hook's Air
  Ele's death at about 3:50 is in it. The builder prints whether the play now told from 3:04 carries that
  death; if it does not, that is the engine fault he pointed out, and a check (R-452).
- **The 40 s** (hook's three still walking home until about 3:44): not mended. A narrowed chase would be the
  third build of that reading for one play in one game, against a mark that calls the split correct from 3:04.
  The play goes on his marking list at the checkpoint with both times.
- The note under R-1092 stays as filed. Nothing is built from it.

## 4. Item 3, the place a fight is named at: hold, out of round 8

The 20 s majority renames 403 plays to mend about 41, and breaks two rows he marked right. It is dropped.

His three marks do not pull apart:
- p5-16 (NwAy v Men 4:32) and p5-21 (ohno v Book 13:34): the card showed the play at its start, and the place
  at its start is right.
- p5-12 (Apes v cope): the card showed 6:58 to 7:26 of a play that began at 6:24 at Apes's front door. By
  6:58 the fight was in Apes's pit.

Each time he judged the place **at the seconds he was shown**. The fault is that a play carries one place,
its first, for its whole length. Two honest mends exist, and they are different in GvG terms: the play keeps
its place along the way, as it keeps its numbers along the way; or a fight that moves into a pit is a new
play, because NPCs and the Lord are now in it. The second changes what a play is, and would go to him.

**So:** p5-12 stays open, named. One small Opus print, after the two above, for the round that takes it: the
41 door-to-pit plays, each with its place stretch by stretch and its times, and what joins the fight when it
enters the pit (NPCs hit, the Lord). Nothing is built from it in round 8.

## 5. Round 8's checkpoint

**What joins, in this order** (an Opus merge builder; one writer a file):
1. `r8-push-place` 80ae67ed: the push that ends before it starts; the lone player on a flagger; the chase out.
   Item 3 is not in it.
2. `r8-death-facts` 2cea5602.
3. `r8-name`, when it hands in at 322 and 0.
4. The split and its defenders (the Fable builder step), on top of `r8-name`, if the print passes. If the
   print does not pass, round 8 closes without it and it opens round 9: the name does not wait for it.

**The checkpoint holds** what `fa39-read-2.md` section 4 lists (one trial from the joined tree; 322 Classic
and 0; set p5's open checks, each named met or open; the 15 truths; the plays against round 7's by kind; the
model page row by row; the coverage count), with section 1's test table, the chase's comparison equal to
`b3_moved.md`, and s1-20's new check. Open and named after it: p5-12 (the place). No Train batch (R-1055).
The second commentary is read only after these plays are frozen.

**What he marks** (every row with its replay link and time; no wording is put to him):
- the name where it moved: hdm v hook 0:08, ohno v NwAy 1:26, Apes v cope 9:22, HC v Team 14:08, and the two
  runner-rule stretches (push v True 6:38, Team v BcS 19:16), plus ten drawn from the rest;
- the two-door and two-place splits;
- the defenders where they changed from today's;
- NwAy v hook 3:04 (the start), and the new push at NwAy v Men 21:46;
- ten quiet second fights; ten deaths where a monk was in range and then was not.

**From `r8-death-facts`, no decision.** One fact for after the name is built: a fight's count and the main
team can disagree about one player for up to 12 s (HC v Men 5:26). One pass over the frozen state can count
how often; it is not round 8's.

## 6. For Denning

**No question.** For him to know:
- **Card 22 is settled by his own words.** ohno's five at NwAy's back door are the split ("5v4 split
  backdoor") and the Prot and 7 Monk at the stand are the main team, though the five were the main team on
  the way there. The line the engine will use: a team that goes round the back together stays the main team
  (R-502); a team that divides, with the part round the back not all of the team but two when it gets there,
  has sent a split (R-1123). https://gvg.report/report/a0d60daa-0700-5a31-a1f5-495c0db986df#map at 1:26.
- **NwAy v hook 3:04:** the check that said "no split of NwAy's" was Claude's misreading of his mark and is
  taken out; his words ("Correct identification of the situation but hook's number 1 dies at 3:50") go in.
  https://gvg.report/report/dae60f33-00a0-5b98-ae10-69a8b5424269#map at 3:04 and 3:50.
- **Who defends a split** is not told by spell range. His rows say it: a defender may stand at the Lord while
  the split is at the door, and a main-team player in range of the split is not its defender. One more print
  before it is built.

## Decided by Claude (his to overrule)

- The name is variant D with: round the back read before "who the group was", by the together test at arrival;
  the dead counted with their part until resed; round 7's first-minute rule kept.
- A part round the back is a split wherever the rest of the team is, not only when the rest is on the flag.
- "Held in" is the builder's definition.
- The name is built now on a branch with a stop, not measured a third time.
- Design point 3 by casting range is withdrawn; defenders are today's reading with the two mends of section 2.
- A group at its own base, or still in the field, is not a second split.
- s1-20's `none` check is removed as Claude's misreading; the chase is not rebuilt; the R-1092 note stands.
- Item 3 is dropped as built and held out of round 8; p5-12 stays open.
- If the defenders' print fails, round 8 closes on the name without the split step.

## Not done, said plainly

- I read no engine code. "Today's reading" of a defender is known to me only by what it names; the print's
  first line is to say what it is.
- T1 to T3 are not measured. I expect cards 6 and 14 from the figures printed; card 8 rests on where the
  Mesmer was before 10:40, which no print yet shows.
- The together test at arrival is checked against five games by hand, from the hand-ins' words, not run.
- The twelve shared failing rows are untraced; I cannot say the name will hold 322 and 0 as designed.
- I did not open the 18 lost rows one by one, or the comparison files.

# Fable Analysis 29, read 4: the rebuild's Step 0, and item 2b's second hand-in (8 December 2026)

Read whole: `rebuild-step0.md`; `rebuild-step0/c_twenty.md`; the "Second hand-in" of `r6-split-space.md`; R-350,
R-464, R-488, R-579, R-1094 in the register. Traced myself (the engine of `r6-fights` 83c34bf5 outside the
repository, switch on): Men v Apes 4:50 and 5:04, cope v One 11:32, every player. Not read: `0a_trace.md` beyond the
hand-in's table, `b_big.json`, `e_records.json`, the code of either branch, `fae27012_trace_638_712.txt`,
`mtj_count.txt`. Not traced: Men v HC 13:10, and the other seventeen of the twenty.

Step 0 is a very good hand-in. It found that the cause I expected for fault 1 was only half of it, and said so
before building. That is the order this work needs.

## (a) Step 0

### Step 1: go ahead, but on the builder's cause, and measured before it is built

**What the trace shows.** The five of Dz are in the stand fight at 6:27 because the reading of a single second
(`_acts_raw`) counts a player in a fight on an act he will make up to six seconds later, at up to 2,600 away, and
then takes his team mates in by standing near *him*. Dz's Prot hits Team's Warrior at 6:33; at 6:27 he is 2,227
away and four others are chained in behind him. The same thing put four of them into the fight on Team's 7 Monk at
6:14. The fight being "carried on its last enemy", which I named in read 3, follows from this: Team's Warrior never
reads as gone from the five's fight, because at 6:27 the raw second puts them back together.

**The principle for (ii), the builder's question 1.** It is the engine's own definition, and his words. The notes
say a player "has joined a fight once he stands this close to someone in it or acts in it". He says the five "are
not in the fight yet". So: **an act counts from the second it is made.** A hit to come puts nobody in a fight. In
the seconds before his first act a player is in a fight only by standing in it, as the reading already has it
for a player who acts on nobody; and the player he stands near must himself be in the fight by an act made or by
his own standing, not by an act to come. Acts already made are read as now, six seconds back, at the long reach:
that is what holds a caster between casts and a ranger at range. No constant is added or moved.

**Order, for the Fable builder:**
1. **Measure it first, read only, in the logged copy** (no engine file changed): `_acts_raw` with acts ahead of the
   second left out of who is in a fight. Report: Dz v Team 6:10 to 6:36 as it then reads; whether Team's Warrior
   now leaves the five's fight at 6:20 and that fight ends at the 7 Monk's death at 6:23 by the rules as they
   stand; 0b's three counts again; the Classic score with the switch on; and how many followed fights begin later
   than now, and by how many seconds (the first hit of a fight is the place this could cost: his rows mark some
   starts ahead of the first act).
2. **If the five then read in no fight from 6:23 until each arrives, and no Classic row that passes now fails:**
   build it as Step 1. My read-3 mend ("a fight ends when its last living enemy dies or joins another fight") is
   built **only if** the measurement shows the fight still carried after this. One root, not two mends.
3. **If a passing Classic row fails, or fights begin later on rows he marked: stop** and hand in the rows with
   links. Nothing is tuned to save them.

Tests for Step 1, unchanged from read 3: Dz v Team 6:24 to 6:33, the five in no fight until each arrives; at 6:34
one fight, 7 v 6. Kept: Dz v Team 4:36 (the trace's mend of item 2 part a), Men v RACK 15:10, HC v cope 1:20,
situation 6 whole. Added from the trace: Dz v Team 6:14, the four not in the fight on Team's 7 Monk while 2,180
to 2,430 from him.

0b sizes it: 14,386 player-seconds in 1,918 cases, 1.2% of all, and 177 cases of three or more players for six
seconds or more in 62 of the 82 matches. Small in seconds, but it is whole groups counted into fights they have
not reached, in three matches of four.

### Step 2 (a stand fight cut in two): not specified yet. One more trace first

0c does not let me write it, and I will not write it from three games. What 0c and the twenty do show is that
"two fights side by side" is at least two different things:

- **Two labels in one place, the players standing among each other.** I traced two of the twenty. At cope v One
  11:32 the engine reads a 4 v 5 and a 3 v 2, both at the flag stand, every player within a few hundred of a
  player of the other fight. At Men v Apes 5:04 it reads a 6 v 4 "at Apes's pit" and a 2 v 3 at Apes's back door,
  with three of the 6 v 4's Men standing at the back door 130 to 450 from Apes players of the other fight. These
  last 24 s and 32 s. 577 of the 1,278 episodes have the two fights under an aggro bubble apart at their closest.
  I expect these to be faults by the engine's own rules (a fight is its own when it stands an aggro bubble clear
  of the rest), whatever he answers.
- **Two groups a little apart**, 1,400 to 2,300, as at Dz v Team 6:18 to 6:32 and HC v cope 1:20. He called one of
  these one fight and the other two. That kind waits on his answer to the question already with him.

**The trace, read only, the same builder, after Step 1's measurement** (rule by rule, as 0a): cope v One 78c5bf08
11:21 to 11:44; Men v Apes 149fbdc6 4:44 to 5:15; Men v HC faec428a 13:10 to 13:26. For each: which rule keeps two
labels where the players stand among each other. And one count over the development set: of the 1,278 episodes,
how many last 12 s or more with the two fights within an aggro bubble of each other for most of their seconds,
and his marked rows among them. Step 2's first half is specified from that. One note for it: 0a shows Dz's two
smiters are not monks, so Dz had no monk in either fight and the monk test joined nothing; six of 0c's episodes
are of that shape.

### Step 5 (a split's end): the builder's questions 2 and 3

**Question 2, the measure of the merge: the direct test.** A monk of either group within casting range of one
player of the other, held 12 s. Those are R-1094's words, and he added the point himself: it "doesn't mean a monk
has to be in casting range of ALL the other groups players". Measured that way it falls at 13:19 and 11:07 on the
two ends he confirmed in so many words (13:22 and 11:08). The stored groups' measure ("most of the split with most
of the rest") puts HC v Team at 15:16. It is not his rule and is not used for a merge anywhere.

**Question 3, the place: where `_over` takes a split's players into a push before they are merged.** That is 105
of the 151 records. The telling's own ends that already sit on the merge (three or more of the rest standing with
him, 69 records, a second from it; two of the rest in a group of five or more, R-560 as built) stay exactly as
they are: they carry his confirmed ends, and on all eight records at his marked rows the told end is within 6 s of
the direct merge. So Step 5 is: `_over` does not read a split's players as part of a main-team push until the
direct merge; the record and its telling run on to that merge, or to another end the telling already has. Before
it is built, one run of Crew v hook fae27012 (it is not in the development set): the record's end, the told end
and the direct merge. Expected: the four told as a split to about 7:08.

Not Step 5, written down so it is not lost: 38 told ends stop for another reason (the next reading not holding 12
s, 31; off the ground 20 s, 7) a minute before any merge, and 15 records are never told as a split play. What
those players are told as in that minute is a question of cover for the round's grid. Twenty of them come to me
with links when Step 5 is handed in.

### Step 4 (the main team): 0d is the evidence the design asked for

Kept for when Step 4 starts; nothing to decide now. The name moves 972 times on 82 matches and 279 of its 1,136
stretches are under 12 s. A third of the moves (327) are one player crossing the nearness chain. The front-lane
line makes more moves than any other (337), and in 105 of them no chain changed at all: the count of who stands on
the front lane turned over by itself. That second finding is new, and the design's step 4 (a change must hold 12
s and say which line made it) is aimed at exactly it.

## (b) Item 2b's second hand-in: passes, with one mend before it joins

The three additions are as asked, the two notes are in, the plays are unchanged both ways, and the trace of Crew v
hook reads as his account: the four apart to 7:08 and merged at 7:10; Crew's main team 19.8 s away at 6:40 and 4.4
s at 7:10. The seconds item 2b was built for are now read.

**The mend: "merged by R-1094" must be the direct test.** The hand-in's first decision reads it from the stored
groups (most of the split with most of their team mates). Step 0 shows that measure runs two minutes late at HC v
Team and differs from the direct test on many records; its own count (median 40 s to the merge) is the stored
groups' figure, where the direct test gives 23.5 s. So the readings past a record's end stop too late on some
records. Replace it with the test as Step 0 measured it (a monk of either, by `_healers`, within CAST_R of one
player of the other, held 12 s), and give again where the 145 stop. At Crew v hook both give 7:10, so that check
does not move. It is one function and no play.

**One addition to the turn's figures.** "Crew's help in their fight at 6:56" is the first team mate of any kind.
His reason a split is its own team is the monks' reach, and the monk is 7 s short of casting range at 7:04. Store
both: the first team mate in its fight, as now, and the first second `own_monk` reads 0.

The other three decisions are agreed (the way out is where the slowest player walks back to; casting range in a
straight line; after the end, the players of the last reading).

**It joins round 6 once the mend is in.** If round 6 closes before that, it joins as it is with a line in
ENGINE_NOTES 52 saying the readings past a record's end use the stored groups' merge and stop late on some
records, and the mend is the next round's first small job.

## (c) For Denning

**No new question.** Two are with him from read 3 (close round 6 now or hold it for the rebuild; what makes the
Hammer's fight at HC v cope its own and the smiters' at Dz v Team part of the one fight), and set 3 is to mark.

One thing for him to know, no answer needed:
**Why the engine had five of Dz in the fight at 6:28.** It counts a player in a fight from up to six seconds
before his first hit, and then counts his team mates in because they stand near him. So a group running to a
fight was read as in it while still two screens away. It happens to a group of three or more, for six seconds or
longer, in 62 of the 82 matches checked. The mend is the one your answer gives: a player is in a fight from his
first hit, or from when he is standing in it, and not before. It is being measured against your marked rows
before it is built.

## Decided by Claude (his to overrule)

- An act counts from the second it is made; an act to come puts nobody in a fight.
- The earlier mend ("a fight ends when its last enemy leaves") is built only if the measurement shows it is still
  needed.
- R-1094's merge is always the direct test (a monk within casting range of one player of the other group, 12 s),
  never "most of one group with most of the other".
- Step 5 is in `_over` only; the telling's ends that already fall on the merge are not touched.
- No specification for a stand fight cut in two until the three traces and the count are read, and for the kind a
  little apart, until he has answered.

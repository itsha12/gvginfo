# Fable Analysis 29, read 6: Step 2a, and what follows a fight through time under his rule (8 December 2026)

Read whole: `rebuild-step2a.md`, `rebuild-step1.md`; of `rebuild-step2a/`, the trace of Crew v hook 07b6b99a 7:40
to 7:54 and the head of `4_twenty.md`. His commentary calls C24 and H19 (the cases two of the earlier lessons came
from), in `c40-engine-beside-commentary.md`. R-350, R-464, R-488, R-579 in the register. Run myself: his rule at
Men v RACK 16:44 to 17:08 (the failing row f1-45cf-34).
Not read: the other files of `rebuild-step2a/`, the code of `_followed`. So where this read says how the following
should work, it gives principles and tests, and the builder measures before anything is built.

## (a) What to do with `_followed`

### What 2a found, and what I take from it

His rule reads the second: his three calls to the player, fights a quarter as wide as anything built before
(2,312 seconds over 4,000 across, against 9,946 today and 14,158 for the old chain), and half the time to run.
With today's following laid on it, the Classic score is the best any reading has had: 319 pass, 3 fail, no passing
row lost, the five rows that Step 1 broke all passing. That part is settled: **the second is read by his rule.**

The bare second is not enough alone, and 2a shows why. Where a split kites defenders, players pass in and out of
casting range every few seconds: at Crew v hook 7:44 to 7:52 the bare second reads 8 v 4, then 7 v 4 and 1 v 4,
then 7 v 8, then 7 v 6. Nobody would tell a game that way, and his own rulings say so: a player counts in a fight
after 12 s (R-350), one away for less than 12 s has not left (R-579), a 4 v 4 that is a 3 v 4 for three seconds
was a 4 v 4 (R-488).

And today's following is the wrong thing to lay on it. It loses two of his calls, in three ways the builder names:
it divides a fight only after 12 s apart (HC v cope); it keeps a fight alive on a label carried by one enemy who
has gone elsewhere (Dz v Team); it merges two fights into one 5,899 across (situation 6 at 5:20).

### Two readings, not one

His calls and his 12-second rulings are about two different things, and the engine has kept them in one record.
- **The fight of the second** is who can influence whom now (R-1110). His three calls of 8 December are calls of
  a moment: "at that moment", "at precisely 6:28".
- **The fight as it is told** is what a report says the numbers were: steadied, so that a player who steps out for
  a few seconds has not changed the count. R-350, R-579 and R-488 were all ruled on rows that tell numbers (Men v
  RACK 12:06, "this is 7v7", with Men's Ranger eleven seconds on RACK's Bodyguard).

So both are stored. `fights_now` is the bare second, by his rule, with nothing laid on it. The followed fights are
built from it by his three rulings and nothing else. At HC v cope the Hammer is apart for eleven seconds: in the
second he is in a fight of his own, as he called it; as told, the main fight is 7 v 7 throughout, because eleven
seconds away is not having left, which is R-579 and his Men v RACK mark. I believe that is how he sees it, and it
is one question for him (section c), because it decides the test at HC v cope.

### The following, rebuilt: principles

No fight-level rule of merging or dividing, and no label that a player carries. Only a player, the fights of each
second, and his three rulings:

1. **The same fight from one second to the next** is the fight of the next second that holds most of its
   players. Nothing else carries a fight forward.
2. **Joining (R-350).** A player counts in a fight from the second the bare reading first has him in it, if he is
   in it for 12 s from then, shorter breaks not counted. A visit that ends sooner was never a join, unless it ends
   in his death or the death of a player he was on (R-464, the second half).
3. **Leaving (R-579).** He has left a fight when the bare reading has had him out of it for 12 s, dated from the
   second he went. Gone into another fight and counted there by 2, he has left from that same second.
4. **A fight that is over holds nobody.** When the bare reading has no living player of one team left in it, it
   has ended, and nobody is "away" from it. The five of Dz are in no fight from the death of Team's 7 Monk.
5. **Two fights coming together, or one coming apart, are only players joining and leaving by 2 and 3.** The
   larger part is the same fight (by 1). The players of the smaller join it, or leave it, each by his own 12
   seconds. So two fights are never told as one because one player stood between them for a moment, and a fight
   is not cut for a parting under 12 s.

`FIGHT_HOLD`, `FIGHT_ACT`, `FIGHT_CLOSE` and the acts are no part of this. If the measurement shows one is still
needed, that is a finding to hand in, not a thing to add.

### The next step, for the builder: Step 2c, measured first

Read only, in the logged copy, as 2a was.

**Build in the copy:** `fights_now` as 2a's reading; the following by principles 1 to 5 over it. And one variant
of `fights_now`, reported beside and not chosen: a hit or a hostile skill that landed between two players of the
two teams in that second also links them (a ranger shooting from beyond casting range has influenced his target).
A heal links nobody beyond casting range: some heals reach the whole party.

**Tests, each every two seconds, the two readings side by side:**
- Dz v Team 6:10 to 6:36. Told: the five in no fight from 6:24 until each arrives; at 6:28 one fight, Team's six
  on Dz's Mesmer, Monk 2 and Monk 3.
- Men v RACK 15:00 to 15:30. Told and bare: 4 v 2 and 3 v 5 from 15:10 to 15:24.
- HC v cope 1:10 to 1:34. Bare: the Hammer's fight apart 1:17 to 1:27. Told: 7 v 7, then 7 v 8 from 1:30. (This
  test follows his answer to the question in section c; if he answers the other way, I change it.)
- Situation 6, Crew v hook fae27012, whole: told 3 v 4 at the back door and 2 v 4 at the front from 5:20, never
  one fight across both; the two one at about 6:54 to 7:10.
- Crew v hook 07b6b99a 7:40 to 7:56: reported as it reads. I expect the told reading to be steadier than the bare
  second's; say what it is.
- Men v Apes 2:10 (his 5 v 3) kept. Men v hold 10:40 to 10:48, read from the split play as well as the fights:
  three defending.
- hdm v Men 3:56 to 4:24, Book v Crew 16:12, Dz v Team 4:36, Crew v hdm 7:18 to 7:30: as they read.

**Reports:**
1. The Classic score with the switch on; every row that differs from 2a's 319 and 3. For f1-5168-31, whether a
   numbers play for Men starts between 24:00 and 24:12 (its new check).
2. 0b's and 0c's counts again. Under these principles two told fights within casting range of each other for 12 s
   or more should be rare: list every one.
3. The widths again (seconds over 4,000, 5,000 and 7,000 across) and the twenty longest.
4. Player-seconds in a fight in each reading, and who is in a fight today and in none as told, by the kinds of
   2a's report 4.
5. How often the told reading and the bare second differ: player-seconds, and the count of stretches by length.
6. The variant: what it changes in the tests and the score.
7. The time a match takes.

**Stop and hand in, changing nothing, if:** the score falls below 319 and 3, or any row passing under 2a fails; or
the Dz v Team, Men v RACK or situation 6 tests are not met.

**Not in this step:** the plays reading `fights_now` anywhere. The plays read the told fights, as they read
`_followed` now. Which of the two the kill terms should read is decided later, from a table made both ways.

## (b) Step 1's three questions

1. **Keep the look-ahead for when a fight begins?** No look-ahead anywhere. Under his rule a fight begins when
   players of the two teams come within casting range, which is before the first hit and is where his rows mark
   it: all five rows that Step 1 broke pass under 2a. Step 1 is not built. Its root is 2a's.
2. **Dz's Monk 1, Monk 4 and Monk 5 at 6:30: in the fight or not yet arrived?** In it, by his rule: his chain
   links allies as well as enemies, so a player within casting range of a team mate who is in the fight is in it,
   however far the nearest enemy. 2a's bare second has all of Dz in at 6:30. He named 6:28 as the second they were
   not yet in.
3. **Is leaving out a heal to come right?** Yes, and it goes further: no act joins anybody, made or to come. The
   one exception being measured is a hit that has landed at range (the variant above).

Also settled by 2a: the read-3 mend ("a fight ends when its last enemy leaves") is principle 4 here, and comes
from the following, not from the reading of a second. `GVG_FIGHT_ONE_TEAM` and step 4b's monk-reach join come out
when Step 2 is built.

## (c) For Denning: one question

**A player off on his own for a few seconds: two fights at that moment, but still counted in the main fight when
the numbers are told?**

HC v cope, https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map, 1:17 to 1:27. By your rule (who
can cast on whom) HC's Hammer is in a fight of his own with cope's 4, apart from the main fight, for eleven
seconds; before and after it is one fight. You called it two fights at 1:20.

You have also ruled that a player away from his fight for less than 12 seconds has not left it. At Men v RACK
12:06 you said "this is 7v7" while Men's Ranger was eleven seconds on RACK's Bodyguard.

I read the two together like this, and the engine would store both:
- at the second, there are two fights (the Hammer's, and a 6 v 5): this is what the engine uses to say who could
  reach whom at a given moment;
- when the numbers of the main fight are told over those seconds, it was 7 v 7 throughout, because eleven seconds
  is too short for either team to do anything with a 6 v 5.

- (a) Yes, both: two fights at the moment, 7 v 7 as told. *Recommended.* It keeps your rule for the moment and
  your 12 seconds for what a report says.
- (b) No: for those eleven seconds the main fight should be told as 6 v 5, and the Hammer's as its own.
- (c) It depends (say on what: whether the player went off on purpose, or how far).
What to weigh: under (b) every few-second step out of casting range changes the numbers a report tells, and a
split that kites defenders would read as a new fight every few seconds.

**For him to know, no answer needed.** Your rule was laid under the engine and measured on all your marked rows:
319 of 322 pass, the most any reading has had, and it gives your three calls exactly, second by second. What was
wrong was how the engine carried a fight from one second to the next, and that is being rebuilt from your three
12-second rulings alone. One row will come back to you when it is: Men v RACK 16:50, which the old page told you
as Men up 8 v 6 at RACK's pit. By your rule it is 5 v 5 at the pit with three of Men on one RACK player beside it,
from 16:50 to about 17:02.

## Decided by Claude (his to overrule)

- The second is read by his rule (R-1110). Step 1 is not built.
- Two readings are stored: the fights of the second, and the fights as told, steadied by R-350, R-579 and R-488
  and nothing else.
- The following has no rule for merging or dividing fights: only players joining and leaving.
- A fight that is over holds nobody.
- A heal links nobody beyond casting range; whether a hit landed at range links is measured, not decided.
- The plays read the told fights; what the kill terms read is decided later from a table made both ways.

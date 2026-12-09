# Fable Analysis 29, read 7: Step 2c, and my five principles (8 December 2026)

Read whole: `rebuild-step2c.md`. Read again for this: R-350, R-488, R-579, R-1092, R-1093, R-1094, R-1110 in the
register, word by word; Fable Analysis 28's first read of item 1 (its sections 1, 2 and 5); my own count of his 67
marked numbers rows (read 5). Not read: the files of `rebuild-step2c/`, the code of `_followed`. No replay opened
for this read.

## (a) What 2c shows

### The principles were wrong, not the build

The builder built what read 6 said, added the one thing it could not work without ("resume"), ran it beside, and
stopped. The measurement says three things, and all three are faults of my specification.

**1. One of my tests was not a test of a fight at all.** I asked that situation 6 be told as "3 v 4 at the back
door from 5:20". From 5:26 to 5:38 hook's three stand beyond casting range of Crew's four, giving ground. By his
own rule (R-1110) nobody there can influence anybody at those seconds, so there is no fight then. The "three
against four" in his account is the split and its **answer**, and R-1093 defines the answer as "the defenders
fighting it, or giving ground in front of it while it follows them". That is a name for what a group is doing, and
it is held across seconds in which nobody is in reach. Fable Analysis 28 had already settled exactly this in its
first read of item 1 ("it belongs to item 2, not to the fights... The fight between them is whatever the fights
say, second by second") and had passed situation 6 on those terms. I read that note on taking over and still
wrote the test into the fights. The builder's finding 1 ("casting range does not hold a fight whose defenders
give ground") is true and is not a fault of his rule: a fight that is not being fought is not held. What holds
the three against the four is the split record's answer, which is Step 6.

**2. Principle 1 and principle 5 do not survive flicker.** I wrote that nothing carries a fight forward but "most
of its players in the next second's fight", and that two fights coming together are only players joining one by
one. Read strictly, a fight the bare second loses for two seconds is over and everybody waits twelve seconds
again; and when two fights touch, the smaller one has no body the next second, so its players are told in no
fight at all. Team's Ritualist at Dz v Team 6:28 is that case: told out of a fight he is standing in. The rules of
`_followed` that I threw out (a division and a merge each held twelve seconds, the larger keeping its name) exist
for this. I removed them because they were not among his three rulings, without reading what they were for.

**3. His marked rows do not agree with a following built from the bare reach alone.** Under 2a, his rule for the
second with today's following on it, 319 rows pass and none that passes today is lost. Under my principles 313
pass and seven passing rows fail. The principles let go 113,000 to 160,000 player-seconds that today's following
holds in a fight at 1,250 to 2,600 from the nearest player of it, and three of the seven rows lose their numbers
play for that reason.

So the order of evidence is now plain, and it is not the order I assumed in read 6:
- **the second:** his rule. Three calls exact, every pair he named in range, fights a quarter as wide. Settled.
- **the following:** today's `_followed` over his rule (2a) is the best reading there has been on his rows. It is
  not to be replaced by principles. It has faults, and they are mended one at a time, each traced first.

**For WRONG-TURNS, one line (mine):** "8 Dec 2026. The following of a fight respecified as five principles from
his three 12-second rulings alone (Fable Analysis 29, read 6), without reading what `_followed`'s own rules of
merging and dividing were for, and with a test (situation 6 told 3 v 4 from 5:20) that is a test of the answer's
name, not of a fight, as Fable Analysis 28's read of item 1 had already said. Measured before it was built: seven
passing rows failed. The rule: a reading that scores best on his rows is mended by trace, not replaced by
principle; and a test is checked against the reads already filed on that game before it is written."

### What is kept from 2c

- `fights_now`, the bare second by his rule, is stored as a fact beside the followed fights. It is his three
  calls, it costs a fifth of a second a match, and it is the thing to trace every fault of the following against.
- "Resume" is right in kind (R-579 said of a fight) and is noted for the trace below; it is not built here.
- A hit landed at range does **not** link players: it keeps Men v Apes 2:10 and nothing else, and it makes fights
  wide again (436 s over 7,000 across against 58). The variant is closed. Men v Apes 2:10 is kept by the following
  under 2a, which is where it belongs.

### The next step for the builder: Step 2 built as 2a, then four traces

**Build, on `r6-rebuild`, behind the fights switch:**
- `_acts_raw` returns the fights of a second by his rule (2a's block): every living player linked to every living
  player of either team within `CAST_R` by `_reach`, the links followed player to player. `_followed` unchanged.
- `fights_now` stored beside the followed fights in the record, read by nothing.
- `GVG_FIGHT_ONE_TEAM` and step 4b's monk-reach join come out.
Checks: switch off equals main in plays and records; switch on 319 pass and 3 fail, the same three, `jobs.selfcheck`
0; `compare.py` against 83c34bf5. If the score is not 319 and 3, stop.

**Then, read only, on that build. Each is a trace as 0a was: rule by rule, second by second.**
- **T1. Dz v Team 6:18 to 6:32.** Why Team's Warrior still carries the label of the fight on Team's 7 Monk after
  he has gone to the stand at 6:20, so that the five of Dz are told in a fight with him at 6:28. The bare second
  has them in none from 6:24.
- **T2. Situation 6, Crew v hook fae27012, 5:16 to 5:30.** Which rule makes one fight 5,899 across from 5:20 to
  5:26, where the bare second has two.
- **T3. Two followed fights within casting range of each other for 12 s or more** (62 episodes under 2a). Under
  his rule they are one fight. Which rule keeps two names; three of them traced; and whether a merge that is
  dated from the first second the bare reading has one fight, held 12 s, breaks under 12 s forgiven, would
  have joined them. That last part is a count, not a build.
- **T4. Players the following holds that his rule lets go.** Every stretch in which a player is told in a fight
  while `fights_now` has him in none for 12 s or more running: player-seconds, stretches by length, by the kinds
  of 2a's report 4, and twenty at random with links for me to read against the replay. With it the twenty longest
  stretches of a followed fight over 4,000 across, and what holds each. This is the size of the real difference
  between his rule and the following, and nobody has looked at it.
- **Also, one line each:** where Men's 7 v 8 starts at Men v Crew 24:00 under this build and why not at the death
  (R-1109; f1-5168-31's new check wants 24:00 to 24:12); and f1-45cf-34, Men v RACK 16:50, as it reads from 16:44
  to 17:10 in both readings.

Nothing is mended from T1 to T4 until I have read them. I expect each to end in a small change to one rule of
`_followed`, with 319 and 3 as the floor.

### Two notes for later steps, from 2c

- **Step 4 (the main team's parts).** The design says a team's players in the same fight are one part. Situation 6
  shows that is not quite his rule: from 6:48 the bare second has one fight, because hook's seven stand between
  Crew's two groups, while Crew's two groups are not merged until 7:10 by R-1094 (a monk in casting range). A
  team's parts are told by its own players' reach, not by sharing a fight through the enemy. I amend the design
  when Step 4 starts.
- **Step 6 (the answer).** The split and its answer hold "three against four" across the seconds nobody is in
  reach. That is where his account of situation 6 is tested, with R-1092's ends.

## (b) The question to him from read 6: it stands as written

Both readings on the table tell HC v cope 1:17 to 1:27 as one fight, 7 v 7, with the Hammer's eleven seconds apart
visible only in the second. His answer still decides whether that is right, and nothing in 2c changes how it is
put. One fact from 2c belongs beside it when it is relayed, because it is the same question on his other call:
at Dz v Team 6:28 he counted Team's six, and one of the six (Team's Ritualist) had walked into range that second
and walked off again inside twelve seconds. In the second he is in the fight; whether a report counts him is the
12-second rule again.

## (c) For Denning

**Nothing new to answer.** The one question from read 6 is still with him.

For him to know, plainly: read 6 proposed rebuilding how the engine carries a fight from one second to the next
from your three 12-second rulings alone. It was measured before anything was built, and it was worse than what
there is: seven of your rows that pass today failed. That proposal is withdrawn. What stands is your rule for the
second, laid under the following the engine already has: 319 of your 322 rows pass on it, the best yet. Its known
faults (the five of Dz at 6:28, and one moment in situation 6) are being traced one at a time.

## Decided by Claude (his to overrule)

- Read 6's five principles are withdrawn. The following stays `_followed`, mended by trace.
- Step 2 is built as 2a, with the bare second stored beside it.
- A hit landed at range links nobody.
- The "three against four" of situation 6 is tested on the split's answer (Step 6), not on the fights.
- A team's parts are told by its own players' reach (R-1094), not by being in one fight; the main-team design is
  amended on that when Step 4 starts.

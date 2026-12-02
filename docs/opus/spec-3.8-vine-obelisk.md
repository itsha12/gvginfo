# Specification 3.8: Druid's Isle's vine seed and Isle of Meditation's obelisk (Opus, 2026-12-02)

For the Reading lane, round 2's step 9 (PLAN 8). It replaces section 3.8 of `execution-round2-draft.md`, which was drawn
from one replay and the counted matches of 30 November; every figure below is from **all stored matches since
6 September**: 124 of Druid's Isle and 153 of Isle of Meditation (a scratch script outside the repository, reading
`origin/replays` as stored; nothing in `tools/replay_analysis/` was touched). Reading checks each "Check first" item on
the data before building (R-707) and says the figures it finds.

Rulings it rests on: R-878, R-928 to R-930 (the seed: one decision of the opening, four answers, both costs as figures,
the seed and vine as the game has them); R-882 (the flag's way is execution); R-931, R-937, R-970 (the obelisk: a cap is
a cap, one line a cap for now, read 2 to 3 s early: a check, R-452); R-969 (a cap with no player gets a team); R-971 (no
vine seed in the win model for now: nothing here is priced by a new candidate).

## 1. What each report row gains

| Report row (PLAN 12) | What this adds | Read | Priced |
|---|---|---|---|
| The opening: the halls' first-minute errands, **Druid's Isle's vine seed** | each team's answer (own circle, their circle, kept home, capped later), time, carrier, those with him, whose seed | decision of the opening (R-878, R-928) | not by the win model (R-971); the play's own costs said as figures (R-929); no verdict |
| **The way the flag is run** (step 10) | the vine state each second: a run home over its own vine or the long way | execution (R-882) | flag seconds, as step 10 sets them |
| **Splits and their answer**, and **A push on a flagger** | the crossings: who went over which vine, into whose base | read as the split it is (R-928) | the split's own account |
| **New row, to be added by Fable: Isle of Meditation's obelisk** (not a first-minute errand, R-936) | each cap: team, runner, second; who holds it from then; the Fireballs it threw at the other team (hits, by player) | one line a cap (R-937) | none; R-937's second look is a question for him (section 5) |

## 2. The vine seed: what the data shows

**The seeds are in gvg.report's flag objects (`Match.extras().flag_objects`), but neither id is the seed's name.**
- Each match opens with four objects: the two flags at their spawns and the two seeds at their seed points inside the
  bases (labels: "Vine seed" at (-2373, 3970) and (2243, -4218); the objects lie at (-2729, 3994) and (2809, -4273)).
  The type id of the two seed objects is 47 and 48 in most matches, 349 and 350 in some: read it from the opening
  objects, never as a constant.
- **The object id is a slot**, used again by later flags (chic v ohno, 36324033: object 46 is A's seed at the start and a
  flag at 2:46). **The type id follows the seed, until it doesn't:** it is given anew when a seed is put down where it
  last lay in the pregame (Team v Apes, f4c0236f: B's seed, type 48, lies at (3167, -6788) at -0:38 and is listed again
  there as type 3406 at -0:25; type 3406 is what reaches A's circle at 1:21), and after the first stand captures the
  seed type ids are given to new flags at the spawns (chic v ohno: type 47 appears at a flag spawn at 3:23).
- **The reading that holds on all 124 matches:** a seed's types are its opening type, plus a type that appears within 60
  of the seed's last place with no flag event within 2 s; a type stops being a seed's from the moment an object of it
  appears at a flag spawn or the stand. With it, 110 seed objects reach a capping circle (within 250 of the outer "Vine
  seed" labels, (-2597, 1378) and (2409, -1664)); of all objects at a circle, 7 more are flag drops (the timeline has
  the carrier's drop) and 7 are told by neither (6 after 1:30).
- **The check that the type follows the seed:** of the 75 seeds at a circle by 1:30, the carrier (gvg.report's carrier
  inference at that second) is of the seed's own team in **75 of 75**. A wrong type would have shown stolen seeds in the
  opening.
- **The seeds do not pollute the flag reading.** No seed carry is in the flag timeline (`flags`: of 110 seed caps, none
  has a drop or capture by its carrier within 2 s), and `moments.py` reads flag objects only at the spawn spot, where no
  seed lies. One place to watch: `lying` (moments.py, every flag object, to place a put-down) includes the seed objects;
  Reading says how many plays change if seed objects are taken out of it.

**What teams do with it** (each seed read once, at its first circle; 248 seeds in 124 matches, one match with no sides):

| Answer (R-928) | Seeds | Note |
|---|---|---|
| Kept home: never at a circle | 137 | 55% |
| Own circle, by 1:30 | 48 | the opening's cluster: 0:23 to 1:30, half by 0:30 |
| Their circle, by 1:30 | 27 | a way into their base for a split, from 0:25 |
| Capped later, own circle | 15 + 5 stolen | from 1:32 to the end |
| Capped later, their circle | 10 + 4 stolen | |

Carriers by 1:30: Dervish 22, Warrior 15, Elementalist 11, Monk 11, Ranger 6, Ritualist 5, Necromancer 3, Paragon 1,
Assassin 1.

Worked examples (links with the second to look at):
- chic v ohno, chic's Kam puts chic's seed on chic's own circle at 0:30: https://gvg.report/report/36324033-17d1-5c4f-aec6-529c6826c51a#map
- Fun v Free, both teams put their own seed on the other's circle, Fun at 0:26 and Free at 0:29: https://gvg.report/report/c7616e4e-ca6f-5153-abb8-6ee663f107b8#map
- cope v EDGE, EDGE's seed on cope's circle at 0:33: https://gvg.report/report/6f77ff0b-df5c-5c05-a865-442380ecb92c#map
- A stolen seed, later: OG v 옷옷옷옷, OG put 옷옷옷옷's seed on OG's circle at 1:47: https://gvg.report/report/8d3f3d56-d666-56e4-ad16-7a6f3c2042c0#map

**Check first (step 9's step 0), on the nine "stolen" seeds and the 17 below:** all nine stolen seeds are after 1:30
(1:47 to 20:35). A late stolen seed is the one place a flag given a seed's old type could pass for a seed. Reading looks
at three by eye (OG v 옷옷옷옷 1:47 above; One v Men 2:19, https://gvg.report/report/9c9f7436-11d7-5283-a5aa-cbcc5f68bb77#map;
Book v hook 4:48, https://gvg.report/report/68400b6e-739a-59f6-aaa0-002a5c87cbd1#map) and says whether each is a seed. A
cap and a drop beside a circle look the same in the record: in 17 of the 110, the same seed is seen again elsewhere
afterwards, so it was put down by the circle and taken up, not capped (or a later flag was given its type). **The
cap is the seed's last record at a circle; a seed seen again after it was not capped there.**

**The vine's path is not in the labels, and must be found from the data before crossings are read.** The labels'
"Bridge" areas do not mark where the vine runs: a player stands in A's Bridge area in matches where A's seed was never
capped (the area overlaps the base's own floor), and notes 39's crossing found 55 bases "crossed" with no seed capped.
The way to find it (tried here, Reading to finish): cut the ground round each circle into 150-unit cells; a cell on the
vine is one reached in matches where that circle was capped, after the cap, and in none of the matches where it never
was. Base B gives a clear line of such cells (from the circle towards (1960, -4060), each reached in 9 to 18 of the 56
capped matches and in none of the 68 others). Base A gives only two cells so far ((-1547, 3028) and (-947, 3328), 16 and
11 of 54 against none of 70): Reading draws both paths from these cells and checks them on the first crossing after
each early cap. Until the path is drawn, **no crossing is read** (R-460: a crossing on a guessed path would be a wrong
row, not a blank).

## 3. The vine seed: what Reading builds

1. **`seeds`** on the match (beside the flag lives): for each seed, its chain of records (second, place, carrier and
   team from the carrier inference where there is one), its answer (R-928: own circle, their circle, kept home,
   capped later, the last after 1:30), whose seed it was, who carried it, whether it was stolen (carried by the other
   team), and those with the carrier as it reached the circle (players within `common.CAST_R` of him). A seed that
   reaches a circle and is seen again after is no cap.
2. **`vines`**: each base's vine up from its cap to the match's end (R-930: it stays up). A circle capped twice is
   impossible in the game: if it is read, the run stops (R-460) and says which match.
3. **Crossings**, once the path is drawn (section 2): every crossing, with the vine, the player, his team and whether
   it took him into his own base or theirs. Read by step 10 (a run home over its own vine; the long way before the
   vine is up is no fault) and by the split and push readings (a split through the vine is the split it is, R-928).
4. **The costs, as figures beside the decision** (R-929), no verdict: the enemy's entries into a team's base over that
   team's own vine, with what they took (NPCs killed, players killed, a flag); the carrier's seconds away from the stand
   at the start, and of those who went with him, until they reach the stand or a fight. No price by the win model
   (R-971), no candidate; R-971's finding is read again once this is built (that is his word: "to be read again once
   the engine reads the seed").
5. **Said by:** an `execution.say_*` for each (Sentences words it; Report shows it on the opening's account and the
   team report's opening).

## 4. The obelisk: what the data shows and what Reading builds

**Where it is.** The obelisk is the Flag stand label at **(4283, 1522)**; the stand that gives morale is (1811, 1547)
(the Flag stand area holds it; `data/maps/auto/358.json` stand (1839, 1532)). `jobs.py` and `moments.py` already take
"the other stand" correctly.

**A cap, read so on all 153 matches:** a flag appears at a team's spawn with no stand capture within 5 s (what
`flag_backs` reads as a return) **and** a living player stands within 400 of the obelisk at that second. With it:
**120 caps in 79 of 153 matches, 67 in the first minute** (R-970 counted 84 in 61 of 130 by the engine's own reading;
the proportion holds). 106 have players of one team only at the obelisk; 14 have both (the team is the last carrier's;
Reading checks those 14). 258 spawn flags with no one at the obelisk are the ordinary returns.
- His four caps: chic v True, chic at 0:28.9 (his 0:30); mddl v hold, hold at 0:31.7 (his 0:33); MBP v Dz, Dz at 0:38.3
  (his 0:40); True v Apes, True at 1:22.4 (his 1:27). Fun v hook's three drops at the obelisk (0:58, 2:30, 3:45) are not
  read as caps (R-931); the rule finds one cap there, hook's at 15:49, for Reading to check by eye:
  https://gvg.report/report/0e2a7988-e373-516e-af33-d673edbcf52c#map
- **A second witness confirms every cap: the Fireballs.** The beach statues' Fireballs are in the record as damage
  hints, skill 1318 "Fireball obelisk", with their target (no amount: the damage rows beside them are other players'
  hits). In 71 matches they land; after a cap read by the rule, **935 of 935 hits are on the team that does not hold
  the obelisk, none on the holder**; 108 fall after a cap whose team is not yet told (the 14 above) and 23 before any cap
  is read (a missed cap: Reading lists those matches). So the holder can be checked against the Fireballs at every
  batch; a hit on the holder stops the run (R-460).

**The second, read 2 to 3 s early (R-970: a check).** The cause, from the four: the engine takes the flag's second
with its tenth dropped (0:28.9 told as 0:28), and the game's message comes 1.1 to 1.7 s after the record's flag at the
spawn (1.1, 1.3, 1.7; True v Apes 4.6, to be looked at). The main stand has no such gap (`flag_backs`: the spawn flag
within half a second of the capture message), and the match's own clock (step 12, R-907) is applied from 3 s only
(Reading checks that none of the four is among its offset matches). So the mend is two parts: (1) the second kept to the tenth, rounded where it is told (this
alone gives 0:29 and 0:32 for 0:30 and 0:33); (2) the remaining second is the game's: the put-down at the obelisk comes
first, the capture message after it. **No fixed lag is added to answer two rows (R-465).** Reading reads the put-down
time (the carrier's drop in the timeline, or his arrival within 400) and the spawn flag's, on all 120, and says
whether the message is the spawn flag plus a steady lag; it is set only if the four of his agree with it and he marks
two more (four more caps, with their record seconds, are given to him by the coordinator for his times: Reading picks
them).

**What Reading builds for the obelisk now (R-937):** `obelisk` on the match: each cap (team, runner, second as above,
the flag it spent: the run's own cost as `jobs.py` tells a run to the Obelisk flag stand now), who holds it from each
cap to the next, and the Fireball hits on each team while it is held (count, by player; deaths with a Fireball in
their last 5 s). No family, no price, no verdict. A cap with no player at the obelisk and no carrier (as R-969 for the
stand): given to the team whose players stand there, else to the team the next Fireball spares; still none, the run
stops.

## 5. For him (via the coordinator), not built before his word

**R-937's second look (R-970 asks for it).** He ruled one line a cap when he was told of 2 caps in 80 matches. The
obelisk is in fact capped in about half the matches on Isle of Meditation (79 of 153), nearly always in the first
minute (67 of 120 caps), and the Fireballs that follow land only on the team without it (935 of 935). The win-model
check of 1 December (`unpriced-actions.md`, second pass) read Fireballs landing on the enemy as +9.2 points beyond the
price, with a wide range (+0.2 to +16.9, 65 matches): too few to call. Options: (a) keep one line a cap (R-937); (b)
the one line, plus who holds it and the Fireball hits each team took, as figures in the opening and the team report
(no price, no verdict), which section 4 builds anyway; (c) the cap as a decision of the opening, like the vine seed:
cap it in the first minute or not, said with its costs. Recommended: (b) now; (c) once the held-out test can be run on
it (it waits for the same count as the vine seed's).

## 6. Decided by Claude (his to overrule)
- A seed's "at the start" is by 1:30, as the old draft had it (the opening's cluster ends at 1:30 here too: the latest
  early cap 1:29.8, the next 1:32).
- A circle is within 250 of the outer "Vine seed" label (the 110 seed objects at a circle lie 30 to 185 from it); the
  obelisk is within 400 (as `jobs.py`).
- The holder of the obelisk is the last cap's team; a cap with players of both teams there takes the last carrier's.

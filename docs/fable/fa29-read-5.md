# Fable Analysis 29, read 5: what makes a fight, in his words, run against the engine (8 December 2026)

**Measured for it, myself, before anything is proposed** (the engine of `r6-fights` 83c34bf5 outside the repository;
scratch scripts `cast.py`, `slots.py`, `rows.py` in my scratchpad). His rule was run as he states it: every living
player linked to every player of either team within casting range (`CAST_R`, 1,250, by the engine's own reach), the
links followed player to player, and each linked set with both teams in it called a fight. Run on: Dz v Team 6:28;
HC v cope 1:14, 1:20, 1:26, 1:30; Men v RACK 15:10 and 15:20; Crew v hook fae27012 5:20 and 7:41; cope v One 11:32;
Men v Apes 5:04; hdm v Men 4:15; and the first twelve seconds of each of his 67 marked numbers rows. Each also at
reaches of 1,000, 1,400, 1,500, 1,600, 1,800 and 2,100 to see how much rests on the figure.
**Not done:** nothing over the whole development set; no play made from it; no 12-second rule applied to it (it is
the bare second); the code of `_acts_raw` and `_followed` not read.

## (a) What his answer means

### His rule

A fight is everybody who can influence one another, linked player to player: "The 5 of Team can cast on the 2 of
Dz so is in the fight with him, who is in the fight with 3 of team, who is in the fight with 3 of Dz, who is in the
fight with 6 of Team..." Allies and enemies alike. Two fights are separate when "no one in either fight at that
moment can influence another".

### Does it make sense? Yes, with no correction. Every pair he names is in casting range as measured

Dz v Team 6:28, by party slot, the distance between each pair he named (casting range is 1,250):

| He says | Measured |
|---|---|
| Dz's 3 can cast on Team's 6 | 921 |
| Team's 6 can cast on Team's 2 and 8 | 894 and 467 |
| "and possibly in range (or very very close to in range) of the 3 of team" | 1,367: just outside, as he judged |
| Dz's 2 can cast on Team's 3 and Team's 5 | 254 and 797 |
| Dz's 3 can cast on Team's 3 | 459 |
| Team's 6 can cast on Team's 4 | 853 |
| Team's 2 and 4 can cast on Dz's 7 | 100 and 925 |

The one link between what the engine had as two fights is the first row: Dz's 3 (a smiter) and Team's 6 (the
Prot), 921 apart. The five of Dz he left out are 2,069 or more from anybody in it.

One small note on HC v cope 1:20, not a correction: cope's 8 Monk is 1,468 from cope's 4, a little outside casting
range ("very close (if not in range already)" was right), and inside it by 1:26.

### His rule, run on the three games: it gives his three calls exactly

| Game, time | He sees | His rule at casting range | The engine today (switch on) |
|---|---|---|---|
| HC v cope 1:20 | Hammer's fight apart; main fight 6 v 5 | HC's Hammer and cope's 4 apart from a 6 v 5; cope's 8 Monk 1,468 off, joining by 1:26 | 1 v 2 and 6 v 5 |
| Dz v Team 6:28 | one fight, 6 v 3; five of Dz not in it | one fight, Team's six on Dz's three; the five apart, 2,069 off | 6 v 4 and 2 v 2 |
| Men v RACK 15:10 | 4 v 2, and 3 v 5 at RACK's front door | 4 v 2 and 3 v 5 | the same |

And beyond the three:
- **HC v cope 1:30:** his rule gives one fight, 7 v 8. That is the row he marked correct on the old page (f1-3d0f-9,
  "7 v 8, the flag stand"). The engine today still reads two there. So his mark at 1:30 and his call at 1:20 do not
  disagree: the Hammer's fight is its own at 1:20 and has joined the rest by 1:30.
- **The two fights I found standing among each other** (read 4): cope v One 11:32 and Men v Apes 5:04 each come
  out as one fight under his rule, 6 v 6 and 8 v 6.
- **Crew v hook 5:20 (situation 6):** Crew's four against hook's three at the back door, a second fight at the
  front, and hook's Stand Mes and Warrior 1 in neither. That is R-1093 as he ruled it.

**How much rests on the figure.** At 1,000 it breaks Men v RACK (two of the chasers fall out of their fight). At
1,500 it breaks it the other way (the chase and the front door become one 7 v 7; the nearest two players of the
two fights are 1,405 apart). From 1,250 to 1,400 all three hold. So it is casting range that reads his calls, not
a wider or narrower reach, and the margin at Men v RACK is thin: 155.

### On his marked rows

His 67 marked-correct numbers rows, the first twelve seconds of each: does a fight with the numbers shown on the
row exist?

| | In most of those seconds | In at least one |
|---|---|---|
| His rule, the bare second, no smoothing | 47 | 59 |
| The engine today, switch on (the fights by who has hit whom, with their 12-second rules) | 41 | 54 |
| The engine on main, switch off (the page he marked) | 50 | 64 |

A rough test and it says so: the rows were marked on the old page, so the old reading matches nearly by
construction, and his rule here has none of the 12-second rules that steady a count. Bare, it already does better
than the fights built in rounds 5 and 6.

### What this means: fault 2 is not a side fault. It is the root

The fights of rounds 5 and 6 read a second from **who has hit whom**. He reads it from **who can reach whom**. Two
players of one team side by side who are hitting different enemies are, to the engine, in two fights; to him they
are in one, because each can cast on the other. That is every "two labels in one place" of read 4. And it is
fault 1 as well: five players 2,000 away who are about to hit somebody are in the fight to the engine and not to
him, because nobody in it can reach them.

**This reverses a line of ours, and I want that said plainly.** DIRECTION says no group is ever made by a chain "in
any form", and WRONG-TURNS 39 says no group is made by chaining a pairwise test. Those were Fable's lessons, drawn
from the old chain (a reach of 1,600, held out to 2,100 and to 2,600 on an act) and from a chain of twelve-second
votes. His own words now describe a chain, link by link, and at his own reach it reads his calls where both of
ours do not. The old chain's fault was its reach, not that it was a chain: at 2,100 it reads Dz v Team as 8 v 6,
which is what the old page gave him at 6:28. DIRECTION's line is to read: no group by a chain at any reach but his,
and none built on a vote.

What must be kept from rounds 5 and 6, because his rule does not replace it: the following of a fight through
time (a player counts after 12 s, R-350; away for less he has not left, R-579; joining and leaving read from
movement, R-464). His rule is the reading of one second. `_followed` stays on top of it.

### Step 2, specified: measured first, then built

For the rebuild's Fable builder. It likely takes Step 1 with it: with the second read from reach, an act to come
puts nobody in a fight. So **Step 1's measurement is handed in as planned, and Step 1 is not built until this
measurement is read beside it.**

**Step 2a. Measure, read only, in the logged copy** (no engine file changed). The raw fights of a second
(`_acts_raw`'s job) read as he reads them:
- every living player linked to every living player of either team within `CAST_R` of him, by `_reach` (teleporters
  as now);
- links followed player to player; a linked set holding both teams is a fight; a linked set of one team is a group
  in no fight;
- nothing else: no act joins anybody, made or to come.
`_followed` reads these as it reads the raw fights now, unchanged.

Report:
1. His three calls, every two seconds: HC v cope 1:10 to 1:34; Dz v Team 6:10 to 6:36; Men v RACK 15:00 to 15:30.
   Wanted: the table above, and at Dz v Team the five in no fight until each is in reach.
2. The Classic score with the switch on, the eight failing rows one by one, and every passing row that fails.
3. The twenty of 0c again, and 0b's and 0c's counts again.
4. **Who it drops that the engine now holds by an act at range**, as a count and twenty with links: a ranger
   hitting from beyond casting range, a monk healing from just outside it (cope's 8 Monk at HC v cope 1:20 is one).
   Named tests: Men v Apes 2:10 (his 5 v 3, the case the long reach was made for) and Men v hold 10:40 (three
   defending).
5. **How wide it strings a fight**: the seconds a fight is over 4,000 across, against today's and the old chain's
   (8,830 to 10,070, and 14,252), and the twenty longest. A chain of players each within casting range of the next
   can reach a long way; this is where his rule could go wrong, and nobody has measured it.
6. The cases the earlier lessons were drawn from, each as it then reads: Crew v hook fae27012 7:41 (WRONG-TURNS
   39) and situation 6 whole; hdm v Men 3:56 to 4:24 (two fights in one line on a lane); Men v RACK 13:32; Book v
   Crew 16:12; Dz v Team 4:36; the Crew v hdm game of R-464 (its Air Ele back in the fight at 7:22 and its 8 Monk
   out at 7:28); and the far pairs that step A of item 1 gave back (58,316 player-seconds).
7. How long a match takes to read.

**Stop and hand in, changing nothing, if:** Men v RACK 15:10 does not hold through 15:00 to 15:30 (its margin is
155); or any of his three calls is lost; or more Classic rows fail than the eight today.

**Step 2b. Build**, only on my word after 2a is read. What I expect to say, so the builder can see where it is
going: `_acts_raw` replaced by 2a's reading; whether a hit or a heal made at range adds a link is decided from
report 4, not before; `GVG_FIGHT_ONE_TEAM` and the monk-reach join of item 1 (step 4b) come out, since his rule
does their work.

## (b) The ruling, and the review key

- **R-1110.** What a fight is. Players are in the same fight when they can influence one another, linked player to
  player: a player is in a fight with everyone he can cast on, ally or enemy, and with everyone they can cast on in
  turn. Two fights are separate when nobody in one can influence anybody in the other. (2026-12-08, Fable Analysis
  29's read 3, question 2. HC v cope, https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map, 1:20:
  "no one in either fight at that moment can influence another. They are distinct fights. the 4 of cope isn't near
  any allies. It can cast on the 1 of HC, but no one else. The 1 of HC can attack people in his aggro bubble but no
  one else. The 8 monk of cope is very close (if not in range already) of casting on the 4 of cope. Those three
  players are the only ones at that moment that can influence the fight." Dz v Team,
  https://gvg.report/report/15a20f7a-0112-519a-a5f9-797a6822bf1b#map, 6:28: "it is a joined fight. [...] The 5 of
  Team can cast on the 2 of Dz so is in the fight with him, who is in the fight with 3 of team, who is in the fight
  with 3 of Dz, who is in the fight with 6 of Team, who is in the fight with the 8, 4, and 2 of Team, who is in the
  fight with the 7 of Dz.") Measured on the three games he called: at casting range it gives each of his calls, and
  every pair he names at Dz v Team is within it. Completes R-1105 (the part marked not yet a ruling). Sits under
  R-350, R-464 and R-579, which say when a player counts and when he has left. Amends the engine's reading of a
  fight by who has hit whom (round 5, item 9) and withdraws WRONG-TURNS 39's "no group is ever made by chaining a
  pairwise test" as a rule: the fault there was the reach and the vote.
- **Round 6 closes now** (the same message: "We can close round 6 now."). A plan decision, not a ruling of the
  game: read 3, question 1, option a. The rebuild is round 7.

**The review key, his words added to two rows** (the open checks drafted in read 3 stand):
- **f1-15a2-16, Dz v Team 6:28:** add "At 6:28, it is a joined fight", with his chain as quoted in R-1110. The open
  check is unchanged: one fight, Team's six and Dz's Mesmer, Monk 2 and Monk 3 (his 7, 2 and 3 of Dz); the other
  five of Dz in none.
- **f1-3d0f-9, HC v cope:** add his sentence on 1:20 as quoted in R-1110. The open check of read 3 is changed in
  one point: at 1:20 HC's Hammer and cope's Mes/A are a fight of their own, with cope's 8 Monk counted in it from
  when he is in casting range (by 1:26); and at 1:30 it is one fight, 7 v 8, which is his mark on the row.

**Other pages for the same builder:** `docs/DEFINITIONS.md`, the line on what a fight is; a **Denning:** line on
the tactics page in his words; `docs/fable/DIRECTION.md`, "Not to be repeated" (the chain line amended as above;
my new head for that file, `fa29-direction-head.md`, gets the same line); WRONG-TURNS 39 marked amended by R-1110.

## (c) For Denning

**Nothing to answer.** What he should be told:

Yes, it makes sense, and it checks out exactly. I measured every pair you named at Dz v Team 6:28 and each is in
casting range; the one you called "possibly" (Team's 6 on Team's 3) is 1,367, just outside. I then ran your rule
as you said it, link by link at casting range, on the three games. It gives your three calls: the Hammer's fight
apart at HC v cope 1:20, one fight of six on three at Dz v Team with the five not in it, and the chase apart from
the front door at Men v RACK. It also gives 7 v 8 at HC v cope 1:30, the row you marked correct weeks ago. On your
67 marked numbers rows it already reads your numbers more often than the fights we built in the last two rounds.

So the engine's fights are being rebuilt on your rule: who can cast on whom, in place of who has hit whom. It is
measured against all your marked rows first. Two things that measurement will show, and that may come back to you
as examples to call: how far a chain of players can stretch one fight across the map, and whether a ranger or a
monk acting from just outside casting range is in the fight.

## Decided by Claude (his to overrule)

- "Can cast on" is read as within casting range (the engine's `CAST_R`, 1,250), for every profession alike.
- His rule is the reading of one second; the 12-second rules for joining and leaving stay on top of it.
- Step 1 is not built until Step 2's measurement has been read beside its own.
- Whether an act made at range links two players is decided from the measurement, not now.
- DIRECTION's and WRONG-TURNS' "no chain in any form" is amended: the fault was the reach and the vote.

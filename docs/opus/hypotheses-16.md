# Hypotheses, batch 5 (13 December): the hand-in

Opus Hypotheses lead (batch 5). The order is Fable Analysis 53's read 1, section 3: (1) his turn, (2) T3 narrowed to his
call, (3) T12's other half, (4) H10 once more. All four were run, and every test's cases were read before this hand-in.
Nothing here is an engine reading; Fable reads this batch before anything changes the engine (R-1039).

## How every test here is run
- **Data.** Round 7's trial plays and record of decisions, which is today's main engine. Counted matches only: the tests-only
  and henchman games are out, and the 111 fetched November and December games are not read.
- **Read from the engine's own functions** on the `replays` branch, with no engine change: batch 4's every-second extract
  (`flagstate.flag_at`, the stand's owner, R-408's tally, the scoreboard's flag lead), and three new extracts in this batch:
  the main teams (`Moments.main_alive`, R-335) and where the back-up's carrier and their runner stand at +0, +10, +20 and
  +30 s of every arrival in the shape; every carry (`Match.carries`) with the damage traded near the player picking up
  (`Moments.acts`); the main teams during T12's runs; and, at H10's spots, the dead of each side, their backline monks
  (`common.monk_kind`) and our players inside their base (`Match.loc`).
- **The figure** is batch 2's: the difference held alike inside cells, each cell weighted by its smaller side. The 90% range
  comes from drawing whole matches again, 200 times. "No-info" is the 95th percentile with the label shuffled inside the
  cells. **Three ways:** cells; cells plus the fight state (the deaths model's thirds, on the 554 cached matches only,
  "half"); inside one match (the same team in the same game).
- **Four verdicts only:** holds, leans, no difference, too few (a side under 30).
- Fable Analysis 51's rules: results counted from a stretch's end; openings (before 0:40) apart. Fable Analysis 53's age
  rule: their flag's age is counted from the last second it was at home.
- **Cases:** ten a side for every test, read against the replay prints (`hyp-r5/read_*.txt`): 110 prints. Every case carries
  its Tolkano link and time (times are on our clock; Tolkano's can run about ten seconds earlier).

## 1. His turn: stay and play eight against seven in the shape (R-1149)
**His words (R-1149):** "it's when we have the stand capped, we have a back-up flag in hand close to the stand, and they
haven't picked up yet or just picked up flag." Then the team stays and plays eight against seven, the runner at the fight
with the spare flag.

**Definitions, fixed before reading** (`hyp-r5/ext5.py`, `item1.py`).
- **The shape:** the stand ours; our back-up arrives at the stand (in hand waiting there, or put down there straight from a
  carry: batch 4's arrival rule); their flag at home, or out 15 s or less since the last second it was at home (fa53's age
  rule). Past 0:40, 130 s or more left.
- **The back-up's carrier:** the player holding it at the arrival, or the one who put it down.
- **Count, at +0, +10, +20, +30 s:** each main team (R-335) and the alive; whether the two main teams are in one fight (a
  player of each within 1,600); where the carrier is; where their runner is.

### The count (handed in first)
**274 arrivals in 184 matches** (theirs at home 178; out 15 s or less 96), the same as fa53's recount. The back-up was put
down at the stand in 208 and held in hand in 66.

| | +0 s | +10 s | +20 s | +30 s |
|---|---|---|---|---|
| our main team larger than theirs | 129 | 118 | 119 | 126 |
| the same size | 68 | 91 | 92 | 79 |
| ours smaller | 77 | 65 | 63 | 69 |
| our main team 8, theirs 7 or fewer | 42 | 42 | 47 | 55 |
| exactly 8 against 7 | 18 | 20 | 25 | 29 |
| the two main teams in one fight | 230 | 235 | 240 | 238 |
| alive: ours more than theirs | 82 | 68 | 72 | 72 |
| our main team's middle to the stand (median) | 2,360 | 2,618 | 2,845 | 3,162 |

- **Is it eight against seven?** In 43 to 47% of the shapes our main team is larger than theirs at each mark; it is a full
  8 against 7 or fewer in 15 to 20%. Alive, the two sides are level in about two of three: the "eight against seven" comes
  from their runner leaving, not from kills.
- **For how long:** larger at all four marks in 55 of 274 (20%); never larger at any of them in 77 (28%); the rest come and go.
- **Where the back-up's carrier is** (of 274):
  - at +10: in our main team 201 (51 holding it, 150 having put it down); out of it on the push side 27; toward home 27; at
    the stand away from the main team 18; dead 1;
  - at +30: in our main team 212; toward home 36 (5 of them holding it); on the push side 10; at the stand away from it 10;
    dead 6.
- **Where their runner is:**
  - at +10: their flag still at home 137; carried 128: in their main team about 60, out of it about 68 (mostly on their
    backside or at their base);
  - at +30: at home 136; carried 123: in their main team 87, out of it 38. **Their runner mostly travels with their
    main team**: the seven against our eight holds only while their runner walks alone.
- **Our team moves off the stand:** our main team's middle goes from about 2,400 to 3,200 from the stand in 30 s. In the
  cases read the team at the shape mostly pushes toward their side or their base, not holds the stand.

### Comparison A: the carrier in our main team at +10 s against alive and out of it
**Definitions:** label 1 = the carrier alive and in our main team at +10 s (201); 0 = alive and out of it (72; dead apart, 1).
Results from +10 s: kills and own deaths in 60 s; the seconds from their cap to our next cap (their cap within 120 s); the
scoreboard's flag lead change to +130 s. Held: alive each side, minute, their flag at home or out.

| result | cells | + fight state (half) | inside one match |
|---|---|---|---|
| kills, 60 s | +0.20 (-0.13 to +0.42; no-info 0.28) | -0.02 (0.30) | -0.03 (0.26) |
| own deaths, 60 s | +0.09 (0.19) | +0.19 (+0.03 to +0.38; 0.21), leans | 0.00 (0.17) |
| cap-back after their cap | +13 s (38; 104 v 34) | too few (16) | -3 s (11) |
| scoreboard flag lead, 2 min | **-7.7 s (-16.0 to -0.7; 9.1), leans** | **-13.2 s (-24.6 to -5.7; 11.2), holds** | -14.4 s (-27.3 to -0.5; 15.2), leans |

- Inside one match rests on 18 team-games that hold both labels.
- Raw: carrier in the main team 0.63 kills against 0.54; flag lead -19.4 s against -15.5 s.

### Comparison B: inside one match, a minute in the shape against the seconds just before it
**Definitions:** every second, one row. Shape seconds (19,779): the stand ours, their flag at home or out 15 s or less, our
flag at the stand. Before seconds (21,792): the stand ours, their flag at home, our flag carried and not at the stand. Past
0:40, 130 s or more left. Value: our kills (and own deaths) a minute. 219 team-games hold both.

| result | cells (alive each side) | inside one match (match, team, alive each side) |
|---|---|---|
| kills a minute | -0.11 (-0.22 to -0.00; no-info 0.12), leans | **-0.35 (-0.54 to -0.16; 0.20), holds** |
| own deaths a minute | +0.08 (0.11), leans | +0.03 (0.13) |

Raw, the shape kills more (0.83 a minute against 0.58); with the alive held, less. Stretches of 10 s or more: 234 in the
shape (median 41 s, 0.78 kills a minute), 788 before (median 19 s, 0.44).

### Cases read (40)
**Comparison A, carrier in our main team (10):** all 10 show the carrier in the team's largest group at +10. One flag place
is doubtful: hdm v Dz at 3:54 (https://tolkano.com/match/1791319445395398), the Monk 4 put it down "at the stand" and is
6,600 from it ten seconds later. Seven of ten are the whole team pushing toward their side or base with the back-up left
at the stand; for example:
- Crew v True at 9:20 (https://tolkano.com/match/1791321835600464): Crew 7 against 5 at +10, into True's base by +30, four
  kills in 36 s: his turn as he describes it;
- Book v True at 5:03 (https://tolkano.com/match/1790457132526290): True capped at 5:22; Book's Monk 5, who had put the
  back-up down, took it again at 5:16 and capped back at 5:28;
- Team v Crew at 11:03 (https://tolkano.com/match/1789076456246415): the Ritualist holds it at the stand with all eight
  from 9:57 to 13:28; 8 against 8, no kills, one death.

**Comparison A, carrier out of our main team (10):** 8 of 10 match. Two do not: Apes v Book at 24:24
(https://tolkano.com/match/1791317074143230), both teams scattered late and the flag taken again at once; and GW크 v DUM at
2:11 (https://tolkano.com/match/1794734702072498), the named carrier (Necromancer) has no carry in `Match.carries`
(batch 4's check for the Reading lane). The out side is mostly the 8 Monk or a midline carrier walking back toward home
(HC 3:17, Men 3:51, Men 19:30), and two are a monk holding at the stand while the team pushes (Team v Book at 16:21,
https://tolkano.com/match/1790199742002124: Book capped 17:02, Team capped back 17:47). Two are wipes the team made without
him: DUM v push at 3:22 (https://tolkano.com/match/1790531057651237), seven kills in 34 s inside push's base; Crew v fM at
8:47, four kills.

**Comparison B, shape stretches (10):** mostly a team ahead pushing into their side or base (One v chic 1:36, three kills;
DUM v push 3:22, seven; Team v TFS 6:21, eight; OG v RACK 8:52 in RACK's base); two hold at the stand with nothing
happening (One v ohno at 12:33, https://tolkano.com/match/1789648094522826: One 8 at the stand, ohno 8 at home, for 142 s;
hook v DMG at 5:51).
**Comparison B, before stretches (10):** short (10 to 30 s), four in the second minute (0:47, 1:30, 1:40) and the rest a run
in progress with the teams spread; none has a kill. **The "before" side is not the same play**: it is a run under way, often
near the opening, not the same team at the same strength a moment earlier.

### Verdict
- **The count, his question "is it eight against seven, and for how long":** in his shape our main team is larger than
  theirs a little under half the time and a full 8 against 7 about one time in six; that lasts the whole 30 s in one shape
  in five. Their runner mostly brings their flag with their main team, so the 8 against 7 he describes is there only while
  their runner walks alone. The back-up's carrier is with our main team three times in four, mostly having put the flag
  down at the stand.
- **Comparison A, the carrier in the main fight against away from it: no difference on kills and own deaths; leans on the
  flag lead** (about 8 to 14 s less flag lead two minutes on with the carrier in the main team: holds with the fight state
  held on half, leans the other two ways; inside one match on 18 team-games only). The cap-back shows no difference.
  Selection: carriers stay away mostly when walking home or guarding the stand, and the team they leave is often already
  winning.
- **Comparison B: leans, not his call.** The figure holds inside one match (0.35 fewer kills a minute in the shape), but the
  cases show the seconds before are runs under way, often near the opening, so it is not a fair comparison of staying
  against the moment before.
- **His turn itself, stay and fight against run again, is still not compared:** the shape picks out the moments he names,
  and in them teams mostly push their side or base with the back-up left at the stand. A comparison of staying against
  running again needs a team in the shape that ran a third flag instead, and the count above does not find that (the
  back-up is carried on, not run, in 92 of 274 at +10).

## 2. T3 narrowed to his call: a weapon character takes the flag up inside a fight
**His calls (M10, M23, C20):** a weapon character carrying is out for offence; R-1086.

**Definitions, fixed before reading** (`hyp-r5/ext5b.py`, `item23.py`).
- **Pool:** every carry of a team's flag (`Match.carries`) that starts 40 s or later with 60 s or more left, with **a fight in
  reach at the pickup**: in the 5 s up to the pickup second, damage traded between the teams with the dealer or the target
  within 1,600 of the player picking up.
- **How the carry began:** from home (the flag at home the second before); handed on (another player of the team carried it
  and his carry ended 3 s or less before); or from the ground.
- **Label:** a weapon character (`common.weapon_character`, R-344, R-1064) against a caster or monk.
- **Results from the pickup:** the team's kills and own deaths in 20 and 40 s; the flag capped within 30 s; the flag returned
  (at home again with no cap of ours first). Held: alive each side, minute, tally band; + fight state (half); inside one match.

**Count.** 13,299 carries from 0:40 with 60 s left; **4,247 with a fight in reach, in 790 matches: 1,533 by a weapon character
and 2,714 by a caster or monk.** How they began: weapon 502 from home, 629 handed on, 402 from the ground; caster or monk
1,136, 779, 799. Weapon carriers are Hammers 436, AoB Dervishes 349, Dervishes 249, Warriors 171, Rangers 81; casters and
monks are Ritualists 476, Mes/A 400, 8 Monks 325, Mesmers 311.

| result | cells | + fight state (half) | inside one match | verdict |
|---|---|---|---|---|
| kills, 20 s | **-0.06 (-0.08 to -0.05; no-info 0.02)** | -0.06 (0.03) | -0.08 (0.03) | **holds** |
| kills, 40 s | **-0.09 (-0.13 to -0.06; 0.03)** | -0.07 (0.05) | -0.11 (0.04) | **holds** |
| own deaths, 20 s | +0.01 | -0.01 | +0.03 (0.03), leans | no difference |
| own deaths, 40 s | +0.05 (0.06), leans | +0.04 | +0.06 (0.06), holds | **leans** |
| capped within 30 s | **+0.13 (+0.10 to +0.16; 0.03)** | +0.12 (0.04) | +0.13 (0.03) | **holds** |
| returned | 0.00 | -0.03 | -0.03 (0.03), leans | no difference |

**Not from home (handed on or from the ground; 1,031 against 1,578):** the same. Kills in 40 s -0.09 (holds, leans with the
fight state); capped within 30 s +0.15 to +0.18 (holds three ways); own deaths in 40 s +0.01, +0.01 and +0.05 (leans inside
one match).

**Cases read (20).**
- The player picking up and his kind match in 20 of 20.
- **A real fight at the pickup is in view in only 2 of 10 weapon cases and 3 to 5 of 10 caster or monk cases.** The rule
  "damage traded within 1,600 in the 5 s before" mostly finds set runners on plain runs who passed near a skirmish: six of
  the ten weapon cases are plain runs by the team's Hammer or Dervish (e.g. One v True at 8:04,
  https://tolkano.com/match/1791661105169023; HC v Men at 4:00, https://tolkano.com/match/1793648539626586).
- The two real ones are his picture, and both went badly: hook's Hammer took it up from the ground at 18:19 with BcS's seven
  in hook's base, dropped it at 18:22, and hook lost three with no kill (https://tolkano.com/match/1791495963268476); push's
  AoB Dervish took it up at 6:12 with chic's seven pushing, and push lost four by 6:50 with no kill
  (https://tolkano.com/match/1791270594180195).
- Caster and monk carriers in a real fight: DMG's 7 Monk at 14:58 at the stand, one kill each side
  (https://tolkano.com/match/1788735123514954); hdm's Air Ele at 3:11, one kill.

**Verdict: holds as measured, and his call is still not cleanly tested.** A weapon character taking the flag up near a fight
costs his team about 0.06 of a kill in 20 s and 0.09 in 40 s, three ways, and the flag gets in within 30 s 13 points more
often; own deaths lean up (+0.05 in 40 s). That is the same trade as batch 4's T3. But the "fight in reach" rule does not pick
out a weapon character picking up inside a fight: 2 of 10 cases are that. A tighter cut (both main teams within reach of the
picker and a death inside 10 s) would be the next step; the two real cases agree with his call (out for offence, the team
lost the fight), but two cases are not a result.

## 3. T12's other half: the main fight during a just-back player's run, and the 17 s
**Definitions** (`hyp-r5/ext5b.py`, `item23.py`): batch 4's T12 rows unchanged (676 runs by a just-back player against 809 by
another player while one is just back, in 640 matches). New, at the pickup +10, +20, +30 s: how many of the team stand in its
main team, and that less the other team's main team; the runner in his own main team at +20. For the seconds pickup to cap:
whether the flag was handed on inside the run (two or more carriers), and the runner's kind (the record's `runner_kind`).

**The main team during the run.**

| | just-back runner | other runner |
|---|---|---|
| our main team at +10 / +20 / +30 s (mean) | 5.66 / 5.81 / 5.83 | 5.53 / 5.65 / 5.64 |
| our main team less theirs | -0.65 / -0.46 / -0.33 | -0.43 / -0.29 / -0.34 |
| the runner in his main team at +20 | 51% | 56% |

| result | cells | + fight state (half) | inside one match |
|---|---|---|---|
| main team, +10 / +20 / +30 | +0.07 / +0.12 / +0.16 (leans at +30) | -0.04 / -0.01 / +0.08 | +0.06 / +0.13 / +0.09 |
| main team less theirs, +10 | **-0.27 (-0.43 to -0.11; 0.19), holds** | -0.33 (0.26), holds | -0.06 (0.30) |
| main team less theirs, +20 | -0.21 (0.18), holds | -0.28 (0.28), holds | +0.18 (0.32) |
| main team less theirs, +30 | -0.01 | -0.16 | **+0.35 (+0.13 to +0.55; 0.26), holds** |
| the runner in his main team, +20 | -0.06 (0.05), holds | -0.07 (0.08), leans | -0.06 (0.08) |

- **His line's gain (eight kept at the main fight while the just-back player brings the flag) is not shown.** Our own main
  team is the same size either way (no difference three ways). Measured against theirs, across games it is about a quarter
  of a player smaller in the first 20 s with a just-back runner; inside one match the sign turns at +30 s (+0.35, holds).
  The three ways disagree: no difference on his gain.

**The 17 s, split** (captured runs only, 442 against 589):
- **Handed on inside the run:** 48% of just-back runs against 32% of other runs. A handed-on run takes about 65 s to the cap
  (median) against about 40 s without.
- **Without a hand-on** (229 against 399): medians 40.8 s against 39.5 s. Held: +7.1 s (no-info 6.8, leans) in cells, +8.6 s
  with the runner's kind held (holds), **-10.3 s inside one match (holds, the other way)**.
- **All captured runs, the hand-on and the runner's kind held:** +13.9 s (6.9 to 21.8; no-info 8.1), holds; inside one match
  +14.3 s (no-info 14.0), at the edge.
- **The runner's kind:** just-back runners are weapon characters 45% and "other" (midline casters) 40%; other runners 40% and
  40%. Within each kind the just-back runner is slower by 3 to 9 s at the median (weapon characters 49 against 41; other 55
  against 48; smite 47 against 44; backline 64 against 55).
- **So:** about a third of the gap is the hand-on (just-back runners hand on half again as often). The rest is not the
  runner's kind; inside one match, a run with no hand-on is not slower at all.

**Cases read (20).**
- The runner matches in 17 of 20: one just-back case has no carries in the print (戦 v Team at 2:19); two "other runner"
  cases name a player who picked up later (cope v OG at 17:44, https://tolkano.com/match/1792268603691382; hook v Book at
  12:59, https://tolkano.com/match/1790011054270814), the fault batch 4 found in the push on a flagger.
- **Hand-ons:** the reading says handed on in 5 of 10 just-back and 2 of 10 other runs; the prints show it in 3 and 2. The
  prints stop 60 s after the pickup, so a hand-on later in a long run is not in them; the difference in the two cases is not
  settled.
- **The main team:** in the prints the just-back runs' main teams are no weaker than the others' (2 or more short in 5 of 10
  against 6 of 10). For example Crew v hook at 10:02 (https://tolkano.com/match/1792261917707963): Crew's Monk 1, just back,
  takes it, hands it to the Necromancer at 10:14, who caps at 10:52, with Crew's main team one or two up throughout.

**Verdict.**
- **His line's gain, the main fight kept at strength: no difference.** The same size of our main team either way, three
  ways; against their main team, a quarter of a player smaller across games in the first 20 s and larger inside one match at
  30 s. The cases agree: the same strength, with more hand-ons.
- **The 17 s: about a third is the hand-on**, which just-back runners make half again as often (48% against 32%). With no
  hand-on, inside one match a just-back runner is not slower (-10 s, the other way). The runner's kind explains none of it.
- T12 stays **leans**: costs seconds, no flags, and the gain his line names is not seen.

## 4. H10 once more, on fa51's narrowed spot
**His line:** two of their damage dealers dead: stay about 45 s, then run on a damage dealer.

**Definitions, fixed before reading** (`hyp-r5/ext_h10.py`, `item4.py`). Batch 2's spot (`facts.h1_spot`: the first second two
or more of their damage dealers are dead at once; our flag at the spawn; 150 s or more left), narrowed as fa51 asked: exactly
two or three of theirs dead in all; at least one of their backline monks alive; our team not inside their base (under half
our living players at 'enemy base'). Arms and results as batch 2: A = a damage dealer picks our flag up inside 30 s; B =
nobody inside 30 s, then a damage dealer at 30 to 75 s (his line); C = nobody inside 75 s. Kills and own deaths in 90 and 150
s; caps ours, theirs and net in 150 s. **His two further cuts (our monks' energy, their res ready) are not read here.**

**Count.** 711 spots read. Out: 67 with other than two or three of theirs dead; 3 with no backline monk of theirs alive; 105
with our team inside their base. Of the rest: **A 87, B 45, C 275**; B with another kind of runner 62; the 8 Monk took it 42;
others 25. In 298 matches.

**B against A (his line against running at once):**

| result | cells | + fight state (half) | inside one match |
|---|---|---|---|
| kills, 90 / 150 s | -0.18 / -0.40 (no-info 0.48 / 0.87) | too few (16) | -0.08 / -0.75 |
| own deaths, 90 / 150 s | +0.14 / +0.04 | too few | +0.17 / -0.33 |
| caps net, 150 s | -0.28 (-0.45 to -0.06; 0.26), holds | too few | 0.00 (0.33) |
| their caps, 150 s | +0.20 (0.28) | too few | -0.17 |

**B against C (his line against nobody running inside 75 s):**

| result | cells | + fight state (half) | inside one match |
|---|---|---|---|
| kills, 90 / 150 s | **-0.83 / -1.63, holds** | too few | +0.10 / -0.75 |
| own deaths, 90 s | +0.03 | too few | +0.30 (0.30), leans |
| our caps, 150 s | **+0.86, holds** | too few | +1.05, holds |
| their caps, 150 s | +0.66, holds | too few | +0.50, leans |
| caps net, 150 s | +0.20 (0.14), holds | too few | +0.55 (0.40), holds |

**Cases read (30).**
- **B (his line), 10:** all ten fit on timing. As his picture (a team two or three up choosing to stay about 45 s and fight,
  then sending a damage dealer) only three fit loosely, and they stayed without fighting (0 or 1 kill): Free v push at 9:52
  (https://tolkano.com/match/1789505959428586), DUM v chic at 1:20 (https://tolkano.com/match/1792604560816840), Crew v hook
  at 1:39 (https://tolkano.com/match/1788733926590198). Four are a whole-team push into their base, then a run (Book v EDGE
  at 3:00, nine kills in 150 s, https://tolkano.com/match/1790370415456081; hdm v HC 7:04; DMG v げえええ 9:09; Crew v Dz
  19:44); one is a team besieged in its own base (戦 v True 12:29); two are passive waits that gave up caps (True v meow
  13:37, RACK v DUM 8:00). In 6 of 10 the other team capped inside the window.
- **A, 10:** 9 of 10 fit on timing; three runners are a Monk 5 (WoC) or a Prot (WoC) that `facts.h1_spot` counts as a damage
  dealer (Team v Book 15:52; DUM v chic 2:29; hook v Book 19:15), and one is a won base defence (Men v cope at 4:53, six
  kills, https://tolkano.com/match/1789592041157187). Mostly a run straight from a push already under way; caps trade.
- **C, 10:** all fit. Seven are a push or siege of their base with 2 to 11 kills and no run (Crew v One at 23:10, eleven kills
  in 150 s, https://tolkano.com/match/1791842355165855); three stay in midfield and deny their runs (Men v xxx 3:45; Crew v
  Apes 7:53; Fun v Men 6:45, passive). **C is the arm closest to "stay and fight".**
- The narrowing worked in part: our team inside their base is now out at the spot, but two or three of ours already in
  their base still pass (RACK v chic 6:41; hold v hook 25:00; Crew v Dz 19:44), and the team goes in within 10 to 30 s.

**Verdict: too few for now** (fa51's rule: B stays near 50 after the narrowing; 45 here, 16 with the fight state). Against A,
B shows a quarter of a cap less net in 150 s on cells only (holds there, no difference inside one match). Against C, B kills
less and caps more (both hold on cells; caps hold inside one match). The cases show B is mostly not his picture. Not filed as
a verdict on his line. Fault for the Reading lane: `facts.h1_spot` counts a smiting monk or a Prot as "a damage dealer" taking
the flag (3 of 10 A cases).

## For the Reading lane (through the coordinator; no engine change made)
1. `facts.h1_spot` counts a Monk (WoC) or a Prot (WoC) picking our flag up as "a damage dealer" (H10 A: Team v Book 15:52,
   DUM v chic 2:29, hook v Book 19:15).
2. The flag put down "at the stand" with the carrier 6,600 from it ten seconds later: hdm v Dz 3:54 (item 1).
3. `flagstate` names a carrier with no carry in `Match.carries`: GW크 v DUM 2:11 (item 1); batch 4's check, a third case.
4. A flag run names a runner who picked up only later: cope v OG 17:44, hook v Book 12:59 (T12); with batch 4's push cases.

## Not done
- His turn as a decision (stay against run a third flag): the shape count finds no "ran again" side (section 1).
- T3 with a tighter "inside a fight" cut.
- H10 with his two further cuts (our monks' energy, their res ready).
- The fight state on every match (as before: half).

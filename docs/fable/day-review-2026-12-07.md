# What was built on 6 and 7 December, for Denning (a spare Fable Analysis, 7 December 2026)

Written at Denning's word: "set out what was built today in gvg terms (e.g. how it affects the match report we are
building towards), all the calls claude made for my review, the open questions, and a review of the build to see if it
meets it's goal and anything we need to change."

Reading and writing only. No repository file was edited, nothing was committed, no sealed file was opened. Two checks
were run by scratch scripts outside the repository, on `engine-round-4` 369bcc46 and on main's code; they are in Part 4
and marked "checked here". Every other figure is the builders', the joiner's or Fable Analysis 25's and 26's, from
their notes. Every result of a test is a reading, not advice: none has passed a held-out test, and none is read off the
win chance.

The three commentary games, used throughout:
- hdm v Men, Nomad's Isle: https://gvg.report/report/0f1fd794-46cd-5fb1-a661-a7ec5f1cbadd#map
- Men v HC, Corrupted Isle: https://gvg.report/report/faec428a-5b92-54d1-a28c-b79c7f27cfcf#map
- Crew v hook, Isle of Weeping Stone: https://gvg.report/report/07b6b99a-d32b-5ab2-a6a0-542a1045f980#map

## The short version

1. **Nothing built today changes a match report yet.** Round 4 as joined stores new records beside the plays; no play
   moved (6,936 the same) and nothing reads the new records (R-496). The one piece that does change plays, R-1064 in
   every ratio (piece 3), is held for Denning's word.
2. **Round 4 did not do the main thing it was built for.** It was to read the game by group on the map so that the
   engine stops reading the kill ratio at the wrong group. Four of the seven wrong-group calls it was built to bring
   back still differ (Crew v hook 4:36, 7:24, 7:41, 8:04), because the groups themselves still come from the old way of
   joining players into fights. Fable Analysis 26 said so (WRONG-TURNS 34). It is the next round's first item.
3. **The headline "60 of his 71 moments found" is much weaker than it reads.** Checked here: at seconds he did not
   call (his own calls moved 45 to 150 s either way, same game), the same test says "found" 74% of the time, against
   85% at his real seconds. The engine stores about five moments a match-minute, so something of a wanted kind is
   nearly always within 15 s. The fields test (64 same, 30 differ) is the one that carries weight.
4. **Piece 3 has a fault that explains both Classic rows it moves.** R-1064 says a weapon character is out of the
   damage count "while he carries". Piece 3 looks at one second (a numbers play's first second, a split phase's
   middle) and applies the answer to the whole play. Checked here: at hold v Men 2:28 Men's Hammer carried for 9
   seconds of a play 131 seconds long, and the whole play is re-read as "a kill is not expected". The ruling should
   stand; the piece should be mended before it joins.
5. **The fifth round (the price fit's build behind a switch) is done, fits R-1071, and merges cleanly** (checked here:
   every pairing of its branches with round 4 and with piece 3 merges with no conflict). One thing was not checked by
   its builders: with the switch on, the 60% pressure line nearly doubles the pressure records, and two of round 4's
   new readings ("the job to kill and no attempt"; "outnumbered and neither attacking nor leaving") are built on
   those records. That check has to be run on the joined branch before the fit.
6. **Two things are not saved by the project's own standard.** His 79 calls as test rows and the script that scores
   them live only in the app's notes and temp folders, not on GitHub. The engine notes for round 4 (section 49) are a
   draft in the same folder.

---

## Part 1. What was built, and what each piece changes in the report

The purpose he set on 6 December (DIRECTION, "What waits"): click a game and see who was favoured going in; then each
moment as the time, the call, what teams usually get from that call, what this team got and why, and the win-rate
change. Each piece below is set against that and against its row of the coverage grid (PLAN, section 12).

### Round 4 (R-1067, R-1070), joined on `engine-round-4` at 369bcc46

Seven pieces joined, one held, then eleven mends. Checks after every step: the development set (82 matches), 323
Classic rows pass, the plays compared with the run before. **No trial has run**; it waits for piece 3.

| Piece | What it reads, in GvG terms | Grid row | What it makes possible in a report | Reaches a report now? |
|---|---|---|---|---|
| 1, `situation.py` | Every second: the groups on the map, each with its place, each team's damage and backline monks, and who has the job to kill there (R-457, R-462), with a weapon carrier in and out (R-1064) and by "two more damage than monks". Every player away from his main team, with why: dead (and the seconds to the base res, a res ready), running a flag (going back, carrying), on a split, defending one, just back, other | "Who has the job to kill, on each side of the map" (new, R-1067) | The sentence "at 7:24 hook had three damage on Crew's lone 7 Monk at the stand: hook's kill to make", at the group where it happened and not at whichever half the engine calls the main team | No. Stored only |
| 2, `flagstate.py` | Every second: who holds the stand and since when, the flag lead (R-408), seconds to each boost, who may cap, each flag's standing (at home, carried, in hand at the stand, on the ground) and carrier; the usual defender by build (R-1068: the Mes/A, else the midline player who carries most) and the 8 Monk as second defender, each free, carrying, away, dead or on a split | "Flag runs" rows; "Splits and their answer" (the usual defender) | "HC's usual defender, its Mes/A, was carrying the flag when Men's Ranger split, so nobody was free to answer" (his M18, M24) | No. Stored only |
| 3, R-1064 in every ratio (branch `r4-3`, **held**) | A Warrior, Ranger, Dervish, Paragon or weapon Assassin carrying a flag is left out of his team's damage when the engine asks who can kill, in the split plays, the numbers plays and the level seconds | "Who has the job to kill"; "Splits and their answer"; "A numbers advantage from kills" | The job line of a split or numbers play ("kill with the numbers" or "keep them busy") counts as he ruled | It would: the only piece that moves plays. Held; see Part 3, question 1, and Part 4 |
| 4, `statemoments.py` | Moments found from the state changing: a group's job to kill taken or lost; a flag moment (our cap with their flag out; their runner set off with none of ours out; our flag in hand at a stand we cannot cap; their boost inside 60 s); a player free with his flag at home; and "nothing done": capped and nobody sent within 10 s, the job to kill held 20 s with no kill attempt, a free player and no flag picked up in 20 s, a group outnumbered by two for 20 s neither attacking nor leaving; and players of theirs on our ground with no split recorded | "Nothing done where a choice was open" (new, R-1067) | The moments a report has no play for today: "Men capped at 3:06 and sent nobody for 40 s"; "HC had three on a lone monk for 14 s and never tried" | No. Stored only |
| 5, `jobstretch.py` | For each stretch a side holds the job to kill: its spikes, bursts and pressure attempts, the kills, each damage dealer's seconds blind, snared, crippled, knocked down or dazed, the interrupts landed and missed on their monks, and their lower monk's energy by his bands | "Who has the job to kill", the execution column ("why no kill came") | The "why" of a kill not made: "hook held the job on Crew's 7 Monk for two minutes: two attempts, no kill, its three attackers crippled 3, 6 and 12 s, two interrupts landed, the monk never under 29 energy" | No. Stored only |
| 6, the carried list in `tested.py` | The tested calls stored on more records: the flag lead two and four minutes after a call; "a runner after their cap" on both clocks (when he leaves the base, when he turns for home) with his three exceptions; a death's res (begun, landed, lived 12 s, a res holder free); who was at home when a split arrived; the stand and the flags at a numbers edge | "Flag runs: their run, run again"; "What became of a death"; "Splits" | The "what teams usually get" half of a flag or res line, on the clock he asked for (the set-off, R-546) | No. It changed 1,624 plays, but only by adding keys under `tested_call`; no call, job or result moved |
| 7, the carried list in `facts3.py` and `energy.py` | A main team's move home (a retreat from the stand or beyond; a short step from its own side); deaths before the match clock; each backline monk's energy pool on his own single high (read on three or more samples, otherwise 62); the target's morale or death penalty on every kill attempt; a monk dead and damage dealers down at the main fight | "Energy over a fight"; "Kill attempts"; "A team held in its base" | "Men's spike at 14:10 was on a player at -30%" ; a fall back told with what followed in 60 and 180 s | No. Stored only |
| 8, `flagchain.py` | Chains along the flag lead (R-1069): from a boost, or from a stretch a team spends behind, read back through each cap, late next flag, flag held in hand, flag returned and runner's death to the last time the teams were level | "Chains along the flag lead" (new, R-1067) | His trace at hdm v Men 5:28: "Men's boost goes back to hdm capping first at 0:24 and the Warrior's death at 3:33 delaying hdm's flag" | No. Stored only, "a first form, no wording" by his ruling |

**The mends after the join** (all in the new records; no play moved by any):

- Who is away, on a split or defending is judged against the main team as he ruled it (R-335: the group on the flag
  stand side), not the largest group by count. At Men v HC 9:49, four and four, Men's four at home are now the main
  team and the four at HC's front door the split, as he called it. This one mend changed who is away or why in 37.6%
  of all seconds, which says how far the first build was from his ruling.
- A runner is "going back" from the second he turns for home (hdm's Mes/A at 0:23 of hdm v Men, not 0:34).
- A split starts when its player leaves, not when he arrives (HC's Ranger at 0:00 of Men v HC, not 0:14).
- A backup flag is read from the flag's own standing (Men's at hdm v Men 1:12, not 1:35).
- A late next flag is sized on the wait beyond 10 s plus the time lost on the walk, so hdm's flag picked up at 4:28
  (17.6 s lost walking through the fight in its own base, the Warrior's death at 3:33 in its span) is now a link.
- **Fault A of the "free" moments, mended:** a player resed at the base on an odd second was compared with the main
  team of the second before, when he was dead, so he read "free, back from a res" for one second. Free moments went
  from 878 to 719. **Fault B, left:** the split record ends "main team joined" where the main team by R-335 is still
  elsewhere, so a player still on the split reads "back" (QenK v Fun 8:55, Fun's Air Ele still in QenK's base, dead
  there at 9:05: https://gvg.report/report/7ff01864-64ea-5d6a-a396-a959c9673701#map). Two fields were stored to count
  it at the trial; one of them is useless as built (Part 4).

### The acceptance test against his 79 calls (at 58990c40)

What it is: each of his calls in the three commentaries, set beside the stored state at his second.
- **Fields** (who is where, who carries, who has the kill): 64 same, 30 differ, 48 present but not a value to compare,
  42 absent, 83 not things the state holds (what a team should do, a kill threat, energy, a res, skills ready).
- **Moments:** for his 71 calls that are a moment, a stored moment of a matching kind within 15 s: 60 for his team, 7
  for the other team, 4 none.
- **Twelve real differences** (thirteen if Crew v hook 7:41 is counted with its class, as the co-ordinator lists it):
  players a walk apart joined into one fight (hdm v Men 4:15 and 5:53; Crew v hook 7:24, 7:41, 8:04); who is the
  splitting team (Crew v hook 4:36, 5:00); his flag words (Men v HC 9:49, Crew v hook 3:45); damage on one player
  (Men v HC 9:09, Crew v hook 8:37, hdm v Men 3:33); the opening count (Crew v hook 0:52). Four missed moments: hdm
  v Men 4:52 (a flag held at home while their boost clock runs), Crew v hook 0:15, 2:57 (no runner sent while the
  main fight cannot kill) and 5:20.

In the report this changes nothing. It is the round's test.

### The fifth round (R-1071), behind `common.FIT_BUILD = False`

Built so that the one fit of the price (R-1055) can take them in together. With the switch off the engine reads as
today (checked by each builder: the whole run file the same as main's, 323 Classic pass).

| Piece | In GvG terms | Grid row | In a report |
|---|---|---|---|
| F1, branch `r5-f1` | "Knocked down" is read only where the replay lists a knockdown on that player (3.5 s before to 0.5 s after), in the five places that read it. The deaths model no longer learns from the deaths after the result (a resigning team's deaths, R-1053; the wipe at a Lord kill): 3,519 such deaths in 847 matches leave its labels | "Deaths: why"; the start-of-match and running chance of winning (the deaths model feeds the fight state, which feeds the price) | Nothing until the fit. Then: the chance of winning stops being taught by deaths that are not play, and a monk is said to be "tied up by knockdowns" only when he was knocked down |
| F2, branch `r5-f2` | The line for "under pressure" is 60% of the player's own maximum health at that moment (R-1065), in place of 225 health. The target's morale or death penalty is stored on every pressure record | "Kill attempts: pressure on monks"; "Deaths: why" | Nothing until the fit. Then: 44 of 570 deaths with no spike on the development set change kind (42 become "kept in danger"), and a row naming the line says "60% of his maximum health" |
| F3, branch `r5-f3` | Nothing to build: the rule that gives every pair of price inputs a part (flag, kills, fight, Lord, NPCs, where, clock) was already built in round 2 | The ledger (which play moved the chance) | Nothing new |

### Fable Analysis 26's tests and the documents on main (aa3347c8)

None changes the engine. Each is a reading of stored data, for the next round's list or for a question in Part 3.

| Test | His call it tests | What it found | In a report |
|---|---|---|---|
| T2b, T2c | R-457 counts a Ritualist as damage | By his bar he is three different players: the common Spirit Light Weapon and Bloodsong bar about four tenths of a damage dealer; a healing or protection bar about nothing as damage and about a whole backline monk for his own side; a Spirit's Strength spear bar about a whole damage dealer (few) | Changes who has the job to kill wherever a Ritualist is the fifth player; Part 3, question 5 |
| T6 | Men v HC 6:33 and 7:25: after a kill, run a flag at once to keep what it bought | Too few (20 against 288), and his two moments are not in the pool. Not yet a test of the call | Nothing. To be run again on round 4's record |
| T10 | Men v HC 2:50: staying well up on flags limits HC's splits | A team a flag behind splits a little less early and more late (leans); its splits lose 0.2 to 0.3 more players (holds). The collapse half is untested | Nothing yet |
| C42, C42b | (an engine check) | The engine's "largest group" is not the group nearest the stand in over a third of the seconds a team is divided, and four stored facts read it | Those facts move to the main team of R-335 next round |
| T1, T2, C40 (Fable Analysis 25, the night before) | Power running; the ratios; the engine beside his commentary | R-1064 holds (a carrier adds nothing to kills); two on one sits with the ratios that do not kill; running again at once holds on flags, staying buys kills; a flag waiting at the stand when theirs lands is the one flag gain that lasts | Part 3, questions 2 to 4 |

Three lines told to him earlier were withdrawn the same day and filed as wrong turns 33 to 35: "their monks drawn to
our split kills a little less" (it was the smaller main fight, not the draw); the state "by group, never the main
team" (the same fault under a new name); "his flag words leave the stand out" (fitted to two calls; eight of his
eleven agree with the tally as he ruled it).

---

## Part 2. Every call Claude made, for his review

Grouped by what they touch. Each: what it is in GvG terms, what was chosen, the alternative, and what to consider.
Those marked **look at this** are the ones this review thinks he would most want to overrule or confirm; the rest are
technical and are listed so nothing is hidden.

### A. Who can kill

1. **A caster assassin, as built** (piece 3; the co-ordinator and Fable Analysis 25). His words: "Mark of Insecurity
   assassin. You can tell the bar from primarily NOT having dagger attacks. It may have one, but if should have a lot
   less." Chosen: an Assassin is a weapon character when his bar holds two or more attack skills of any kind.
   Alternative: dagger attacks only, as he worded it. Why it was changed: on dagger attacks alone, 20 A/W bars with
   Decapitate and Bull's Strike and no dagger attack (one character, in 옷옷옷옷's and HC's games) would be called
   casters. To consider: an axe Assassin deals damage with a weapon, so R-344's reason applies to him. Six bars with
   one attack (Vampiric Assault) read as casters. **Look at this**, since it rewords his answer.
2. **A side with no damage in a group never holds the job to kill there, and a group with only one team in it has no
   job** (piece 1). Why: at Men v HC 8:48 Men's lone 7 Monk faces HC's three damage and no HC monk; by R-462's words
   ("a side that faces no backline monk always has the job") the lone monk would have the job too. Alternative: R-462
   as written. To consider: this narrows R-462 at small groups. It seems right in GvG terms (a monk alone kills
   nobody), but it is his ruling being bent. **Look at this.**
3. **The job to kill is stored three ways until he answers:** by R-457 with the carrier in, with the carrier out, and
   by "two more damage than monks". Nothing to overrule; it is so that no answer of his forces a rebuild.
4. **A healing or protection Ritualist is stored both ways** (as damage, and as one of his side's backline monks)
   until he answers Part 3, question 5.
5. **A Ritualist is told by his bar, in five classes** (spear, the common hybrid, healing, caster, other), as a
   backline monk is told by his bar (R-698). To be built next round after his answer.
6. **The weapon stand-in inside the new state** (piece 1) counts an Assassin by dagger-type attacks, where piece 3
   counts any attack. Until piece 3 joins and one marked line is swapped, the state and the plays disagree on those 20
   axe Assassin bars. A join step, not a choice of his.

### B. The moments

7. **How long a state must hold to be a moment.** A job taken or lost: 10 s. "Nothing done": his 10 s after a cap
   (R-1057), 20 s elsewhere (the job held with no attempt; a free player and no pickup; outnumbered by two). Players
   on our ground: 10 s. Alternative: other lengths; none was tested. To consider: these decide how many moments a
   match has (about 120 in a 25-minute game). **Look at this**, with Part 4's finding on the moment test.
8. **"Capped and nobody sent" is stored at every such cap, with how far ahead the team was, and no line at 1.5
   flags.** His stop (about 1.5 flags up, then stay and kill) could not be tested: 25 decisions in 1,007 matches. The
   bands stored are under 0.6, 0.6 to 1.3, and 1.3 or more of a flag, from where the data's trade turns. Alternative:
   build his 1.5. To consider: the bands are the data's, not his; a report sentence would have to say so.
9. **Players of theirs on our ground with no split recorded are their own kind of moment, and a whole main team
   pushing into a base counts** (piece 4). Why: only this way does Men's Ranger, Hammer and 7 Monk in hdm's base at
   3:55 to 4:24 come back (his call at 4:15). Cost: Lord pushes fire it too (Men's eight in HC's base, 19:25 to
   21:53). Each moment names the push it falls in, so they can be told apart later.
10. **How a group is followed from second to second** (piece 4): by the players it keeps; a group that divides goes on
    in each part. Technical; it is what makes HC's job on Men's lone 7 Monk at 8:41 one stretch, not a loss and a
    take.
11. **A job lost can be stored without a job taken before it** (a job held under 10 s is no take, its end can still be
    a loss). So losses outnumber takes, 1.28 against 0.78 a match-minute. To consider: a "loss" of something never
    counted as held is noise in a report. **Look at this.**
12. **A player is "free" whenever he comes back** (from a base res, from standing up, from a split) with his flag at
    home, whatever he was before. And "back from a base res" means alive now, dead within the last 20 s, and at his
    own base when he stood up; a res in the field is not "back".
13. **"Outnumbered and not leaving"** means the group's distance to its own base fell by less than an aggro bubble in
    the 20 s.
14. **Fault A's mend reads the main team at the next even second**, not at the second itself, because the main team
    is built every 2 s and the plays read it. Technical; it avoids any chance of moving a play.

### C. The flag

15. **"In hand at the stand"** for the team without the stand (piece 2): the flag has stood 15 s in the stand area, or
    the carry leaves without capping, or the cap lands 20 s or less before the holder's boost; otherwise it is a run
    still coming in. These are the flag plays' own figures (R-482), reused.
16. **"At home" is the base or the pit; the front door is not home** (piece 2).
17. **The seconds to a boost are read as things stand at that second**; a later cap that takes the stand first is
    not read in, because that would be hindsight.
18. **The usual defender where a team has no Mes/A** is, as built, the midline player who carries most, and a Word
    of Censure smite monk can be that player (9 of 17 such teams). A switch leaves smite monks out. Part 3, question
    4.
19. **A double run is marked only where the second player had gone before the cap** (as built); the seconds from the
    capper's cap to the next runner's set-off are stored on every flag so either answer to Part 3, question 3 can be
    read from the record.
20. **The readings "a runner after their cap" and "run again after our cap" are stored on both clocks**, when the
    runner leaves the base with the flag and when he turns for home.

### D. The chains

21. **"Level" for a chain is read on how long each team's cap stood**: two holds of the stand in a row within 10 s of
    each other are level; otherwise the team whose cap stood the shorter time is behind. **Look at this**: it is Part
    3, question 6, and it replaces both measures R-205 and R-1069 name.
22. **A late next flag is sized on two delays**: the wait before the runner turns for home beyond 10 s, plus the time
    lost on the walk. Where a flag has no stored set-off, the first sizing is kept and the record says which.
23. **A link carries the stored moments within 5 s of it**, and for a late flag or a flag held in hand, those over its
    whole span.
24. **The checking script calls a "next flags" figure the same as his word if it is within a quarter of a flag.** A
    judgement of the script only.

### E. Energy, deaths and the price (rounds 4 and 5)

25. **A monk's energy pool on his own single high is read only on three or more samples, otherwise 62** (piece 7).
    Why: on one sample the figure was often impossible (marks of 25 to 42). Alternative: any number of samples.
26. **With the deaths model cut at the result, its rows end 10 s before the result** (F1), so no row's 10 s look-ahead
    runs past the end. Alternative: keep rows to the end, which would label the last 10 s "lives" by the cut.
27. **A fifth place that reads "knocked down"** (a holder of Aura of Stability free to cast at a knockdown) follows the
    same rule as the four he was told of (F1).
28. **The 60% is of the player's maximum health at each sample** (F2): his weapon set, his morale or death penalty and
    Deep Wound all count. Alternative: 60% of his health at full. To consider: a player on -60% with Deep Wound has a
    much lower line in points than a fresh one. That is what "his own maximum at that moment" says, so it fits his
    words.
29. **A death not kept under pressure still starts at "the last sample above 225"** (F2, at the co-ordinator's asking;
    counted both ways: at 60% it would move the first second of 43 of 158 such deaths). To consider: the engine would
    then hold two lines for "low". This review recommends moving it to 60% with the rest, before the fit, as a
    technical choice.
30. **Rows that name the line say "60% of his maximum health"** with the switch on, so no row says 225 while the
    engine reads 60%.
31. **The price's part for the pair "aggressiveness with a boost made certain" stays under the fight**, as listed,
    though the rule would give it to the Lord. Until the fit.
32. **T6 and T10 are run again on round 4's record before anything is built on them; the facts that read the largest
    group move to the main team of R-335 next round, after a count of what moves.**

### F. How the work was run

33. **The mends before the trial were made in the new records only, on the test "no play may move"**; everything that
    would move a play was put off to the next round: the joining of players into fights, who is the splitting team,
    damage on one player, the missing kinds of moment.
34. **Piece 3 was handed in though two Classic rows' wording moves.** The builder's brief said stop on a Classic row
    that fails; Fable Analysis 25's list said stop on one that moves. The co-ordinator held the piece and put it to
    Denning, which is the careful reading.

---

## Part 3. The open questions, set out to rule here

### Question 1. Does R-1064 stand where it moves four of his marked rows?

**What it is.** His ruling (R-1064): for the kill ratios, "a weapon character who carries the flag is out of the
damage count while he carries". Piece 3 puts that into the split plays and the numbers plays. On the development set
it changes: 16 split plays gone and 12 new; 21 plays whose job goes from "kill" to "keep them busy and lose nobody";
1.7% of the seconds read as level. Four rows he marked are touched. His marks are not asked for again (R-903); the
rows are shown.

| Row | Replay and time | What he marked | What it reads with piece 3 |
|---|---|---|---|
| f1-b870-9, Classic, correct | hold v Men, Uncharted Isle, 2:28: https://gvg.report/report/b870f84e-b838-5f2a-ae83-b1e25499d9ee#map | Men six against hold's four at the stand. "Men (strong side): Kill with the numbers while their players are away. Met" | "Men: Keep them busy and lose nobody (a kill is not expected of it). Met", because Men's Hammer is carrying at 2:28 |
| f1-c19f-10, Classic, correct | Men v NwAy, Corrupted Isle, 4:22: https://gvg.report/report/c19f13e3-7c93-5ea8-ae4c-16f2d75104da#map | NwAy's Dervish split by the front door against Men's 8 Monk; "NwAy: Hold the monk there; the main team's job is to kill. Met" | NwAy's main-team play "kill at the main fight" is gone: at the phase's middle second the engine reads one damage against two monks for each side |
| f1-9b5c-28, Visible, correct | HC v Team, Imperial Isle, 10:06: https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map | HC's split of three by the back door; both sides' calls correct | His two marked calls keep their words. A new play appears for HC's main team (Team's damage at the main fight read as three, not four) |
| w1p1-149f-4, earlier set, right | Men v Apes, Imperial Isle, 1:14 (the play runs from 0:54): https://gvg.report/report/149fbdc6-f703-5171-a24e-9165a20cecb6#map | "Apes (strong side): Kill with the numbers while their players are away. Not met" | "Apes: Keep them busy. Met", because Apes' Dervish is carrying |

**What the data says.**
- For the ruling (T2, 1,004 matches): at the main fight a ratio met only by counting the carrier kills 0.08 a minute; a
  ratio not met kills 0.11; a ratio met without him kills 0.64. A carrier adds nothing to the kill count. His ruling
  holds as he worded it.
- Against the way piece 3 applies it (**checked here**, on the raw carry record): the ruling says "while he carries".
  Piece 3 reads one second and applies it to the whole play.
  - hold v Men, the play from 2:28 to 4:38 (131 s): Men's Hammer carried from 2:28 to 2:37, **9 seconds**. Men's
    Ranger carried 7 s later on. For the other 115 seconds Men had every damage dealer in the fight. Men did kill.
  - Men v Apes, the play from 0:54 to 2:10 (77 s): Apes' Dervish carried 20 s of it.
  - Men v NwAy, the phase from 4:22 to 11:16 (415 s): NwAy's AoB Dervish carried 24 s (7:24 to 7:48) and NwAy's Hammer
    23 s (8:20 to 8:43); the phase's middle second falls at the end of the Dervish's carry. In that window I found no
    weapon character of Men carrying at all, which does not match the builder's note ("a weapon character carrying on
    each side"). That needs tracing before the piece joins.
- Also from T2: a team up one player without its ratio still kills 0.27 a minute, against 0.11 level without it. So
  "a kill is not expected of it" for a team six on four is stronger than the data.

**Options.**
- (a) R-1064 stands and piece 3 joins as built. The four rows read as above.
- (b) **R-1064 stands, and piece 3 is mended before it joins so that the carrier is out only for the seconds he
  carries** (the play's job read over the play, not from one second). Then the rows that still move are shown to him
  once. **Recommended.** It is his ruling as he worded it; the fault is the builder's reading of "while". On these
  three plays the carrier is out for 7% to 26% of the play, so I expect most of the 21 changed jobs to come back.
- (c) R-1064 is kept out of the plays until the next round, when the ratio lines themselves change (questions 2 and
  5), so the plays move once and not twice.

**Checked against his words.** R-1064 is his, answered "a)", and nothing here asks him to change it. The two Classic
marks were made before the ruling, on a count that included the carrier; both rows' checks still pass. If he would
rather see every moved row before anything joins, (c) costs nothing but time.

### Question 2. The ratio against one monk: two damage, or three?

**What it is.** R-457, his words: "two or more damage can kill against one monk, four or more against two, five or
more against three." In commentary at 1:22 of Crew v hook he says two damage "cannot really kill" a lone 7 Monk.

**The data** (kills a minute at the main fight, 1,004 matches):

| | one more damage than monks | two more damage than monks |
|---|---|---|
| against one monk | 2 on 1: 0.15 | 3 on 1: 0.46 |
| against two | 3 on 2: 0.12 | 4 on 2: 0.38 |
| against three | 4 on 3: 0.18 | 5 on 3: 0.51 |
| against none | 1 on 0: 0.06 | 2 on 0: 0.52 |

Two on one sits with the cells his ruling already calls not enough. Two on one does kill a monk low on energy (0.30
a minute) and hardly one who is high (0.06).

**Options.** (a) Three on one: the lines become three, four and five, "two more damage than monks". (b) Two on one
stays. And with (a): against no monk at all, does "any damage" (R-462) stay, or is it two?

**Recommendation: (a), and R-462 stays as it is**, as Fable Analysis 25 recommended. **Checked against his words, one
thing he should weigh:** R-457 was not only a table. His own example in it is "with two monks defending a split of
three or fewer damage the main fight can be two damage against one monk", given as a spot where the main fight has
the job to kill. With (a) that example no longer gives the main team the job. If he meant that spot as a kill to
make, then (b), or (a) with low energy on the monk as the exception, fits him better. Both ways are stored already,
so nothing waits.

### Question 3. What counts as a double run?

**What it is.** R-472, his words: "a second player goes back to run the next flag while the first is still capping,
so that the next flag is picked up sooner than the first runner could have done it." In commentary he also calls it a
double run when the second player goes a few seconds after the cap (Men's Monk at 3:10 of hdm v Men, "a little
late"), and at 2:57 of Crew v hook he says hook's Warrior "should double run". Seven of the engine's 25 differences
from his commentary are these words.

**Options.** (a) A double run is the next flag run by a player other than the capper, who sets off before the capper
could have got back; it is "late" when he sets off after the cap. (b) Only when the second player has gone before the
cap, as built.

**Recommendation: (a).** **Checked against his words:** the test inside R-472 itself is "picked up sooner than the
first runner could have done it"; "while the first is still capping" describes the usual timing. (a) keeps his test.
One thing must be kept from R-472 that the option as written does not say: a player who picks up the next flag
because he is home anyway (back from a split, or resed at the base) "was not sent back to run, and is no second
runner". With (a), T1's line "a single run sent at once does as well as a double run" has to be cut again by who the
runner is, since some of those "single runs" become double runs.

### Question 4. The usual defender where a team has no Mes/A

**What it is.** R-1068, his answer "As recommended": "the Mes/A where a team has one, otherwise the midline player who
carries its flag most." As built, on 13 matches 17 teams have no Mes/A; for 9 of them that player is a Word of
Censure smite monk (Men's Monk 4 in both of Men's commentary games), for 6 a lone Mesmer or an Air Ele, for 1 nobody.

**Options.** (a) The smite monk can be the usual defender. (b) Smite monks are left out, and it is the other midline
player who carries most.

**Recommendation: (a).** **Checked against his words:** a Word of Censure monk is damage and midline by his own
ruling (R-698), so (a) is R-1068 as written; and in his commentary on Men v HC it is Men's Monk 4 who holds HC's
Ranger one against one and who carries Men's flag. I found nothing of his that points to (b).

### Question 5. The Ritualist in the kill ratio, by his bar (amends R-457)

**What it is.** R-457 counts "a ritualist healer" as damage. For hypothesis H1 only, he left Ritualists out "for now"
(R-1036). The tests asked what a Ritualist is worth on each side of the count.

**The data** (746 Ritualists in 1,004 matches):

| His bar | How many | As one of our damage | As one of their players, against our kills |
|---|---|---|---|
| Spirit Light Weapon, Bloodsong, Channeling (the common one) | 663 | about four tenths of a damage dealer: five on three with him 0.36 kills a minute, a whole damage dealer in his place 0.56, four on three 0.20. Holds, inside one match too | nothing overall; near a monk where we bring little damage (three on one 0.54, with him beside the monk 0.34), nothing where we bring five or six |
| healing or protection (Weapon of Remedy, Shelter and Union, Restoration) | 49, in 36 to 42 matches | about nothing | about a whole backline monk: five of ours on their three monks kills 0.53 a minute, with him there 0.09 |
| spear (Spirit's Strength with spear attacks) | 20, in 12 matches | about a whole damage dealer where it can be read; too few for a figure | no difference |

Two moments read: a healing Ritualist at hold v Men 8:40,
https://gvg.report/report/1d32e8ac-c0df-5531-a41e-6743b750a3f2#map ; a spear Ritualist at hdm v BcS 1:38, two kills at
1:47, https://gvg.report/report/c2471e65-5977-5e78-af6d-5fe6ddabc0c2#map

**The three parts, with the options.**
1. The healing or protection Ritualist: (a) out of his team's damage and counted as a backline monk on his own side;
   (b) out of the damage only; (c) damage, as ruled.
2. The common Ritualist, as one of five on three: (a) counts as damage, as ruled; (b) left out; (c) kept as his own
   level, "the ratio met only with a Ritualist", with its own kill rate, and not one of their monks.
3. The spear Ritualist: (a) a whole damage dealer, and a weapon character under R-1064 (out of the count while he
   carries the flag); (b) as any other Ritualist.

**Recommendation: 1(a), 2(c), 3(a)**, as Fable Analysis 26 recommended. **Checked against his words:**
- 1(a) goes against R-457's own words ("a ritualist healer counts as damage"), so it needs his say. It follows the
  way he already tells a backline monk, by his bar and not his profession (R-698). **The data is thin**: 49 bars in
  about 40 matches and a few guilds, and inside one match it cannot be told. The size is large (0.53 to 0.09), which
  is why I still recommend it.
- 2(c) changes nothing he ruled; it adds a middle level between "met" and "not met". In a report it would read "five
  on three, one of the five a Ritualist: kills come about half as often".
- 3(a) rests on GvG reasoning more than on data (20 bars): he attacks with a spear, so R-344's reason and R-1064's
  apply to him as to a Paragon.

### Question 6. What "level" means for a flag chain when teams trade caps (not blocking)

**What it is.** R-1069: a chain is read back "as far as the last time the flags were level with eight alive on each
side". R-205 had "flag lead within 10 s". In a game of trading caps the tally (R-408) jumps a whole flag at every cap,
so by the second it calls the game level for the few seconds between a cap and the answer. On hdm v Men from 0:24 to
5:54, hdm's caps stood 5, 10, 13 and 18 s before Men capped over them; Men's stood 67, 66 and 30 s. hdm was behind
from the first cap, gaining slowly, never level, as he said at 2:36, 3:53 and 5:28.

**Options.**
1. Two holds of the stand in a row within 10 s of each other are level; otherwise the team whose cap stood the
   shorter time is behind. Built so now.
2. The tally near nought at a second. It ends his 5:28 chain at 3:53.
3. Something he names.
4. The total time each team has held the stand so far. It fits every chain call and his "HC is behind" at Men v HC
   9:49 (Men 373 s, HC 197 s), but a two-minute edge is never made up, so nearly every chain would start at the
   first cap of the match.

**Recommendation: option 1, with two cautions.** **Checked against his words:** it gives all seven of his chain
calls, and it keeps R-205's 10 s, though it moves that 10 s from "flag lead" to "how long a cap stood", which is a
change of meaning he should know he is agreeing to. The cautions: (i) it was defined after reading those same seven
calls, by the session that then scored them, so it has not been tested on a call it had not seen; the next
commentary he records is its first real test. (ii) It does not agree with him at Men v HC 9:49, where it reads Men
behind and he says HC. Chains are stored only, so it can change at his word without touching a play.

**His two flag words that no reading explains** (told to him, no question): Men v HC 9:49, "HC is behind on flags"
(HC holds the stand since 9:11; the tally has HC 0.6 ahead; HC's next flag is 0.39 of the way, Men's 0.78); Crew v
hook 3:45, "hook a little ahead" (Crew holds the stand; the tally has Crew 0.43 ahead; hook's next flag is in hand
since 3:23, Crew's is not picked up until 3:58). In both, the team he calls ahead does not hold the stand but has its
next flag nearer. If he can say what he was reading there, it is a check on the tally worth having.

### Question 7. Set 3 (our own split): his marks

Not a question to rule: it waits for him. Ten situations are live to mark on the site (Situations, set 3), two
questions each and one with three. The tested results are sealed by kind of situation (R-1060) until he has marked.
A fresh Fable Analysis reads the marks. T8 (our split's pace and when it leaves) waits on them, and so does the one
fit of the price (R-1055: after set 3, the flag decisions and the push on the Lord).

### Two smaller items already with him

- **A call against a tested line that pays off:** filed as answered by his own third example (the data's right call
  is given, and the result is told beside it), unless he objects.
- **The parked marking list** (the old engine's and old price's rows): proposed to drop it for good, since the
  commentary build list has replaced it. By his rule of nothing interim, "parked" should become "dropped" or come
  back with a date.

---

## Part 4. An honest review of the build against its goal

### Does round 4 make the report better or more correct?

**Not yet, and for its main aim only in part.**

1. **No report line changes.** That was the design (the state is stored and tested before anything reads it,
   R-496), so it is not a fault. But it should be said plainly: a day of eight builders has added records, and the
   report he would open is the same as on 5 December.

2. **The round's stated aim was missed where it mattered most.** C40 found about ten of the engine's 25 differences
   from his commentary came from reading the ratio at the wrong group. Round 4's state "by side of the map" was
   built to mend exactly those. After the build and eleven mends, four of the seven such calls still differ, because
   the groups are still made by the old joining of players into fights: Men's Ranger on hdm's pit is "in the fight" at
   hdm's front door from 3:59 to 5:46 of hdm v Men; all eight of Crew are tied into the stand fight from 7:41 of
   Crew v hook, so Crew's 7 Monk is never "alone" there. The first build also judged "main team" by head count, which
   is the very test it was meant to replace; mending that changed 37.6% of all seconds. The lesson is filed
   (WRONG-TURNS 34). What it means for the plan: the next round's first item, the joining of players into fights,
   **moves plays and is the real work**; round 4 built the shelf and not the thing on it.

3. **The moment test does not show what its headline says (checked here).** I ran the acceptance script's own
   moment test on `engine-round-4` 369bcc46 and got its figures back (60 his, 7 the other team, 4 none). Then I ran
   it at seconds he did not call: each of his 71 calls moved by 45, 60, 90, 120 and 150 s each way within the same
   game (602 tries).

   | | a matching moment for his team | for the other team | none |
   |---|---|---|---|
   | at his seconds (71) | 85% | 10% | 6% |
   | at seconds he did not call (602) | 74% | 12% | 14% |

   By kind of call it is no better: his ratio calls 79% at his seconds against 87% elsewhere; his split calls 92%
   against 86%; his flag calls 82% against 70%. The cause is plain: the three games hold 133, 159 and 165 stored
   moments, about six a minute, and the script accepts several kinds for each kind of call, so something fits within
   15 s nearly anywhere. The shifted seconds are not a perfect yardstick (he talked nearly without a break, so many
   fall near another call of his), but the conclusion is safe: **"60 of 71" must not be read as the engine finding
   his moments.** It mostly shows the engine stores a great many moments.
   - What to change: score a moment only on the same kind **and** the same players or group, within a tighter time;
     report the rate at shifted seconds beside it every time; and count the other direction too, how many stored
     moments in his commentated minutes he did not call. A reading that fires six times a minute where he speaks
     three times a minute is not yet reading the game as he does.

4. **The fields test is the honest one, and it is middling.** Of the things he named that the state can be compared
   on, 64 are the same and 30 differ; twelve or thirteen of the 30 are real faults, the rest the script's limits. But
   42 more are absent, and 83 are things the state does not hold at all: what a team should do, a kill threat, energy,
   a res, skills ready, a collapse, an answer. Those 83 are most of what makes his commentary a commentary. Round 4
   was never meant to cover them, but the acceptance figure hides how much of a call lies outside the state.

5. **The stored state flickers far faster than he reads the game.** A stretch (a run of seconds in which nothing
   discrete changes) has a median length of 3 s; 1,987 stretches under 3 s read "just back"; jobs are "lost" that
   were never held 10 s. Nobody commentating changes his reading of who has the kill every three seconds. Before any
   moment kind is used in a report, each needs the check the "free" moments got (twenty read against the replay:
   after the mend eight of ten held, before it four of ten). Only "free" has had it. I would read ten of each other
   kind against the replay before the trial's counts are believed: the job taken, the job lost, "the job held and no
   attempt", "capped and nobody sent", "outnumbered and not leaving", and "on our ground".

6. **One stored field is dead.** For fault B the joiner stored, on every "back from a split", whether the player was
   in his main team when the split ended. As built it is false on all 968 entries, so it divides nothing; the trial
   would carry it for no purpose. Drop it or mend it before the trial.

7. **The chains have a link that is wrong by construction.** "The next flag late" reads Men at -1.00 from 3:54 to
   9:19 of hdm v Men: Men sat on the stand for five minutes and boosted twice, and had no need of a next flag. The
   builder reported it and it was left, to be "told apart" by two extra fields. A team holding the stand through its
   own boosts is not late with a flag; the link should not exist there. Also, in one match nine boosts carry the same
   nine links, so a chain as stored repeats the same story many times. Neither matters while chains are stored only;
   both must be mended before a chain is ever worded.

8. **Piece 3 should not join as built** (Part 3, question 1). The ruling is sound; the piece reads it at one second.
   And one of its claims (a weapon carrier on each side at Men v NwAy) did not come back when I looked at the carry
   record.

9. **The tests are honest about their limits, which is to their credit.** T6 is said to be too few and not yet a
   test of his call; T2c's healing Ritualist is said to rest on about 40 matches; a design fault (a second half that
   only mirrored the first) is owned; three lines told to him were withdrawn within the day. The pattern to watch is
   the one the wrong-turn list names itself: twice today a reading of his words was fitted to the two or seven calls
   in front of it (his flag words; "level" on the holds). The cure is the same each time: a reading of his words is
   scored on calls it has not seen. That needs more commentary, which he has already been asked for (a long 8 v 8 to
   a Lord push or 28:00).

### What is not saved, or not in step

- **His 79 calls as test rows, and the script that scores them, are not on GitHub.** The rows are in the app's notes
  folder; the script is in another session's temp folder, which a restart can clear. By the project's own rule, saved
  means on GitHub. The rows are paraphrases with times, which the repository allows (`data/commentary/`); the script
  can live in `tools/golden/` (not in `tools/replay_analysis/`, which would force a full rebuild). Until then the
  round's test cannot be run again by the trial or by anyone else.
- **ENGINE_NOTES section 49 is still a draft outside the repository**, and the draft is out of date in places: it
  gives 878 free moments and 5.00 moments a match-minute (now 719 and 4.82), and the count of real differences is 12
  in one place, 10 in HANDOFF's overnight line, and 13 by the co-ordinator's own list.
- **HANDOFF's "State" heading still says the next ruling is R-1064.** The register runs to R-1071; the next is
  R-1072. A new session that trusts the heading would number over his rulings. "Open for Denning" has also grown far
  past what a page can carry; several items in it are answered and can go.
- **The coverage grid's three new rows** (who has the job to kill; nothing done; chains) still read "round 4" with
  every state "no". True, and worth keeping in front of him: none of the three has a time, an example, a usual
  result or faults.

### What should change before the trial

1. His answer on question 1. If (b): piece 3 mended to read the carrier over the play, the Men v NwAy claim traced,
   the moved rows shown again, then joined, and the one marked line in the state swapped so the state and the plays
   tell an Assassin the same way.
2. The dead field dropped or mended.
3. The 79 calls and the scoring script saved to GitHub, with the shifted-seconds rate printed beside the real one.
4. Ten moments of each kind read against the replay, as was done for "free".
5. ENGINE_NOTES 49 filed with the figures as they stand at the trial's commit.
6. Nothing else. I agree with Fable Analysis 26 that the trial should not wait for the joining of players into
   fights: T6b, T10b and the chains do not lean on it, and it moves plays.

### What the next round should be (the list is in HANDOFF and TEST-QUEUE; the order here is this review's)

1. **The joining of players into fights**, first and alone if need be. Count first how many seconds one "fight"
   spans two places a walk apart, and how many plays would move. This is the root of the largest class of
   differences from his commentary, in round 4 and in C40 alike. It is a rebuild at the root, tested on his marked
   rows (R-465), and it is the one item that makes the report more correct rather than larger.
2. **Who is the splitting team** when both teams have players at the other's door (Crew v hook 4:36: he has hook
   splitting four and Crew defending with five; the engine has Crew as the split).
3. **The ratio lines, once**: his answers to questions 2 and 5 and R-1064 together, so the plays that use the ratio
   move one time.
4. **Damage on one player** ("three damage on the 7 Monk"), after checking on a sample that the replay's attack
   records can give it (R-707).
5. **The missing kinds of moment**, put to him first as new kinds: a flag held at home while their boost clock runs
   (hdm v Men 4:52, 5:53); no runner sent while the main fight cannot kill (Crew v hook 2:57).
6. **The engine facts that read the largest group moved to the main team of R-335**; fault B of the free moments; the
   cap stored after a match's end; the flag plays with no stored set-off; the kill-at-the-stand reading that stores
   nothing in Men v HC, so his 6:33 and 7:25 calls are in no test.
7. **Fewer, firmer moments** before more kinds: the lengths in Part 2, item 7 tested against his commentary's own
   pace.

### The fifth round: ready, fitting his word, merging cleanly?

**Fits his word.** R-1071 names four things; all four are there (the fourth was already built). R-1065's own
conditions are met: the deaths whose kind changes are counted (44 of 570, each with link and time in `r5-f2.md`) and
the rows he marked that it touches are shown (two, both already marked incorrect for other reasons: Men v Crew 27:06,
Men's AoB Dervish, https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map ; Men v NwAy 4:35, NwAy's Stand
Mesmer, https://gvg.report/report/c19f13e3-7c93-5ea8-ae4c-16f2d75104da#map ).

**Merges cleanly (checked here).** In-memory merges with no conflict: `r5-f1` onto `engine-round-4`; `r5-f2` onto
`engine-round-4`; `r5-f1` with `r5-f2`; `r4-3` onto `engine-round-4`; `r4-3` with `r5-f1` (both touch `common.py`, in
different places). `r5-f3` is an empty commit and needs no merge. A clean merge of text is not a tested engine: see
below.

**Ready, with five things to do before the switch is ever turned on.**
1. **The 60% line reaches into round 4, and nobody has run that.** With the switch on, pressure records on the
   development set go from 2,839 to 5,461, and kills credited to pressure from 848 to 1,003. F2's check that "no
   play moves" was run on main, before round 4 existed. Round 4's "the job to kill held 20 s and no attempt" and
   "outnumbered and neither attacking nor leaving" count a pressure record as an attempt, and "why no kill came"
   lists them (checked here in the code: `statemoments.find` and `jobstretch` read `execution.pressure`). With
   nearly twice the pressure records, fewer "nothing done" moments will fire. Run the on-and-off comparison again on
   the joined branch and count them.
2. **The tested sizes stored on records were measured at 225.** The second and third rounds' facts carry figures from
   his hypotheses that read pressure records (an attempt carried on by pressure, a monk under attack). With the line
   moved, those tests have to be run again on the new records before their sizes are shown beside a play. DIRECTION's
   list for after the fit names only what is read off the win chance; this is not on it and should be.
3. **Two lines for "low"**: a death not kept under pressure still starts at 225 (Part 2, item 29). Settle it before
   the fit.
4. **F1 and F2 have never been run together with the switch on.** Each was checked alone. One joined fifth-round
   branch and one on-and-off run of the development set would close that.
5. **What he should be told about his own figure, no question:** 60% of a typical maximum is about 290 to 325 health,
   against 225. He chose it knowingly over 47%. Its effect is large: about twice as many stretches a match are
   "under pressure". If that is more than he meant by "under pressure", this is the moment to say so; if it is what
   he meant, nothing changes.

One note on F3: the pair "aggressiveness with a boost made certain" is listed under the fight where the rule would
put it under the Lord. It moves nothing today; it should be looked at when the fit's ledger is first read.

---

## What was read, what was checked, what was not

- **Read whole:** HANDOFF (aa3347c8); PLAN sections 1, 2 and 12; DIRECTION's needs, standing rule, state and plan, and
  the purpose he set; `r4-acceptance.md`; `r4-engine-notes-49-draft.md`; `fa26-round4.md`; `r4-1.md`, `r4-2.md`,
  `r4-3.md`, `r4-4.md`, `r4-5.md`; `r5-f1.md`, `r5-f3.md`; the rulings named (R-205, R-335, R-344, R-408, R-457,
  R-462, R-465, R-472, R-496, R-554, R-698, R-903, R-1036, R-1053, R-1055, R-1057, R-1060, R-1064 to R-1071), by
  search.
- **Read in part (the head and the builder's own choices):** `r4-6.md`, `r4-7.md`, `r4-8.md`, `r5-f2.md`,
  `fa25-read-t1-t2-c40.md` (Part 1), `fa26-tests.md` (Part 1), `fa26-chains.md` (Part 1), `fa26-flagwords.md`;
  TEST-QUEUE's rows and WRONG-TURNS 33 to 35.
- **Checked here, by scratch scripts outside the repository:**
  - the moment test at his seconds and at shifted seconds, on a scratch checkout of `engine-round-4` 369bcc46 (since
    removed), with the joiner's own script and Fable Analysis 25's 79 rows;
  - who carried a flag, second by second, over the plays of three of the four moved rows, on main's code;
  - the merges of `r4-3`, `r5-f1`, `r5-f2` and `engine-round-4`, in memory;
  - that `statemoments.py` reads pressure records, and that the weapon stand-in still stands in `situation.py`, by
    reading the branch.
- **Not read:** `t6.md`, `t10.md`, `c42.md`, `c42b.md`, `t2b.md`, `t2c.md` themselves (taken from Fable Analysis 26's
  reading of them); `fa25-round-list.md`, `fa25-parallel.md`; `c40-engine-beside-commentary.md`; any sealed file.
- **Not checked:**
  - any builder's development-set run, score or compare: taken from their notes;
  - the figures of T1, T2, T2b, T2c, T6, T10: taken as read by Fable Analysis 25 and 26;
  - the fourth moved row (HC v Team 10:06) on the carry record;
  - why the builder's note has a Men weapon carrier at Men v NwAy and the carry record shows none in that window;
  - how many of the 21 changed jobs would come back if the carrier were read over the play: an expectation from three
    plays, not a count;
  - the fifth round with its switch on, on any branch: nothing was run with it on here;
  - the shifted-seconds test has a known softness: his calls are dense, so a shifted second is often near another
    call. It shows the test cannot tell his seconds from others; it does not measure how many stored moments are
    true.

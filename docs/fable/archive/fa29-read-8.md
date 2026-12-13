# Fable Analysis 29, read 8: Step 2 built, the four traces, and his answer on what a report tells (8 December 2026)

Read whole: `rebuild-step2.md`; the head of `rebuild-step2/T4_twenty.md`. Run myself (his rule at casting range,
on my copy of the engine): four of T4's twenty at a second inside each (NwAy v SKT 17:00 and 17:20, hdm v One 8:45,
push v True 8:10, 옷옷옷옷 v Men 14:30); Men v RACK 16:46 to 17:04 every four seconds. Not read: the trace files
`T1_dz.md`, `T2_sit6.md`, the three of T3, `T4_wide_twenty.md`; the other sixteen of T4's twenty; the code of
`r6-rebuild`.

## (a) The traces

**Step 2 passes as built** (`r6-rebuild` c96d54eb): switch off the plays file is the same byte for byte; switch
on 319 pass and 3 fail, the same three, self-check 0; `fights_now` stored and read by nothing. Storing it with the
switch on only is right.

### Mend first: T1, then T2. Two small mends, each scored on its own

**Mend A (T1): the hold reads an act only once it is made.** The trace is exact. Team's Warrior reads out of the
five's fight for eleven seconds running, the five read out of it for four, and at 6:27 they are all brought back
because Dz's Prot will hit the Warrior six seconds later. That is Step 1's look-ahead, still alive in `holds` and
`acts_at`. The principle was settled in read 4 and nothing since has moved it: an act counts from the second it is
made. So in the hold of rule 3, acts are read up to that second and not after it. Nothing else in the rule
changes: not `FIGHT_HOLD`, not `FIGHT_ACT`, not the twelve seconds.

I expect this alone to finish T1: with no act to come, the Warrior is out from 6:19 for twelve seconds, he has
left from 6:19, and rule 4 then ends the fight on Team's 7 Monk at his death at 6:23, as it stands. **If the five
are still held after mend A, hand in the trace again and add nothing.** The builder's other observation (rule 4
does not ask whether the last enemy is in another fight of the second) is mended only if that trace shows it is
still the cause.

Tests: Dz v Team, the five told in no fight from 6:24 to 6:29 and the Warrior told at the stand from 6:20; from
6:30 one fight with all of Dz but its 8 Monk. Kept: Men v RACK 15:10 to 15:24 (4 v 2 and 3 v 5), Men v Apes 2:10
(5 v 3), Men v hold 10:40, Dz v Team 4:36.

**Mend B (T2): a fight of the second most of whose players are in no fight is a new fight.** At situation 6, 5:19,
the back-door fight of the second has seven players; six are in no followed fight and one (hook's Monk 5) still
carries the front fight's name. Rule 3 gives the whole seven the name "most of its labelled players" hold, and one
of one is most. So Crew's four and hook's three are told in the front fight, 6,177 across. The rule's own words
are that a raw fight holding nobody already in a fight starts a new one; six of seven is that case in all but one
player. Mend: the join looks at most of the fight's players, not most of those who have a name. Where most of
them are in no fight, it is a new fight; the one who carried a name leaves his old fight by rule 3 as anybody
does. No constant.

Tests: situation 6, 5:19 to 5:26: two fights, hook's Warrior 2 and 8 Monk against Crew's front four, and hook's
Ritualist, Monk 5 and Prot against Crew's four at the back door; never one fight across both before the merge.
(After 5:26, when hook's three stand out of range of the four, what is told is whatever the following then
gives; the "three against four" of his account is the split's answer, Step 6. Report it, do not mend it.)

**For each mend, on `r6-rebuild`, behind the switch:** the development set; the score with main's key, **319 pass
and 3 fail as the floor, no passing row to fail**; `compare.py` against the step before; self-check 0; switch off
still equal to main. Then T3's count and T4's count again, since both mends move them. Stop and hand in on any
passing row failing.

### T3 and T4: nothing mended now, and why

**T4 is mostly the stand-off, and it is not a fault of the following.** I looked at four of the twenty. In all
four the two teams stand 2,000 to 2,800 apart with nobody in casting range of an enemy (at 옷옷옷옷 v Men 14:30
the nearest two are 1,415 apart), and the following goes on telling the fight they were in. That is the 6% of
told seconds in which his rule has the player in no fight for twelve seconds or more. It is two true things at
once, and his answer below is what separates them:
- the teams are still **facing** each other, and their numbers are still the numbers of that fight (he rules a
  seven against eight from the death that makes it, R-1109, whether or not anyone is in range that second: at Men
  v Crew 24:00 to 24:10 the second has no fight at all and the play rightly starts at 24:00);
- nobody is **fighting**, and no kill is to be made in those seconds.
The followed fights tell the first. `fights_now` tells the second. So `_followed`'s hold across a stand-off stays.
What changes is downstream and later (Step 8): the kill terms are made both ways, on the followed fights and on
`fights_now`, and the table says which is right. At eight on eight a tenth of the seconds being a stand-off would
lower every rate in the table.

**T3 waits for the recount after A and B.** Of the 62, the builder's count says the merge rule as it stands
would join 3; the rest are one player of the small fight standing in the big one, or two fights that touch for a
few seconds and part. One of the three traced (NwAy v Men 10:23 to 10:32) is a stand-off again. Joining on "a
link" in place of "most of each" is a new rule, and the builder was right not to measure it unasked. I read the
three traces before saying more.

**Width** (11,594 fight-seconds over 4,000 across) is made by the hold through a team mate, link after link, and
by players gone for under twelve seconds. Left until T4's question is settled by the table: narrowing the hold
moves his rows.

### The three failing rows, after this hand-in

- **f1-5168-31, Men v Crew:** passes its new check (Men down from the death at 24:00). It fails only the old check,
  which is retired when the switch goes on.
- **f1-45cf-34, Men v RACK 16:50:** neither reading has a numbers difference at RACK's pit until 17:04. It goes to
  him as the one question below.
- **f1-d492-27, hold v RACK 10:04:** the split record; Steps 5 and 6.

## (b) The ruling his answer settles

His answer agrees with option (a), in his own reasoning, and he asks what Fable thinks. I think (a), for his
reason and one more: his rule for the second and his twelve seconds were never in conflict. One says who can
reach whom now; the other says what is worth telling.

- **R-1111.** Which fight a player is in is a fact of the second; what a report tells is steadied by twelve
  seconds. His calls of 8 December on HC v cope 1:20, Dz v Team 6:28 and Men v RACK 15:10 were calls of those
  seconds. A numbers difference that lasts under twelve seconds is not told, because nothing can be done with it.
  (2026-12-08, Fable Analysis 29's read 6, section c: "I was just asked at those specific seconds so I answered
  but like 12s is way too little to do anything so we don't want the report cluttered with like 100 rows of 10s
  player advantages.") Read by Claude as option a: the engine stores both, the fights of the second by R-1110
  (`fights_now`) and the fights as told, followed through time by R-350, R-579 and R-488. Sits beside R-1110 and
  says what R-1105's and R-1110's examples are examples of.

**It settles the HC v cope test as written.** The second: HC's Hammer and cope's 4 apart from the main fight from
1:17 to 1:27. As told: one fight, 7 v 7, then 7 v 8 from 1:30. The build already reads both that way.
It settles Dz v Team 6:28 the same way: the second has Team's six on Dz's three, his call; as told, Team's
Ritualist, who walked into range that second and off again inside twelve, need not be counted, and the test of
the told reading is only that the five of Dz are in no fight.

**The review key** (open checks, made live with the switch):
- **f1-3d0f-9, HC v cope:** the check of read 5 is put in two parts. `fights_now` at 1:20: HC's Hammer and cope's
  Mes/A in a fight apart from the rest. The followed fights: one fight through 1:20, and a numbers play with HC
  down 7 v 8 from about 1:30 (his mark). His sentence of R-1111 added beside his sentence of R-1110.
- **f1-15a2-16, Dz v Team:** the same two parts. `fights_now` at 6:28: one fight, Team's six and Dz's Mesmer, Monk
  2 and Monk 3. The followed fights: Dz's other five in no fight from 6:24 to 6:29.
This needs the score to read `fights_now` for a check; if `review.py` cannot yet, the first part of each is held
as a note and the builder says so.

**Other pages:** `docs/DEFINITIONS.md`, the line on what a fight is, in two parts; a **Denning:** line on the
tactics page with his sentence.

## (c) For Denning

**In answer to "What does fable think?":** the same as you. Your rule says who can reach whom at a given second,
and the engine now reads every second that way. Your twelve seconds say what is worth telling. The engine keeps
both: the second, to know who could be hit and by whom; and the steadied reading, for the numbers a report tells.
Nothing under twelve seconds becomes a row.

**One question: Men v RACK 16:50.**
https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map, 16:46 to 17:04.

The old page told you this as "Men up on numbers in the main fight, 8 v 6 at RACK's pit" from 16:50, and you
marked it correct. By your rule of who can cast on whom, it reads differently for eighteen seconds:
- at RACK's pit it is 5 v 5 (Men's 7 Monk, Prot, Hammer A, Ranger and Stand Mes against five of RACK);
- beside it, 1,300 to 1,900 away, Men's 8 Monk, Hammer B and Mes/A are on RACK's Hammer, who dies at 16:54, and
  then on RACK's 8 Monk;
- from 17:04 the three are back and it is one fight, 8 v 6.
It is the same shape as the chase at 15:10 in this game, which you called two fights.
- (a) As your rule reads it: 5 v 5 at the pit and three of Men on one of RACK beside it; Men are up 8 v 6 at the
  pit only from 17:04. *Recommended.* It lasts eighteen seconds, so it is not a blip, and it is your rule.
- (b) As the old page had it: Men up 8 v 6 from 16:50, the three counted with the pit.
- (c) Something else.

**Also for him to know.** Where two teams back off and stand 2,000 or more apart for a while, the engine goes on
telling their numbers (a seven against eight is still a seven against eight while they face each other), but by
your rule nobody is fighting in those seconds. About a tenth of the seconds of a fight are like that. The kill
rates in your tables will be made both ways, with those seconds in and out, and shown to you side by side.

## Decided by Claude (his to overrule)

- Mend A before mend B; the rule-4 change only if A's trace still shows the fight carried.
- `_followed` goes on holding a fight across a stand-off. `fights_now` says whether anyone is fighting. The kill
  terms are made on both, later, and the table decides.
- T3 is recounted after the two mends before anything is said about the merge rule.
- The key's checks for his calls of a moment read `fights_now`; his marks on rows read the followed fights.

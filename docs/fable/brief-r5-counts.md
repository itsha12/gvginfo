# Brief: the read-only counts, now (round 5; the fresh read's Part E 4 and Part D; Fable Analysis 27, 7 December 2026)

Two Opus builders, read-only, on round 4's trial output (`trial-output` 864eff74, engine `engine-round-4` c43cd227).
No engine file changes, no commit; scratch scripts outside the repository; results to the notes folder as
`r5-c1.md` and `r5-c2.md`. Each result goes to the co-ordinator, not to Fable.

Give each builder, whole: Part A of `docs/fable/day-review-2026-12-07-answers.md` and his three answers of the fresh
read (from the co-ordinator's words file). This brief is read against those words, not the other way round.

**What these counts are for.** His central claim (R-1082): flags, double runs and splits are played to get a player
advantage or the damage-to-monk ratio needed to kill; a team runs until its lead lets it stop and keep eight, and
the other team must fight seven on eight or give up the boost. Items 11 and 12 are built on that. These counts say
early whether the data shows it and whether the engine's records can see it. Earlier results are thin or mixed (H29:
the kills staying is meant to buy did not show; H6b leans; T1's turn at 0.6 to 0.9 of a flag).

**Kept to where the groups are sound.** The joining of players into fights is being rebuilt (item 9). So every count
here uses only seconds in which neither team has a split out or an answer out and each team's living players not on
a flag errand are in one group together. Say how many seconds that keeps. Every figure is run again on the new
groups later; say so on the page.

**The checklist** (WORKFLOW, "Hypotheses"): count first; the direct result first (kills, deaths), win chance not at
all; the fair comparison is the same teams in the same match; the fight held alike (the deaths model's fight state
in thirds, players alive, the minute); a no-information run with the label shuffled inside the held cells; one event
counted once; ten cases a side at random with replay link and time, read; four verdicts only (holds, leans, no
difference, too few); under 30 matches is too few. Definitions are fixed below before any data is looked at: no
cut-off is tried until one passes. A word of his with no reading: stop and ask.

## Builder C1: the flag run and the stay

**C1a. What a flag run costs in the fight.** For every flag run (the engine's set-off, R-546, to the second the
runner is back in his team's fight by R-350's 12 s):
- the seconds his team is a body down at the main fight, and the same on the engine's other clock (the runner
  leaving the base), shown side by side (clock faults: wrong turns 23 and 32);
- kills each way a minute in those seconds, against the same two teams at eight on eight in the same match;
- cut by who runs: a weapon character, another damage dealer, the Mes/A or a midline caster, a backline monk. His
  example: in a three on three, a damage dealer leaving makes it three on two with a kill to make for the other side;
- cut by the lower backline monk's energy band of the team a body down (12 or under; 13 to 28; 29 to 38; 39 or
  over; pool 62, R-1075);
- cut by whether the other team's runner was out in the same seconds (seven on seven).
His prediction: the other team kills more while the runner is away. Report the size.

**C1b. The stay (R-1087).** Definition, fixed now: a team ahead on the tally (R-408), with eight alive, its flag at
home and a player who could run it (R-1014's three tests: someone to run, a flag to run, time), sends nobody, and
all its living players are at the main fight. The stay runs from the first such second after its cap to the first
of: a runner of its own sets off; the tally is level or behind; a boost lands; a death on its side. No smallest
lead and no smallest length: store both and show their spread.
- Count first: stays a match, by length (under 20 s, 20 to 40, 40 to 60, over 60) and by the lead at the start (in
  tenths of a flag). If stays of 40 s or more come to fewer than one in three matches, stop and hand that in: the
  definition is then wrong, not the game (the old 1.5-flag stop found 25 in 1,007).
- For each stay: the lead at start and end (the flag advantage spent); the seconds at eight against seven, and the
  seconds the other team also kept eight; kills made and deaths taken; their lower monk's band at start and end;
  how it ended; whether the other team ran seven on eight or gave up the boost; the same team's stay before it in
  that match, and the seconds between.
- Against what: the same team in the same match in eight on eight seconds outside a stay; and teams as far ahead
  that ran again within 10 s (R-1057), fight held alike.
- Kept apart: "sent nobody because nobody could" (dead, held in, no flag). It is not a stay. Count it beside.
- His three commentary games: list every stay found in their first ten minutes with time and link. None of his 79
  calls can test a stay (they end too early); say what the list shows all the same.

## Builder C2: the rate behind the levels, and his three answers

**C2a. The kills a minute by the terms, cut by the cause of the numbers.** At the main fight, for each side each
second: its damage and their monks in halves (R-1074; a weapon character carrying out, R-1064), its attackers and
their bodies (R-1086: attackers are bodies less weapon characters carrying), the player difference (its attackers
less their bodies), their lower monk's band, and **why the numbers are what they are**: nobody away; their runner
away; our runner away; one of theirs dead; one of ours dead; more than one of these. Round 4's state stores why each
player is away. A player advantage from a kill is a team already winning (R-557, wrong turn 33); the advantage he
means comes from a run. So the kills a minute are given for each cause apart, with the matches and the range from
drawing whole matches again.
- The table: damage less their monks (-1 or under, 0, 0.5, 1, 1.5, 2, 2.5 or over) by their monks (1, 2, 3 or more)
  by the player difference (-1 or under, 0, +1 or over), then by the band, then by the cause. Cells under 30 matches
  marked too few.
- His examples as rows of their own, each with its rate: two damage on one monk at even numbers; the same a player
  up; three damage on two monks a player up; four damage on three monks at even numbers and a player up; five on
  three at even numbers and a player up; 1.5 more on both sides; six damage and two monks against five and three.
- Say whether T2's two levels (two more, 0.38 to 0.52; one more, 0.12 to 0.18) still stand once the cause is held.

**C2b. A weapon character carrying inside a fight, for defence (R-1086, his working view).** A team's own deaths a
minute in the seconds a weapon character of its own carries the flag inside its fight, against the same team in the
same match on the same bodies and monks with nobody carrying, and against the seconds it is truly a body down. He
predicts it sits with the first. And for offence: three against two with a weapon carrier among the three should
kill like two against two.

**C2c. The hybrid Ritualist as half a monk, by the size of the fight (R-1088, his working view).** T2c's cells cut
again by the damage the attackers bring and by the players in the fight (four or fewer a side; five or six; seven or
eight): our kills a minute with their hybrid there against without. The whole pool, every cell shown, so the line
for "a small fight" can be read from the cells and put to him; do not pick it. Against a hexway (two Necromancers,
C30's kind) at the main fight: likely too few; say so if it is.

**C2d. The pool at 62 where a monk's own high read 57 (R-1075).** The backline-monk seconds whose band changes
between a pool of 62 and the monk's own single high where read. A count only.

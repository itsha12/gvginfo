# Denning's hypotheses H2c, H41 and H42, tested on their direct results

## What is true today

- **H2c, H2 with a kill attempt told by the damage itself: holds.**
  - On the 400+ spikes alone (the same damage on any target), a target on death penalty dies more often, by more than H2 found: +10.5 points
    at -1 to -15, +14.5 at -16 to -30 and +23.9 below -30, against H2's +7.1, +11.3 and +18.6.
  - So the death-penalty effect does not come from the burst rule, which a lower health ceiling meets more easily.
- **H41, the ratio of damage dealers to backline monks: holds at the main fight; leans at the split; holds when their monks are drawn to our
  split.**
  - At the main fight, a side kills when its own ratio is met, whatever the other side's. At eight against eight it gets 0.14 to 0.19 kills in
    20 s when its ratio is met, and 0.05 to 0.06 when it is not.
  - Whether the other side's ratio is met decides our losses.
  - "Both meet" is the ordinary fight. "Neither meets" is a fight with almost no deaths.
  - The engine already reads this (`common.can_kill`; R-457, R-462). This is its first test.
- **H42, a res on the monk who carries Aegis, with H11's two halves.**
  - **The reason holds where it applies.** An Aegis already on the player resing at the start of the cast: the res gets off 27 points more often.
  - **An Aegis covers about one res cast in ten.** So the res cast on the Aegis monk shows no difference against the other backline monk
    (41% against 43% finished). Per death it leans: 47% against 52% resed, with a res ready.
  - **A res on either backline monk gets off 4 to 6 points less often than on another player: holds.**
  - The other team's ready interrupts in reach of the player resing are given as a count.

## How these were measured

Read only, on stored batch 18 data: the 1,007 counted matches; batch 18's plays file; and main's engine code (at 5c0febc9). Nothing was
fitted and nothing was run on GitHub. The rows are those of `docs/fable/TEST-QUEUE.md` section 2 (rows 2, 3 and 6). The definitions were
set by Opus Builder C18 and approved by Fable Analysis 17 before any result was read. The measuring was by Opus Builder C18 (R-1039); the
verdicts are Fable Analysis 17's. Each hypothesis is set out in paraphrase.

Scripts and raw outputs are kept beside the session notes (`hypotheses-kit/`, files `c18_*`), not in the repository. They list ten random
cases a side, each with its link and time.

Common rules as in `hypotheses-1.md`:
- Every figure gives its cases.
- Ranges are 90%, from drawing whole matches again.
- The no-information check shuffles the label inside the cells held alike.
- Cases with under 90 s of the match left are kept apart. That also sets apart resigns and the 28:00 end.
- Cut points are Claude's, fixed before reading.
- A verdict is a reading of the data, not advice.

## H2c. H2 with a kill attempt told by the damage itself

**The hypothesis.** H2 (`hypotheses-1.md`): a spike on a target on death penalty kills more often. The doubt: the engine tells a kill
attempt partly by the share of health gone. A burst on a hurt player counts when it takes two thirds of his health, and a player on death
penalty reaches that on less damage. So H2 is run again with attempts told by the damage itself.

**Verdict: holds,** more strongly on the same damage than in H2's mixed pool.

**Count.** H2's own attempt table (31,667 attempts, `execution.attempts`). The engine's attempts are of two kinds (`forensics.spikes`):
- a **spike**: 400 or more on one player inside 3 s. This is the same damage whatever his ceiling. There are 10,282, in 893 matches;
- a **burst on a hurt player**: 200 to 399, and two thirds or more of his health as it began. There are 21,385.

Held alike as in H2: the attacker's fight state in thirds, the numbers at the main fight, a backline monk target, his team's backline monks
alive, the minute in fives. The 400+ run also holds the damage band (400 to 599, 600 to 799, 800+).

Kill share less the share at 0 death penalty, everything held (points, 90%):

| target's death penalty | H2 as filed (all) | 400+ spikes only | bursts on a hurt player only | all, damage band held too |
|---|---|---|---|---|
| boosted | +0.4 (-1.3 to +1.9) | -1.9 (-5.2 to +0.9) [1,834] | +1.6 (-0.3 to +3.4) | |
| -1 to -15 | +7.1 (+5.8 to +8.3) | **+10.5 (+7.8 to +13.4)** [1,958] | +6.2 (+4.7 to +7.7) | +7.1 (+5.6 to +8.4) |
| -16 to -30 | +11.3 (+9.3 to +13.1) | **+14.5 (+10.3 to +18.8)** [638] | +11.1 (+8.5 to +13.2) | +11.7 (+9.6 to +13.5) |
| below -30 | +18.6 (+15.8 to +21.9) | **+23.9 (+18.4 to +29.9)** [230] | +18.5 (+15.2 to +21.5) | +19.2 (+16.2 to +22.4) |

- **No information**, 400+ run: ±2 at -1 to -15, ±4 at -16 to -30, ±6 below -30.
- **Raw kill share, 400+ spikes:** boosted 21.6%; 0, 31.8%; -1 to -15, 45.8%; -16 to -30, 50.5%; below -30, 62.6%.
- **Inside one match**, 400+ spikes only: the same attacking team, two targets in different bands within 3 minutes, 10,834 pairs. The target
  on the heavier death penalty was the one that died in 59.7% of split pairs (55.6 to 63.2). No information: 47.4 to 51.8.
- **By damage band:** 400 to 599 carries nearly all of it: +10.4, +14.9, +23.6. 600 to 799 (673 attempts) and 800+ (47) are too few to read
  on their own.
- **The boost:** no difference once everything is held, as in H2.

**Not checked.** A target who dies fast may die before 400 lands, so some kills of low-ceiling targets fall out of the 400+ pool. That works
against the hypothesis, not for it.

## H41. The ratio of damage dealers to backline monks: who is expected to kill

**The hypothesis.** The damage dealers on one side against the backline monks on the other decide which group gets the kill, at the main
fight and at a split. A team whose main fight has the better ratio, because the other team's monks are drawn to its split, kills.

**Verdict.**
- At the main fight: holds. A side kills when its own ratio is met; the other side's ratio decides its losses.
- At a split: leans.
- With their monks drawn to our split: holds.

The engine already reads this ratio (`common.can_kill`, the play "the main fight can kill"; R-457, R-462). This is its first test.

**Count.**
- **A damage dealer** is every player who is not a backline monk (R-457: a smite monk and a Ritualist healer count as damage). A backline monk
  is told by his bar (`common.monk_kind`, R-698).
  - The size of that choice: 1,150 of 2,014 team-games (57%) field a smite monk (497) or a Ritualist of any build (720). Counted as not
    damage (as R-1036 does for H1), their cells would move.
- **The ratio is his** (R-457): 2 or more damage against 1 monk, 4 or more against 2, 5 or more against 3, any against none.
- **The job** (R-457 with R-462): a side has it when it meets its ratio and the other does not, or when it faces no backline monk. Four cells:
  ours, theirs, both meet, neither meets.
- **The main fight with no split:**
  - Sampled every 10 s from 1:00 where both main groups (`Moments.MAIN`) are 3 or more, they traded hits in the 10 s before, no split phase of
    the engine covers the second, and 90 s or more are left.
  - That gives 28,284 samples (56,568 team rows) in 920 matches. Set apart: a split out (26,154), no hits traded (10,861), under 90 s left
    (8,767), a main group under 3 (2,091).
  - The outcome is kills of the other main group's players (those in it at the sample) in the next 20 s. A kill can sit in two samples 10 s
    apart; ranges are drawn by whole matches.
- **Splits:**
  - The engine's split phases, one row a phase (batch 18's split plays, the defender's row; push teams left out): 8,060 phases with 90 s or
    more left. The median phase is 33 s.
  - The counts at the split are the engine's own (`jobs.py`: the split's damage and monks, the defence's damage and monks). The main fight's
    counts are those at the phase's middle, with the split and its defenders taken out.

**The main fight, at the same numbers alive** (kills in 20 s, mean [team rows]):

| alive, us v them | ours | both meet | neither meets | theirs |
|---|---|---|---|---|
| 8 v 8 | 0.14 [5,319] | 0.19 [21,260] | 0.05 [5,936] | 0.06 [5,319] |
| 8 v 7 | 0.34 [2,530] | 0.49 [1,904] | 0.09 [1,114] | 0.14 [221] |
| 7 v 8 | 0.03 [221] | 0.08 [1,904] | 0.02 [1,114] | 0.02 [2,530] |
| 8 v 6 | 0.52 [1,115] | 0.72 [411] | 0.12 [369] | 0.28 [32] |
| 8 v 5 | 0.62 [732] | 0.68 [84] | 0.08 [133] | 0.38 [24] |
| 7 v 7 | 0.05 [22] | 0.30 [166] | 0.09 [78] | 0.09 [22] |

- **Raw, kills and own losses in 20 s:**
  - ours: 0.285 and 0.043;
  - both meet: 0.213 and 0.213;
  - neither meets: 0.054 and 0.054;
  - theirs: 0.043 and 0.285.
- **At eight against eight, by build:**
  - 5 damage against 3 monks on both sides: 0.17 [11,126];
  - 4 damage against 3 monks, the other side 5 against our 3: 0.06 [2,895];
  - 6 against 2 on both sides: 0.35 [540].

| claimed | result | held alike | no information | verdict |
|---|---|---|---|---|
| the side with the job kills | kills in 20 s, "ours" less "neither meets" | +0.175 (+0.151 to +0.197) [10,297]; numbers alive, minute and fight state held | ±0.025 | holds |
| (both sides meet) | the same, "both meet" less "neither meets" | +0.147 (+0.134 to +0.159) | ±0.011 | kills as much, loses as much |
| (the other side has the job) | "theirs" less "neither meets" | +0.016 (+0.010 to +0.021) | ±0.007 | almost nothing |

- With only the numbers alive held: +0.209 (+0.186 to +0.230). Holding the fight state takes about a sixth off the gap. The fight state comes
  from the deaths model, which already sees the players.
- **Inside one match:** the same team's samples 30 s to 3 minutes apart, one with the job and one where neither meets (29,709 pairs). The
  sample with the job had more kills in 4,135 pairs, the other in 1,357: a share of 75.3%.

**At a split** (per phase, by the job of the split's damage against the defending monks):

| job (the split's side) | phases (matches) | defenders killed | split players killed | pit NPCs lost | other NPCs lost | a kill by the split |
|---|---|---|---|---|---|---|
| ours | 829 (335) | 0.23 | 0.14 | 0.39 | 0.32 | 17.0% |
| both meet | 3,745 (717) | 0.09 | 0.16 | 0.23 | 0.28 | 6.3% |
| neither meets | 392 (207) | 0.17 | 0.23 | 0.24 | 0.29 | 11.5% |
| theirs | 3,094 (620) | 0.07 | 0.30 | 0.11 | 0.16 | 5.2% |

- **By size, a few cells** (defenders killed, then split players killed):
  - 3 damage against 2 monks: 0.17 and 0.38 [481];
  - 3 against 1: 0.24 and 0.36 [620];
  - 4 against 2: 0.33 and 0.46 [97].
- **Held alike** (phase length under 20, 20 to 45, 45+ s; split size; defence size), defenders killed, "ours" less "neither meets": +0.09
  (-0.03 to +0.19) [478]. No information: ±0.11. **Leans.**

**Their monks drawn to our split** (the defence put more backline monks on the split than the split brought): 2,564 phases in 608 matches,
2.5 a match. The main fight's outcome is the deaths away from the split. This is a stand-in for the main fight, and it includes any runner.

| our main fight | phases | their side dead away from the split, a minute | ours | one of theirs dead there |
|---|---|---|---|---|
| ours (the job) | 817 | 0.44 | 0.34 | 18.2% |
| both meet | 502 | 0.29 | 0.67 | 23.7% |
| neither meets | 881 | 0.15 | 0.28 | 6.8% |
| theirs | 364 | 0.09 | 1.09 | 7.7% |

- **Held** (phase length): with the job, one of theirs dies away from the split 8.9 points more often (+6.1 to +11.6) [817]. No information:
  ±2.2. **Holds.**
- **Not drawn, with the job:** 526 phases, 0.46 a minute against 0.25. The kill rate is the same whether their monks were drawn or not: it is
  the ratio that counts, not why it arose.

**Not checked.**
- At equal numbers alive the ratio is the build. At unequal numbers it is who is dead. Seven against seven, cut by who is dead, is too few
  (22 to 166 rows a cell).
- Teams chose their builds and where their monks went. The ratio is also a sign of who is already winning. Holding the numbers alive and the
  fight state takes some of that out, not all.
- Ritualists are counted by profession, not only healers. The count by phase under R-1036's counting was not run.

## H42. A res on the monk who carries Aegis (with H11)

**The hypothesis.** A prot monk is harder to res than another monk, because no Aegis covers the res: the Aegis is on the dead man's bar.
H11's two halves come with it: a res gets off more often with an Aegis on the player resing, and against fewer ready interrupts of the other
team.

**Verdict.**
- The reason holds where it applies: an Aegis already on the player resing is worth about 27 points.
- An Aegis covers about one res cast in ten. So the res cast on the Aegis monk is no difference against the other backline monk (41% against
  43%), and per death it leans (47% against 52% resed with a res ready).
- A res on either backline monk against another player: holds (4 to 6 points).

**Count.**
- **The dead player**, three groups from the bars:
  - the backline monk carrying Aegis;
  - another backline monk on a team with an Aegis carrier;
  - any other player.
  - Two groups are kept apart: a backline monk on a team with no Aegis, and Aegis on a non-monk.
- **The prot rule by bar is not the Aegis carrier.** 1,668 backline monks carry Aegis, and all but one are prot by bar (more Protection than
  Healing Prayers skills). But 1,904 monks are prot by bar and carry no Aegis. Teams: 1,587 have one Aegis carrier, a backline monk; 335 have
  no Aegis; 46 have it on a non-monk only; 46 have two carriers.
- **A res cast** is every cast of a resurrection skill a team-mate began on him while he lay dead (`Forensics.casts`). Resed = brought back by
  one before the base res (`execution.death_after`, its kind for a resurrection skill).
- **The pool:** deaths with 90 s or more left and 20 s or more to the base res. That gives 8,970 deaths in 981 matches, with 7,381 res casts.
  Set apart: under 90 s left (5,832), under 20 s to the base res (2,016), not recorded (58).
- **Held alike:**
  - enemies within cast range of the player resing at the start: 0 to 2, 3 to 5, 6+;
  - their players in that range with an interrupt ready (on demand, off recharge, hands free): 0, 1, 2, 3+.
- **R-707:** 40 res casts at random against the raw cast events (start, finish, interrupt, stop). All 40 agree.

**The res cast, by who lay dead** (% of casts):

| dead player | casts (matches) | finished (90%) | interrupted | cancelled | player resing died in the cast | knocked down in it |
|---|---|---|---|---|---|---|
| the Aegis monk | 596 (220) | 41.1 (37.9 to 44.6) | 29.9 | 29.0 | 0.8 | 3.4 |
| the other backline monk | 1,657 (488) | 43.0 (41.1 to 45.0) | 28.2 | 28.8 | 1.0 | 2.4 |
| any other player | 4,843 (821) | 47.4 (45.1 to 49.6) | 26.7 | 25.8 | 0.5 | 2.3 |
| backline monk, no Aegis on the team | 249 (93) | 49.0 | 30.1 | 20.9 | 0.8 | 3.2 |

- **Cancelled** is the caster's own: a fake cast, or giving up. "Hit while Dazed" is nil: the res signets are not spells.
- **Of casts not cancelled, finished:** the Aegis monk 57.9%, the other monk 60.4%, any other player 64.0%.

| claimed | result | held alike | no information | verdict |
|---|---|---|---|---|
| a res on the Aegis monk gets off less often than on the other monk | finished | -1.6 (-4.6 to +2.3) [596] | ±3.2 | no difference |
| a res on a backline monk gets off less often than on another player | finished, the Aegis monk less another player | -6.1 (-10.3 to -2.3) | ±3.3 | holds |
| (the other monk less another player) | finished | -4.3 (-7.5 to -0.9) [1,657] | ±2.3 | holds |
| an Aegis on the player resing gets the res off (H11, first half) | finished, an Aegis already up at the cast's start less none; who lay dead held too | +26.8 (+21.8 to +31.8) [308] | -5.2 to +4.8 | holds |
| a team-mate carrying Aegis is enough | finished, a living carrier at the start less none | -2.8 (-9.8 to +1.2) | -4.9 to +4.4 | no difference |

- **How often an Aegis is there.** When the Aegis monk is the one dead, an Aegis lands on the player resing in 2 of 596 casts. With him alive:
  162 of 1,657 casts on the other monk (10%), and 589 of 4,843 on other players (12%).
  - So losing him costs a res about 3 points (a tenth of 27). The -1.6 measured agrees with that.
- **An Aegis landed during the cast but not up at its start:** 82.0% finished [445]. It leans on the cast lasting long enough for an Aegis to
  land, so it is not used.
- **Per death, with a res ready at the death:**

| dead player | resed before the base res | seconds to the res, median | down, median | down over 30 s |
|---|---|---|---|---|
| the Aegis monk | 47.1% (43.2 to 50.6) [486] | 7.2 | 26.7 s | 44.7% |
| the other backline monk | 51.8% (49.4 to 54.3) [1,325] | 8.2 | 26.5 s | 45.9% |
| any other player | 44.8% (43.4 to 46.2) [4,850] | 10.1 | 34.7 s | 55.3% |

  With no res ready: 12.9%, 9.9% and 8.0% resed; down 37, 40 and 51 s median.
- **H11's second half, as a count.** Finished by the other team's ready interrupts in reach of the player resing (0 / 1 / 2 ready):
  - the Aegis monk: 55%, 39%, 26%;
  - the other monk: 62%, 37%, 30%;
  - any other player: 63%, 44%, 35%.
  - By enemies near (0 to 2, 3 to 5, 6+): 62%, 45%, 41%.
- **The res skills:** Death Pact Signet 3,723; Flesh of My Flesh 1,599; Resurrection Signet 1,240; Resurrect 519; Signet of Return 294.

**Not checked.**
- An Aegis is thrown when the prot sees the cast and is free. Whether that goes with the state of the fight was not measured here. Denning: it is execution; a good team waits for the Aegis even when losing (H46).
- The fight state is not held here; the attackers near and the ready interrupts are.
- Interrupts are counted within cast range of the player resing, so bow interrupts from further out are missed.

## The three together

| | verdict | the direct result that tells it |
|---|---|---|
| H2c H2 told by the damage itself | holds | 400+ spikes: +10.5 / +14.5 / +23.9 points by death penalty band, fight held |
| H41 the ratio, main fight | holds: a side kills when its own ratio is met | +0.175 kills in 20 s against "neither meets", fight held; 75% inside one match |
| H41 the ratio, at a split | leans | defenders killed 0.23 with the job against 0.09 to 0.17; held +0.09, range crosses 0 |
| H41 their monks drawn to our split | holds | one of theirs dead away from the split +8.9 points with the job |
| H42 a res on the Aegis monk | no difference per cast; leans per death | finished 41% against 43%; resed 47% against 52% |
| H42 a res on a backline monk against another player | holds | -4 to -6 points finished |
| H42 an Aegis on the player resing (H11) | holds where it applies | +27 points; it covers about one res cast in ten |

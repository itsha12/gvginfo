# Draft: the register's review, three parts (R-870; Opus, 2026-11-29)

For Fable's check; nothing is in place. No ruling is renumbered and no line of the register has its words changed.
Read against main's `docs/RULINGS.md` and `docs/DEFINITIONS.md` at f07d4f7, and the branch `bundle-4` at cd0fbc4 (its
engine as at 0ed4b7f) for *As built*. Where the branch has nothing under a ruling's number, the draft says so; Opus has
not judged whether the reading is missing or only uncited.

## 1. The twenty definitions not yet under their topic

Each is drafted in the page's own form: the definition with its ruling, then *As built* from the notes and the branch's
code. The topic named first is where it would go in `docs/DEFINITIONS.md`. Once placed, the line in "The rulings no other
page cites" for these twenty comes off.

### Flags
- **What a boost is worth** (R-333). A flag decision accounts for what the enemy's boost is worth: a fully boosted enemy
  with no death penalty gains little from a boost, so the flag matters much less against it; the more death penalty
  the enemy carries, the worse its boost is for the other team. *As built* (`Moments.boost_worth`): a boost adds 10
  morale to each player up to +10; the record gives the morale it would add over the eight players, the gain in
  maximum health as a share of what they have now, and how many carry death penalty.
- **Resurrection Signets** (R-346) count very little in what a boost is worth and are not measured. Whether one is used
  now or kept is not added to the engine (R-875). *As built:* nothing.
- **The flag scenario** is read from where each flag carrier is as well as from who holds the stand now: both, not one
  in place of the other (R-336). *As built:* nothing on the branch cites R-336; the scenarios of the flag family read
  the stand and the carriers (notes, section 22). Fable to say whether that is this ruling as built.
- **A double run by a player already home** (R-343): a player who is already home (back from a split, defending,
  resurrected) and takes the next flag is a double run (a half run), the same as a player sent back for it; a hand-off
  and a double run are told apart by what the players go on to do (R-340). *As built:* the player back toward the
  spawn at the capture who takes the next flag within 30 s (`DOUBLE_NEXT_S`); where the next runner came from is said
  in the story (`story.py`). A player merely at home who runs a flag minutes later was not double running.
- **A flag held on a weapon character** (R-344) is a disadvantage in the fight, but not a full player down: about 80%
  of a player. His expectation, which the data is to size. *As built:* nothing found on the branch under R-344 or as
  a "weapon character" input.
- **On time** (R-348): an answer that arrives within about the time a player without a speed boost takes to run 1 to
  1.5 cast ranges; 30 s behind is late. *As built:* `ON_TIME_S`, 1.5 cast ranges (1,250) at 270 a second, 7 s;
  `LATE_S` 30 s; between the two the seconds are stated.
- **A back cap** (R-366): a cap with no enemy at the stand while the enemy's main team stands on the capper's ground.
  *As built* (`Moments.flags_record`): at the capture no enemy player within 1,600 of the capper (`FIGHT_LINK`), and
  three or more of the enemy's main team deep on the capper's own ground.

### Counting players: pressure and the stand-off
- **Under pressure** (R-349, R-352, R-353): a team taking deaths, low on team health or low on monk energy is under
  pressure, and it retreats; position is the result of pressure, not its measure. Low team health starts under 85%,
  to be adjusted if needed. *As built* (`story.py`): team health under 85% (`PRESSURE_HP`) or a death in the last 30 s
  (`PRESSURE_DEATH_S`), said of a group of three or more (`PRESSURE_MIN`); monk energy is not read in it (R-353).
  [Fable: R-353's "energy is not in the replays" predates the energy readings of R-664 on; whether pressure should
  now read it is a question, not a change.]
- **A true stand-off** (R-413, with R-405 and R-411): the two main teams, five or more alive in each and within 4,000
  of each other, trading no more than 0.4 hits a player in any 10 s, for 35 s. *As built:* `STANDOFF_S`,
  `STANDOFF_HITS`, `STANDOFF_MIN`, `STANDOFF_R`. Numbers that lie wholly in a stand-off are no numbers advantage
  (this page, "Counting players").
- **A stand-off on a split** (R-415): only where the split is fairly still and the two groups stand apart; a split
  running to collapse through mid is not one. *As built* (Claude's thresholds, on his NwAy v SKT note): two groups of
  two or more (`STANDOFF_SPLIT_MIN`), at least one not its team's main team, 1,200 to 4,000 apart (`STANDOFF_NEAR`,
  `STANDOFF_R`), each within 1,000 of where it stood at the start (`STANDOFF_STILL`), no more than 0.4 hits a player
  in any 10 s and no NPC hit, for 25 s or longer (`STANDOFF_SPLIT_S`). Two split groups standing off are a threat the
  defenders answer (R-421).

### Splits
- **A lone player on the enemy's ground** (R-367, replaced by R-381): he is splitting when he is on the enemy's side of
  the stand, away from his main team, for 15 s or more, and either hits NPCs or trades damage with a defender.
  *As built* (`moments.py`, `solo`): "split" when busy so, else "other". [R-367 is a parking ruling; R-381 stands.]

### A pinned team
- **A pinned or desperate team** (R-337) is its own scenario, told by death penalty, the team's position and the
  enemy's. *As built* (`jobs.py`, Claude's draft): a main team in its own base or pit while the enemy's main team
  stands on its ground for 20 s or longer (`PINNED_S`). Death penalty is not part of it. [Fable: say whether that is
  this ruling as built or a reading short of it.]

### The Lord push (the play for 28:00)
- **NPCs taken, for the play for 28 or the Lord** (R-332, with R-281): only pit NPCs count, not footmen; the question
  starts at about 12:00. *As built:* `decisions.py` (`MID` 720 s; pit NPCs only). [Fable: `decisions.py` is cited
  nowhere in the notes; say whether the new engine's Lord play reads it.]

### Halls (a new topic, or under Flags; Fable's choice)
- **The footmen's reach** (R-326, of R-320): by hall, the distance covering 75% of footman hits on players. *As built*
  (`hallmap.py`): `REACH_PCT` 0.75; a hall with fewer than 30 hits takes the pooled reach of all halls
  (`REACH_MIN_HITS`); kept in `data/benchmarks/footmen_reach.json`.
- **Warrior's Isle** (R-328) needs no drawn flag stand point: the stand the replays show is used. The bases on
  Corrupted Isle and Uncharted Isle stay as drawn. *As built:* nothing cites R-328.
- **Map objects and minions** (R-361): inverted position, map objects (vine seed, bridges) and minions are not read
  yet. Since then: the first-minute errands on a hall with an object are decisions (R-878); the vine seed can be read
  from the first crossing of the vine bridge, not built (notes, section 39); the flag's way on Druid's Isle is
  execution (R-882). [Fable: whether R-361 is now amended by R-878 is yours to mark.]

### Data
- **gvg.report's packet window** (R-347) is a viewing setting and is ignored, on the footing that the replays hold
  every event. *As built:* nothing (nothing to build).
- **The NPC damage table** (R-659, of R-433) passes for now; it is read again once degen on NPCs is estimated (R-657,
  replaced by R-661). *As built* (`npcpower.py`): damage a second by rough class of bar on footmen, archers,
  knights, the Bodyguard and the Lord, and the damage to kill one; degen in the damage (R-649, R-661); the Lord's
  figure a rate for comparing bars, Lord damage totals being gvg.report's (R-632). Benchmark
  `data/benchmarks/npc_damage.json`.

## 2. The register's heading over R-779 to R-862, split by session

Today one heading, "Rulings of 2026-11-27, midday (his answers to the six questions of stage 4)", stands over 84
rulings, R-779 to R-862, given from 2026-11-27 midday to 2026-11-29. Proposed, from each ruling's own date (headings
only; no line moves):

| Rulings | Heading |
|---|---|
| R-779 to R-783 | Rulings of 2026-11-27, midday (his answers to the six questions of stage 4) (as now) |
| R-784 to R-804 | Rulings of 2026-11-27, afternoon (what a missed prot would have stopped, the prot rules, taken in time, too late, stage 5's readings; R-799 and R-800 given in an Opus chat) |
| R-805 to R-810 | Rulings of 2026-11-27, evening (after the full run at f2b8796: spikes and bursts, kiting withdrawn, the match report's readings) |
| R-811 to R-821 | Rulings of 2026-11-27, night (his marks of Men v Crew) |
| R-822 to R-830 | Rulings of 2026-11-28 (his marks of RACK v hdm and Men v NwAy) |
| R-831 to R-842 | Rulings of 2026-11-28, morning to afternoon (after the full run at 90223ed: blocks, strips that matter, the spike thrown, Aegis, Shadow Shroud) |
| R-843 to R-846 | Rulings of 2026-11-28 (given in an Opus chat: no blind tests, step 3 dropped, the query tool, the match report) |
| R-847 to R-855 | Rulings of 2026-11-28, later (balling, Shadow Shroud by name, let through, marking done, the cards written again, the close) |
| R-856 to R-858 | Rulings of 2026-11-28, evening and night (after the bundled change: the trial and its prices) |
| R-859 to R-862 | Rulings of 2026-11-29, early (after the first trial: one more bundled change, his word on Claude's readings, the two reading changes) |

The cut points are by date and the subject of each block; the words in brackets are Opus's, for Fable to put right.

## 3. "Amended by": does `docs/DEFINITIONS.md` cite the amending ruling?

A script read every "amended by R-n" in the register (26 rulings) against the rulings `docs/DEFINITIONS.md` cites
(ranges such as "R-701 to R-784" counted in full).

- **Cited, with an amending ruling not cited (4):**
  - R-467 (hdm v hook as the first measure) amended by R-497 (the engine's confidence, and the queue).
  - R-473 and R-475 (round 3; the 80% pass mark) amended by R-496 (no pass mark).
  - R-490 (how the marked games are used) amended by R-491 (a fresh start), R-494 (what each grade is for) and R-495
    (the two-games rule kept for Visible, Weak and No decision).
  All four are rulings on process, not definitions. Opus's reading: where the page cites the amended ruling, add the
  amending one beside it, or take the process rulings off the page to "where each stands". Fable's choice.
- **Amended, and not cited on the page at all (10):** R-303, R-437, R-450, R-612, R-800, R-823, R-835, R-836, R-837,
  R-838. Five are definitions of execution: R-823 (Deep Wound left on him; amended by R-860), R-835 (a strip that
  matters; R-839), R-836 (pressure on their monks; R-850), R-837 (Aegis from the spike thrown; R-861), R-838 (Shadow
  Shroud; R-849). The page's execution section cites R-701 to R-784; these belong there, with their amendments, or in
  `docs/EXECUTION.md` with a line here saying so. R-612 (heavy damage for the danger spot; amended by R-615) is a
  definition of the base res. The others are process (R-303, R-437, R-450, R-800).

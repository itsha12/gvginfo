# Actions the win model does not price yet (the reverse of the price review)

Background lane (Opus), 2 December 2026. Read-only: no engine file changed, no workflow run. Denning's question: "are there actions
that aren't associated with a win percentage yet?" The price review started from the win model's inputs; this starts from everything
the stored replays record and asks which of it the win model leaves out, and whether that matters.

## How it was tested
- Matches: the 1,012 counted matches (`common.replay_ids()`: taken in by a Train batch, from 6 September, no henchman games, no
  tests-only games); 1,009 have the win model's chance series and a winner. Prices: the win model's held-out chance every 5 s and the
  stand-in's beside it (run 46674645824, branch `winmodel-series`), to 28:00.
- For every action, the reading 5 to 10 s after it (so the price has already seen what the action did directly, such as a death)
  is set against **like readings without it**: the same stage of the match (0-5, 5-10, 10-18, 18-24, 24-28 min), the same price band
  (by tens), fight or no fight (both teams dealing 1,500+ damage to players in the last 20 s), and the same strength band at the start
  (start chance under 35, 35 to 65, over 65).
- Two gaps, in points of the chance of winning:
  - **Won-gap**: how much more often the team won than the price said, against like readings. This is the "who wins" test. It
    mixes the action with the kind of team that does it: holding the start strength band fixed takes most of that out (a non-monk
    kill, which is priced, reads +0.4, inside nought: the control passes), but not all.
  - **Drift**: how far the price itself rises 30 to 60 s later (the mean of those readings less the price now), against like
    readings. A positive drift means the price is late: it learns the action's worth only once the consequences arrive.
- Frequent actions (interrupts, hexes) are read as **own minus enemy in the last 30 s**; standing states (health, hexes up) as own
  minus enemy now; "top fifth" = the readings where the team is furthest ahead on it, in fights, by stage. "Health lead" is read only
  where both teams have the same number alive, since total health also counts living players and the price has those.
- 90% ranges: matches drawn again 400 times. Scratch scripts outside the repository.
- Monks here are players whose first profession is Monk. Built as an input it would use `common.monk_kind` (by bar, R-698).

## The catalogue: what the stored data records and whether the win model prices it
Win model inputs (features.py, in use): match clock, strength, flag lead in seconds, stand, boost clock, players carrying a flag,
players alive, time down, players in the main group, morale (difference and total), players within one spike, knights, archers and
Bodyguard alive, Lord damage (with the clock), Lord health, Lord exposed, players in the enemy pit, the fight state (the deaths
model's expected deaths in the next 10 s), time to the base res, the builds' Lord damage per second and spike build, three map
distances, four fluxes, players on a split, footmen lost.

| Action or event | Recorded in | Priced? |
|---|---|---|
| A death | `dt`, death recaps | Yes: players alive, morale, time down, fight state |
| Which player died (a monk or not) | agents + `dt` | Only indirectly (the deaths model counts healers dead for 10 s ahead) |
| A res, and who cast it | `cs` of a res skill, tracks | Yes, as its result (alive, time down); the res skills a team has left: no |
| Interrupts landed (any; on a monk) | `interrupts` | No |
| Interrupt attempts dodged or missed | extras `attempts` | No |
| Knockdowns (any; on a monk) | `knockdowns`, track state `k` | No (the deaths model does not read knocked-down players) |
| Spike survived | `saves`, extras recaps | No |
| Hexes up, hexes on monks | `effects` | No |
| Hexes removed | `effects` (how it ended) | No |
| Enchantments up, enchantments stripped | `effects` | Prots on a player only, inside the deaths model; the rest no |
| Conditions up, conditions removed | `effects`, `co`/`cr` | No |
| Damage and healing output (last 20 s) | `dm`, `hl` | No (health is read only player by player inside the deaths model) |
| Team health (living players) | tracks | Only player by player inside the deaths model |
| Energy (monks' especially) | extras `energy` | No (the Reading session is building it, R-946) |
| Degen | extras `degen` | No: the extras hold totals per match, not a time series |
| What each prot did | extras `skills`, recaps | No: totals per match, and recaps around deaths and saves only |
| Flag pickups (a run begins) | `flags` | Yes: players carrying, flag lead |
| Enemy carrier killed (flag dropped) | `flags` | Yes: flag lead, carrying |
| Caps, the stand, boosts | `flagstand_captures` | Yes (141 caps with no player are dropped: price review, item 6) |
| Flag returns | extras `flag_objects` | Only through the flag lead |
| Knights, archers, Bodyguard killed | `dt` of NPCs | Yes, as counts alive |
| Footmen killed | `dt` of NPCs | Yes: footmen lost |
| Lord damage, Lord health | extras `lord` | Yes |
| Splits, main group, pit pressure | tracks | Yes |
| A fight in a base; a split in a base | tracks | No (the Reading session's candidate 5 and R-946's list) |
| Health shrine | `health_shrine_events` | Not recorded in any counted match |

## The test: actions not priced, or priced only indirectly (the win model, 1,009 matches)
Ranked by how clearly the won-gap stands clear of nought. "How often" is per team per match (hexes count each hex put on).

| Rank | Action | How often | Priced? | Won-gap beyond the win model | 90% range | Drift 30-60 s | Matches | A match moment | Cost to add as an input |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Health lead in a fight, same numbers alive (top fifth) | state | Indirectly | +4.6 | +2.9 to +6.3 | +1.0 (+0.8 to +1.3) | 982 | hdm v Men, Men at 3:00, 51% then 64% a minute on; Men won. https://gvg.report/report/0f1fd794-46cd-5fb1-a661-a7ec5f1cbadd#map | Low: tracks hold every player's health; one column, a rebuild of the tables |
| 2 | Hexes on the enemy monks, last 30 s (top fifth) | 41.5 hexes | No | +3.5 | +0.7 to +6.4 | +0.4 (+0.2 to +0.7) | 895 | MBP v Crew, MBP's hexes on Crew's monks at 14:10, 42% then 57%; MBP won. https://gvg.report/report/b2611ae9-afb9-5829-a97a-a9b81a7afc56#map | Medium: gvg.report's `effects` field, to be checked against the raw record first (R-707) |
| 3 | Hexes up on the enemy, all players (top fifth; just short of clear) | state | No | +3.5 | -0.1 to +7.1 | +0.2 (-0.0 to +0.5) | 811 | hdm v Men, Men at 14:00, 59% then 67%; Men won. https://gvg.report/report/0f1fd794-46cd-5fb1-a661-a7ec5f1cbadd#map | As rank 2 (overlaps it: the two move together, 0.59) |
| 4 | Enchantments up, own minus enemy (top fifth) | state | Prots only | +2.6 | +0.2 to +5.0 | +0.2 (+0.0 to +0.4) | 953 | Men v HC, HC at 1:00, 45% then 48%; HC won. https://gvg.report/report/fab6db23-d17f-5f25-a3ad-21d104f56939#map | Medium: `effects`, R-707 check |
| 5 | Damage lead on players, last 20 s (top fifth) | state | Indirectly | +2.0 | +0.3 to +3.6 | +0.5 (+0.3 to +0.7) | 978 | Men v HC, HC at 2:40, 46% then 50%; HC won. https://gvg.report/report/fab6db23-d17f-5f25-a3ad-21d104f56939#map | Low: `dm` events; largely the same thing as rank 1 (0.63 together) |
| 6 | An enemy monk knocked down | 12.8 | No | +1.7 | +0.7 to +2.7 | +0.2 (+0.1 to +0.3) | 946 | hdm v Men, Men at 5:38, 61% then 74%; Men won. https://gvg.report/report/0f1fd794-46cd-5fb1-a661-a7ec5f1cbadd#map | Medium: `knockdowns`, R-707 check |
| 7 | An enemy monk killed (beyond any death) | 3.7 | Indirectly | +1.5 | +0.7 to +2.3 | -0.4 (-0.7 to -0.2) | 1,007 | MBP v Crew, MBP at 11:19, 60% then 73%; MBP won. https://gvg.report/report/b2611ae9-afb9-5829-a97a-a9b81a7afc56#map | Low: healers alive, own minus enemy, one column |
| 8 | An enemy monk interrupted | 14.3 | No | +1.1 | +0.2 to +2.1 | +0.1 (+0.0 to +0.2) | 1,001 | hdm v Men, Men at 5:30, 63% then 74%; Men won. https://gvg.report/report/0f1fd794-46cd-5fb1-a661-a7ec5f1cbadd#map | Medium: `interrupts`, R-707 check |
| - | Knockdowns, last 30 s (any player) | 27.2 | No | +1.4 | -1.2 to +3.8 | +0.4 (+0.2 to +0.7) | 821 | | No clear difference (the monk part is rank 6) |
| - | Interrupts, any player | 29.8 | No | -0.4 | -1.2 to +0.4 | +0.0 | 1,008 | | Nothing to add |
| - | Interrupt attempts dodged | 12.7 | No | +0.1 | -0.9 to +1.2 | +0.0 | 991 | | Nothing to add |
| - | Spike survived | 3.7 | No | +0.5 | -1.0 to +1.7 | +0.0 | 821 | | Nothing to add |
| - | Enchantments stripped | 46.3 | No | -0.4 | -1.0 to +0.3 | +0.0 | 1,006 | | Nothing to add |
| - | Hexes removed | 25.6 | No | -0.6 | -2.0 to +0.7 | +0.0 | 1,002 | | Nothing to add |
| - | Conditions up (top fifth) | state | No | +0.6 | -1.3 to +2.4 | +0.2 | 960 | | Nothing to add |
| - | Healing output, last 20 s (top fifth) | state | No | +0.3 | -1.3 to +1.9 | -0.2 | 971 | | Nothing to add |
| - | Players knocked down now (top fifth) | state | No | +0.8 | -0.3 to +1.8 | +0.1 | 892 | | Nothing to add |

## Priced inputs the test shows are priced too low or too high (for the Reading session's audit)
| Action | Won-gap | 90% range | Drift 30-60 s | Matches | Reading |
|---|---|---|---|---|---|
| Enemy archer killed | +2.0 | +1.3 to +2.7 | +0.7 (+0.5 to +1.0) | 985 | Priced too low: the price catches up a minute later. chic v Fun, Fun at 0:49, 62% then 77%: https://gvg.report/report/df28f03b-5b7f-54b2-a843-819b5ce27974#map |
| Enemy knight killed | +1.4 | +0.6 to +2.2 | +0.5 (+0.2 to +0.9) | 979 | Priced too low (R-968's question, at every minute). One v DMG, DMG at 13:56, 63% then 77%: https://gvg.report/report/00331085-84e0-5a8b-ac23-4077dac58c02#map |
| Enemy Bodyguard killed | +1.5 | +0.7 to +2.3 | -0.6 (-1.2 to -0.0) | 937 | Jumps too far at once, then the team still wins more than said: the jump comes at the wrong time |
| Footman killed | +0.9 | +0.0 to +2.0 | -0.3 (-0.5 to -0.0) | 755 | Near right |
| A res lands (for the team that ressed) | -1.9 | -2.9 to -0.8 | -0.7 (-1.0 to -0.4) | 925 | Priced too high: the price gives back too much once he is up (R-965; candidate 3, "usual time down", is the fix to test). One v ohno, ohno at 1:15, 64% then 49%; One won: https://gvg.report/report/1036f735-ead5-51d8-a1d5-51011f898559#map |
| Enemy carrier killed (flag dropped) | -0.0 | -0.8 to +0.9 | -0.2 (-0.4 to -0.1) | 987 | Right, a hair jumpy |
| A non-monk enemy killed | +0.4 | -0.4 to +1.2 | -0.5 (-0.6 to -0.3) | 1,009 | Right on the result, jumpy (the price review's lag check) |

## What it says, in GvG terms
1. **The win model does not see who is winning the fight on health.** With the same numbers alive, the team whose players stand on
   more health in a fight wins 4.6 points more often than the price says, and the price only catches up by a point a minute later.
   The fight state reads each player's chance to die in the next 10 s; a team grinding the other down without a kill yet is missed.
   Damage output (rank 5) is largely the same signal seen from the other side.
2. **Pressure on the monks is unpriced.** Hexes on the enemy monks, knocking them down, interrupting them and killing them each
   tell who wins beyond the price, while the same actions on other players (interrupts, knockdowns, strips, hex removal) do not.
   A monk's death is worth more than another player's (+1.5 beyond, when a non-monk death reads +0.4).
3. **Enchantments up** (prots, Spirit Bond, Life Sheath and the rest, plus maintained ones) tell a little beyond the price; the price
   sees a prot only on the player being read, inside the deaths model.
4. **What does not matter beyond the price:** conditions, healing output, strips, hex removal, interrupts in general, dodged
   interrupts, survived spikes, flag pickups, a carrier killed. The win model already has what these carry (or they carry nothing).
5. The priced pit NPCs are worth more than the price says (archers and knights: the price is a minute late), and a res is worth
   less (R-965). These belong to the Reading session's audit of the inputs, not to new inputs.

## What could not be measured, and why
- **Energy, a fight or a split in a base, the match clock, which NPC was lost by minute:** the Reading session's list (R-946);
  not repeated here.
- **Degen and what each prot did:** the extras hold per-match totals (and the recaps around deaths and saves), not a series in time:
  a by-the-second reading would have to be rebuilt from the `effects` intervals and gvg.report's degen model.
- **The res skills a team has left** (a res signet used is gone until the base res): not tested; it would need each player's res
  signet tracked by its use.
- **Health shrines:** not recorded in any counted match.
- **Cause against kind of team:** the won-gap cannot fully separate "doing this wins" from "teams that do this are better than
  their rating"; holding the start strength band fixed shrank every gap (the non-monk kill from +1.4 to +0.4), but it cannot
  take it all out. The drift is free of that (it is measured inside each match), and ranks 1, 2, 5 and 6 drift clear of nought.
- **Overlap:** the health lead and damage lead move together (0.63), hexes on monks and hexes overall (0.59); added together they
  would share the gain. Only a fit with each added (the candidate run's method) can say what each is worth on its own.

## For the Reading session (they build any input)
In order of the gap: a team health lead among living players (with numbers alive held); hexes on the enemy monks over the last
30 s; healers alive, own minus enemy; monks knocked down and interrupted over the last 30 s; enchantments up. Each fitted the way
of `model.VARIANTS` and judged on the held-out log loss at the same checkpoint as the five candidates. Those from gvg.report's
`effects`, `knockdowns` and `interrupts` fields are checked against the raw record on a sample of matches first (R-707).

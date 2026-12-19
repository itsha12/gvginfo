# GvG Info analysis engine: specification

This is the current state of the engine, not its history: the engine built on `bundle-4` and merged into main in one
piece (R-322, R-892), with the old decision kinds, the old node models and the causal map retired after the one rebuild
(R-893, R-894; one copy of their files on the branch `archive-old-engine`, R-865). Edits replace text; nothing is
appended with a date. History is in `docs/CHANGELOG.md`; Denning's definitions and decisions are in `docs/RULINGS.md` (cited here as R-nnn) and, by
topic, in `docs/DEFINITIONS.md`; how each reading is built and what it was tested against is in `docs/ENGINE_NOTES.md`;
every why of a kill or a death is in `docs/EXECUTION.md`; what to do next is in `docs/HANDOFF.md`. The generated
structural reference for the fitted models is `knowledge/model.md`.

## 1. Goal and the tests of it

Explainable in GvG language, white box, analyses matches, and makes GvG decisions better than an experienced player,
from data. In testable form:

1. **Read the game as he does.** Every decision the engine tells is a situation a player would recognize, in his words
   (who ran, who split, who defended, the numbers at each fight). The test is the review key: every row Denning has
   marked on a whole game (R-450, R-491 to R-497). A Classic row must go on passing after every change (R-494); the
   other grades are reported. No kind of play is used downstream until he says it is ready (R-496).
2. **The obvious holds.** The known truths (`tools/golden/truths.py`, R-533, R-534, R-542): near-certain things any
   GvG player knows, asked of every counted match at once (an undefended split takes more NPCs than a defended one; up
   by two kills faster than up by one). A failing truth is a reason to look, never proof by itself.
3. **Every number is tested on matches it never saw**, by whole match (10 fixed groups, `cache.FOLDS`).
4. **A better call is measured, not argued.** A call is judged against what teams in similar spots did and what
   followed, priced in win points (section 6). The goal test is the held-out advice test, per family and scenario:
   where the advice is clear, did the teams whose call matched it do better on matches the advice never saw? A verdict
   is a reading, not advice, until its scenario's test shows a gain. There is no blind test (R-843); his sealed
   judgement lines are the test of verdicts.
5. **Execution is told only where it matters.** A kind of missed chance is told as a fault only once it has been
   checked on unseen matches: teams who took the chance did better (R-713). A kind that fails, or reads backwards
   (R-285), is never told as a fault.
6. **Readable by someone who did not build it** (the readability test, ENGINE_NOTES section 35): before an engine
   change ships, a fresh session reads the model page, the report and a card alone and must be able to say each node,
   option and verdict as a sentence a player would use. After a pass of words only (the plays the same byte for byte)
   it reads what is on main, the rows and the cards, and no chat runs the engine for it.

Nothing is a weight or a default unless it is measured or is a definition. Definitions (what counts as a fight, a
split, a run, a collapse) come from Denning; values and best plays come from data.

## 2. Data

- gvg.report replays, trimmed, on the `replays` branch (`tools/gvgreport/replay_trim.mjs` documents the format):
  positions about once a second, skills cast with target and result, damage, healing, prevented damage, conditions,
  hexes, enchantments, knockdowns, interrupts, flag events, NPC events, deaths. No line of sight, no NPC positions, no
  intent; fog of war is not read (R-368: a good player knows where everyone is).
- Beside each replay, the file of what the trim leaves out (`<month>/<report id>.x.json.gz`, read by `extras.py`):
  gvg.report's flag objects (R-481), its Lord record with health and aggressiveness (R-632 to R-635), what each prot
  did, degen, interrupt attempts, death and spike-save recaps (R-636 to R-639), and its energy model (each player's
  least and most energy every 2 s, R-664). A match with no such file stops the reading (R-460).
- Matches count from 6 September 2026 (`common.TRAIN_FROM`, R-864: from that day every stored match has an energy
  record); new picks from 7 September (`common.PICK_FROM`). Three earlier games which hold rows he marked are kept as
  tests only (R-866, `common.TESTS_ONLY`): a full run reads them against his marks (`common.read_ids()`), and they are
  in no figure, similar case or training set (`common.counted`). Games in which a team fields a henchman are out
  (R-476, R-477). Team strength and lineup ratings use every stored result. 521 matches count today (524 are read),
  475 of them trained; the win model is fitted on the trained matches that are usable, and each run's report gives
  the count.
- Integrity (`integrity.py`, inside `Match()`): length repaired, pit roster completed, unobserved Lord damage left
  blank, unusable matches excluded. A match is whole when its replay holds its end (gvg.report's result, else a Lord's
  death); one that is not (Men v hook a7d72fe7) leaves the counted pool as a henchman game does (`integrity.whole`).
- The labelled guild halls (`data/maps/labels/`, Denning's; all 14 labelled): zones, routes, footmen, choke points,
  teleporters (R-306 to R-320).

## 3. Measurement layers (deterministic, no fitting)

| Layer | Code | What it produces |
|---|---|---|
| The hall | `hallmap.py` | named zones from his labels (the smallest labelled area names the spot, R-306), walked distance over the ground with teleporters as hops of no length (R-316), the footmen reach by hall (R-320, R-326); whose half of the open field a point is on: the shorter walk to a Guild Lord, on Isle of Solitude a line through the stand (R-1243) |
| Game state every second | `state.py` | positions and zones, alive, morale, groups, NPCs, carriers, stand |
| Scoreboard | `scoreboard.py` | flag ETA, response, lead, numbers, death penalty and spike threat, NPCs, Lord damage |
| The records | `moments.py` | the engine's reading of the map (R-362: the record is the work): departures, split attempts (each with its start, its told second and its true arrival) and main team pushes, the split fight, joins, leaves and swaps, ground moves, the flag record (lives, routes, doors, holds, hand-offs, part-runs), pushing the flagger, flag lead as a tally that counts the stand (R-408), the opening, stand-offs, timing choices, monk counts, who is on the Guild Lord, a team held in its base, the play for 28:00; who is in which fight (one fight a player, R-519; he leaves it from when he walks away from its enemies and his team mates who stay, R-464; a split merged with the rest of its team counts, with its defenders, in that fight's numbers, R-1094, R-1249); when the match is over, from the replay's own result (R-859) |
| The story | `story.py` | the records printed as Denning tells a match (R-341); it prints, it never reads a second time |
| Plays and jobs | `jobs.py` | each call as an allocation of plays, each play with its job and its success test (section 5) |
| Execution | `execution.py` | how each play was carried out, both teams by the same measures; every kill attempt (spike or pressure) with its ledger and the missed chances (section 7) |
| Energy, degen, casting | `energy.py`, `degen.py`, `casting.py` | gvg.report's energy model on the double high set scale (R-667), degen laid over the seconds it was on (R-638), monk casting efficiency against the same role (R-689) |
| NPC damage by bar | `npcpower.py` | how fast a group of given bars kills each kind of NPC (R-433) |
| Older layers kept as sources | `episodes.py`, `fights.py`, `eventlayer.py`, `pressure.py`, `movepower.py`, `buildfeat.py`, `forensics.py` | runs, deaths with forensics, strips, Blind, hexes, kiting, knockdowns, snare and speed power, build features: read by the layers above |

Thresholds that define terms live in `common.py` and are definitions (R-390, R-404 to R-407);
`tools/golden/thresholds.py`
shows what each yields and what a looser or tighter one would do. Every measured quantity is one of five kinds, and
the kind decides its role:

- **Context**: fixed for the match (strength gap, builds and matchup, map, flux, period).
- **State**: the situation at a second (morale, flag lead, stand, numbers, Lord, clock, res timer).
- **Decision**: a call a team made at a recognizable moment (section 4).
- **Execution**: how well the call was carried out (section 7).
- **Concurrent response**: what the other team did meanwhile. Described, never a cause, never a fix.

A build is a fixed state, never a call, but it bears on which call is right: where it matters it comes in as
properties (healing, snares, a runner's speed and self-defence, NPC damage), never as a label (R-539).

## 4. The decision tier: families, scenarios, calls

A decision is read in six layers (REDESIGN.md): the first four are the macro answer ("was it the right call"), the last
two the micro answer ("what went wrong in carrying it out"), kept apart and scored for both teams.

| Layer | Question | Example |
|---|---|---|
| Family | Which decision is this? | The answer to a split |
| Scenario | Which version of it? | A three-player split enters the base, mains even at the stand |
| Call | What did the team choose? | Mirror with three |
| Shape | Who went, when, which way? | Two damage and a monk, 12 s after the split left, by the front door |
| Objective | What was the play for, and did it get it? | Hold the pit NPCs until the base res |
| Mechanics | How well was it carried out? | Interrupts, strips, prots, damage against the usual |

A trigger is any change the enemy makes to the map that the records hold (R-351, R-362). A departure is labelled
afterwards by what it became (R-296, R-325): run, split, collapse, retreat, return. A run or a split is told from when
its players have committed to it (R-548, R-562). The call is where the players stand over 20 to 30 s (R-294), never read
from damage or deaths; a death inside the read window marks the read as forced and keeps it apart.

The families built:

| Family | Scenarios | Calls | Card |
|---|---|---|---|
| 1 Flag decision | their boost 30 s away (read with and without the flag only held at home); our flag in hand when their runner sets off; their run and our answer, read 15 and 30 s after their runner set off (R-543, R-546); our flag just in with theirs still coming: run again (R-546); the opening (R-541, R-565) | no runner yet, a single runner, a double run (R-472, R-485, R-854), a flag in hand; at the opening, hold the flag or cap without holding | the Flag advice card (`cases.py cards`, main's `flag_cards.json`) |
| 2 Answer to a split | the split's size (1, 2, 3, 4 or more) by who is home | no answer (a defender on his way told apart from nobody coming, R-567), one defender, a mirror, two monks, a collapse, a full collapse (R-429) | not yet |
| 2 The main fight while a split is out | up or down at the main fight, with our split out or theirs in our base | what the main team did meanwhile | not yet |
| Numbers | down or up at the main fight, from kills, players split elsewhere or players on the way; a difference that is only a runner away is the flag run's (R-1230) | the numbers play's calls | not yet; a numbers advantage from kills is a state and execution, not a family of its own (R-557) |
| Pushes, holds, base res, the Lord push | pushing the flagger (R-427, R-530); a team held in its base (R-478, R-621); in the enemy base at their base res; the push on the Guild Lord and the play for 28:00 (R-435, R-640 to R-654) | read as plays with jobs; stage 1 reports (readings checked, what followed) | Lord push rows on the site |

Family 4 (the game plan: fight at main, the split game, turtle, play for 28:00, push for the Lord; with the answer to a
turtle, footmen as a target and the halls' first-minute errands, R-874 to R-882) is ruled and not built. It is one
bundled change, built and checked on a small set of games, and it carries the readings held over (the flag tally fix,
the cards' times, R-887 to R-890: REDESIGN.md, "Family 4"). Family 5 (engage or wait) is dropped (R-799).
The thirteen old decision kinds (enemy pickup, split in base, power play, boost clock and the rest, R-279 to R-281) ran
beside the families for the one rebuild and are retired (R-894).

**Shape** (R-297): who, as properties (monks, heals, prots, self-defence, snare and speed power, escapes); which way
(the
drawn flag run and door, the door a defender came home by); when (seconds to the first move; a delay is a decision when
something was being gained elsewhere, and execution otherwise, R-321).

**The consequence record** (R-412): what followed over the whole map at fixed seconds after the decision (60, 90 and
180 s for the flag answer, R-543, R-544), hard results only: flags, deaths, morale boosts, NPCs, Lord damage. A card
gives its verdict at 180 s (R-886); the times a card is to give in its place are chosen from a check first (R-890):
for that check a play also holds `followed`, the same record at the other times of every 30 s from 30 s to 180 s, which
no card, verdict or price reads.

**The engine's confidence that a situation is a decision** (`tools/golden/confidence.py`, R-497): each game read again
with every reading number moved a quarter, a half and double; a situation that never disappears and whose details hold
is most often one he grades Classic. Told in three bands fitted to his grades.

## 5. Plays and their jobs (`jobs.py`)

A call is an allocation (R-425): at a moment a team has players running a flag, pushing the enemy's flagger, on a split,
defending one, collapsing on one, and the rest standing somewhere. Each part is a **play**, read from its own record,
and each play has a **job** with a success test read across the whole map, on its own clock to the event that ends it
(R-424: a flag job until that flag is capped or returned, a split job for the life of the split, a numbers job until the
numbers are level). Whether the job was met is a result, never a verdict on the call and never execution. What a play
cost elsewhere is kept beside it, never in its test (R-427).

| Play | Its job (in short) |
|---|---|
| flag | their run (single or double) against ours (stay, single run, double run, a flag already in hand), R-426; a runner sets off when he leaves his team for home (R-1199); a player home from a split, resed at his base or home all along is a second runner when he picks up the next flag sooner than the first runner could have (R-1210, R-1211) |
| push flagger | stop their flagger, or make him 30% later than the hall's usual; from his side, get him through (R-427, R-434) |
| split | the attacker's job set by the answer it met (a split that ties up more defenders than its number does its job by losing nobody, as does one collapsed on, R-517, R-523); the defender's by what it sent; a collapse and a full collapse are their own calls (R-429); a part-run (R-536), naming its carrier alone; the defenders are named by who met the split, and a swap among them is a leave and a join, each a row (R-511, R-1110); who came and who turned first is read by place; it ends when its players have left it, died or been reached by the rest of their team (R-560, R-1134); a collapse is counted on the whole defence (R-441), and a player home for his flag, up from the base res or home already joins (R-1202); a team's second group is a split play of its own, marked `two_groups` and not judged (R-1093, R-1190) |
| push or split, not clear | no job and no verdict for either team: a group at the front door that has been on their live flagger, with nobody gone for the NPCs yet; from the second one goes it is a split again (R-1249, R-1251) |
| numbers | a numbers difference in a fight holding both teams (R-1234), from kills, players split elsewhere or a wipe, a split back with its team and its defenders counted in it (R-1094, R-1249), with both teams' flag runners counted back (R-1230), one walking back from his cap too, until he is back with his team (R-1231); each count with its second and its reason, or both reasons, by what is left when both teams' men away are set against each other (R-1228) |
| boost | deny their boost, or concede it for kills |
| pinned | held in the own base: hold the NPCs and lose nobody until the base res, or break out (R-434, R-478); what it does there is read as execution, not a family (R-621) |
| base res | in the enemy base as their dead come back: be out, or be set for the fight |
| lord | the push on the Guild Lord, both sides: the result is the match (R-435) |

Stored beside the plays since round 11 and read by no play (R-496; ENGINE_NOTES 59 to 64): what each defender of a split
does (`split_defenders`); every stretch of a team in two groups (`two_groups`); when a split left and who turned for it
(`split_left`); the doors and ways of runs, splits and collapses (`ways.py`); NPCs balled by a Dervish (`npc_balls`); the
last second anybody could still set off; a flag dropped to answer a split or brought into a fight; the snares and
knockdowns that landed on a runner.

## 6. Similar cases, prices and the advice test (`cases.py`)

- **The price of a result** (R-538). A call is judged by the hard results on the fixed record after it, each priced by
  how much it moves the chance of winning the match: the change in win chance from the decision to the end of the
  window, in win points (a match that ends inside the window ends at 100 or 0). Two pricers exist (R-858, R-894), one in use (R-904):
  - the stand-in: a small mirrored logistic model of a position (strength gap, flag lead, death penalty, morale boost,
    pit NPCs lost, Lord health, aggressiveness lead; R-634, R-635), fitted without the match's group;
  - the win model's own held-out chance every 5 s (`cases.py winmodel-series`, `--prices model`), read at the
    decision's own second.
  The price of one more death at a position that never happened (the match report's line) stays the stand-in's.
  One price is used and reported, the stand-in's (R-904, amending R-894): the cards, the reports and every held-out
  test read it. The win model's pricing of the families is kept in the code (`cases.py --prices model`,
  `families.sh model`) and no Train batch runs it; it is to be read again, beside the stand-in's, on the first big
  batch of new matches. At the last run that read both (2026-11-30, 521 matches): 14 better, 25 no clear difference,
  1 worse, 20 too few on the stand-in; 11, 28, 1, 20 on the win model's prices.
- **Similar cases** (2.10). Inside one scenario only, then by nearness on what he agreed: flag lead, seconds to the next
  boost, players at the main fight on each side, morale, strength gap, the hall as the usual length of its flag run;
  for the answer to their run also the res clock, where each main team stands, their runner as what he can do, each
  team's snares, how long their flag should take, and whether it can beat the boost (R-538 to R-544). Equal weight in
  standard units (measured weights tried and dropped, R-544). The K nearest cases of other matches that made each call
  give that call's worth there, with a 90% range that treats one match's plays as one draw.
- **Floor** (R-538): a call is read only from 30 plays or more from 15 matches or more.
- **Verdict**: against the best other call with enough cases in the same scenario, never by this match's result:
  right, wrong, or no clear difference (when the range includes zero or the cases are too few).
- **The held-out advice test** (R-274, R-451): for each group of matches, the prices and cases come from the other nine.
  Where the advice is clear, the teams whose call matched it against those whose call did not, in win points over the
  window, set against the same position, with a 90% range from drawing whole matches again; the minute before the
  decision is read too, so a gain that was already there before the call is named ("the teams, not only the call").
  Sixty tests across five families (flag 16, numbers 12, the answer to a split 12, the main fight while a split is
  out 12, the opening 8).
- **Checks of the readings themselves**: the timing ladder (`cases.py ladder`, R-545: do the run, stay and timing reads
  go with flag advantage, in the engine's tally and in the replay's caps and boosts); his given (R-542: a team that
  sends nobody and gets no kill is worse off).

## 7. Execution, the micro answer (`execution.py`; the catalogue is `docs/EXECUTION.md`)

- **Read the same for both teams** (R-299): the enemy's execution is scored as ours is and is never offered as a fix.
- **Over the whole play** (R-710), each kill attempt to its own outcome, so execution is read before the result.
- **What a fault is** (R-713): a missed chance, something there to be done that was not done, or done out of time. No
  cost per fault and no ranking.
- **A death is a sum**: damage sent, less damage lost (misses, blocks, timing, movement) and damage stopped (shield set,
  prots), against health at the start plus healing. Every kill attempt (a spike, or a pressure attempt: a player kept in
  danger, R-741, R-749) carries its ledger, each part a measured amount, and every missed chance what it would have
  stopped or added.
- **In the sum** (R-885): Deep Wound takes its share of his health as it lands and gives it back, up to 100, as it
  ends. The last hit is counted whole, so where every part is in the record the sum says how far it went past nought,
  which is what a save had to make up; where the replay did not record a part the sum says so, and where the parts in
  the record leave him. Whether a prot, a heal or an interrupt would have saved him is told only where the parts
  explain the death to within 60 health; otherwise the line says it is not told, and why (R-460).
- **A spike thrown** is usual damage of 300 or more inside 3 s, read at its heaviest 3 s; a kill attempt is 400 landed
  inside 3 s, or a burst on a hurt player (R-861).
- **The three questions** are that sum read three ways: why a spike did or did not kill; why a team that should have
  been defensive lost a player; why a team that should have been offensive did not kill.
- **Checked kinds**: each kind of missed chance is tested once on unseen matches against its own outcome (did the spike
  kill, did the player die), against the same role and kind of play (`cases.py attempts`, `positions`, `pressure`,
  `execution`). Today's passing kinds include a prot or heal missed, an interrupt on a spike skill of 400 or more, Deep
  Wound left where its removal, with what the skill heals or stops, would have saved him (R-860, R-862), a prot or heal
  let through with an interrupt ready (R-850), and the readings kept by name (R-842); the full list with its evidence
  is in `docs/EXECUTION.md` and the run reports. A kind that fails is counted and listed apart, never told as a fault,
  and waits for family 4 (R-848, R-867: REDESIGN.md, "What waits").
- **One count of faults** (R-883): a death's faults are its fault lines, counted the same in the Game review's rows,
  the engine's head and the match report. A death by one's own Death Pact Signet carries no death penalty (R-884).
- **Measures beside the faults**: damage against the usual for the role, strips by what they took (R-839), time spent
  Blind (not Blinds cast), hexes kept up and removed, knockdowns, interrupts, kiting, energy denied (R-685), casting
  into a ready interrupt, damage taken off a shield set, monk casting efficiency (R-689), degen (R-638), what the
  monks' energy allowed at a death (the energy excuse, R-689).
- **Said on the row** (stage X4): each play, own team's missed chances, then the enemy's apart, each with what was there
  (the skill ready, the monk in reach) and the replay time. Main's `execution_rows.json` and the death lines of the
  match report are these sentences.

## 8. Fitted models

- **Tier 0: context.** `strength.py` (the guild's fitted rating, rebuilt in time order, blended with the lineup
  measure), `lineup.py`, `context.py`, `buildfeat.py`.
- **Tier 1: state.** The state table (`features.py`): one row per 5 s per team.
- **Tier 4: the win model** (`model.py`): glass box (Explainable Boosting Machine) on the state table with team strength
  as the baseline, calibration by minute, corrections (`data/model_corrections.json`) each tested with and without. It
  says who is winning, not why; it prices the families' decisions (section 6). A pair of variables enters it only if
  it passes on two halves of the matches (`model.steady_pairs`, 2.13).
- **The deaths model** (`nodes.py`): each player's chance of dying in the next 10 s, a glass box fitted without the
  match's group; `fightstate.py` sums it into "who is winning the fight now" (enemy minus own expected deaths), an input
  of the win model. It is the one node model left: it explains no decision and names no fault.
- Nothing else is fitted. The old decision kinds, the other node models (kill conversion, the flag answer, Lord damage,
  the eleven learned nodes), the causal map and its chains, Discovery, the behaviour clusters, the values page, the TQs
  and the snapshot are retired (R-870, R-893, R-894); their execution inputs have homes in `execution.py`. Discovery of
  new variables is built again on the families once new training batches are in (REDESIGN.md, "What waits").

## 9. Outputs

- **The Flag advice card** (`cases.py cards`, main's `data/model/flag_cards.json`): one sentence for one match moment,
  the family's fourth stage: who sent whom and when, the position (who holds the stand, who it favours, R-547), what the
  team gave up or gained against the alternatives on average. Other families' cards follow at their fourth stage
  (R-844). **No card is written (R-1207)** for a flag in hand or for a double run from the sender's side: they are
  identified (the double run is read, a flag in hand stored and read by no play), and hypotheses test whether they were right.
- **The accounts** (`cases.py accounts`; `cases.accounts` for the exporter; R-903): a split and its answer, the
  opening and a push on a flagger as sentences, each with the chance of winning before and after and what the
  stand-in's change was made of (R-904). Only a split carries similar spots, a reading until its size's test on unseen
  matches shows a gain; a push and the opening carry no verdict (R-597, R-608). ENGINE_NOTES, section 24, last item.
- **The Game review** (site, Fable's pages): his grades of whole games (R-492), the Flag advice view, the Execution
view,
  the Lord push rows.
- **The match report** (R-800, R-846): one click on a match row on the site; `tools/report/export.py` writes one file a
  counted match (the `reports` branch) from a full run's plays and win-chance files; the page builds the report in the
  browser. Teams, builds, map, line-up, each team's chance at the start, then the moments that moved the win chance:
  what was done, the alternatives, how much it moved.
- **The query tool** (`ask.py`, R-845): a match and a moment in; the position, the plays around it with their jobs,
  the deaths and failed spikes with their missed chances, and with a plays file the nearest flag card.
- **The learning report** (`learning.py`): after each Train batch, data integrity, the honest test of the win model,
  what it leans on, its curves, Denning's rulings seen through it, the deaths model, and the section "The families: each
  held-out test" (the run's gates and the sixty held-out tests, on the stand-in's prices, R-904).
- `knowledge/model.md` (generated, `modelpage.py`): the structural reference: the families and their tests, the
  execution reading's kinds with their checks, the deaths model, the win model.

## 10. The gates every change passes

1. The development set (`data/model/dev_set.json`, 82 matches, about 7 minutes): `moments.py all <file> --dev`.
2. The review key (`tools/golden/review.py score`, main's key): no Classic row may fail (R-494); a failing Classic row
   is fixed before anything else, at its root, never with a new rule or threshold (R-465).
3. The plays against the run before (`tools/golden/compare.py`, or `digest.py check` against
   `data/model/plays_digest.json`): nothing may differ but the keys the change names.
4. The known truths: every approved truth holds.
5. At a checkpoint, a full run on every counted match with every report: his "Trial" run of the Train batch from the
   branch (GitHub's machines; its files kept on the branch `trial-output`, read by Opus), or `tools/golden/families.sh
   run` in a chat (about 85 minutes on 2 cores). One bundled engine change, then one rebuild compared with the reading
   before it (R-322); no
   engine change between training chunks.
6. A reading that fails must fail loudly, never become a blank (R-460).
7. After any change to what a row, a card or the report says: the readability test (section 1, item 6).

## 11. Running it

- **Train batch on GitHub** (`.github/workflows/train-batch.yml`): jobs `fetch`, `shard`, `tables`, `prepare`,
  `part` (main, cands, nodes:deaths), and beside them the engine's run on every counted match, on several machines
  (`tools/golden/families.sh`; R-902, R-905): `read` (sixteen machines, each its share of the matches), `plays` (the
  plays file joined, the gates), `reports` (six machines, the reports by group), `families` (their files together, the
  run's record); `finish` needs `part` and `families`, and writes the report. A failing gate fails `families`, so
  nothing is committed. Inputs: `pick`, `months`,
  `add_batch` (its default is yes: no for a rebuild on the same matches), `note`, `rebuild_forensics`, `trial` (yes:
  the families' jobs alone (`read` to `families`) from a chosen branch, nothing fetched, nothing committed, its words, files, win chance and
  the site's cards and rows kept as the artifact `families` and on the branch `trial-output`; "new readings": the same
  after a change that moves plays, the digest made again), `runner`. The per-match stage (`shard`) runs on sixteen machines. Never queue two runs.
- **In a chat**: `families.sh run <work dir> <out dir> <main's review key> [workers]` is the whole full run
  (`FAMILIES_KEEP_PLAYS=1` to redo the gates and reports on a plays file already read, `FAMILIES_DEV=1` for the
  development set); `cases.py winchance` is run apart for the match report. A full run needs the machine to itself.
- **Cache** (`cache.py`): keyed by layer. Measurement code invalidates prepared data; fitting code invalidates fits;
  report code (`cases.py`, `learning.py`, `ask.py`, `modelpage.py`, the `tools/golden/` tools) invalidates nothing.
- **Local setup**: HANDOFF.md "Running it".

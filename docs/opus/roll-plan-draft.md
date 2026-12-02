# The short roll: plan draft (coordinator, 2026-12-02; for Fable's check, then Denning's word)

Nothing here is ruled. It sets out the order the coordinator proposes now that Denning has said what the goal is.

## The goal (Denning, 2 December)
- Only the finished engine matters to him, not interim value. Judge the order by how soon the whole thing is done
  and how little is built twice.
- Opus works in parallel as much as possible; Fable runs in one stream for the key thinking; Fable (or Opus)
  joins the pieces.
- Sentences (the report's words) waits until the fundamentals are settled; so does Report. Their finished work on
  `round2-sentences` and `round2-team-report-3` still merges at the checkpoint.
- He stops marking cards until the words are rebuilt. The checks keep using the marks already given; GvG rulings
  (a new kind of play, a definition, the roll's assumptions) still come to him as questions.

## The short roll (as explained to him in the price Q&A session, his choices)
- To price a position: roll the next ~90 s forward a few hundred times. Deaths, reses, NPC kills, flag runs, caps,
  boosts and Lord damage happen at the rates the position gives, under the game's rules (the base res on the
  clock, the Amulet of Protection, Entourage, the death penalty cap).
- Teams react as they usually do (his choice: the usual reactions measured from the matches, not frozen jobs):
  going home when the Lord is hit, backing off a lost fight, running a flag on a short boost clock, collapsing on
  a split.
- The end of each roll is priced by a lean refit of the win model on what the roll produces (numbers, death
  penalty per player, NPCs, morale and the boost clock, the stand, Lord health and damage, aggressiveness, the
  clock, strength). The price is the average. Inside the last 90 s the 28:00 rules decide.
- Kept only if it beats today's price on the held-out test, on the test at decisive moments (the minute before
  Lord kills, monk kills, reses, boosts; how fast it sees a comeback turn) and on his scenario rankings, without
  losing over the whole match. Runs on GitHub only.

## What the engine already reads (so it is not built again)
| The roll needs | Already there |
|---|---|
| A snare ready and unused | round 2, step 13a (`execution.snare_chances`) |
| The base res at each match's own second | step 12 (`execution.res_offset`) |
| Escapes from a collapse | step 4 (`execution.escapes`) |
| What became of each death (raised, lay to the base res) | step 13b (`execution.death_after`) |
| The runner pushed, his speed | step 3 (`execution.runner_pushed`) |
| The monks' energy | in the price (R-974); `energy.py` on gvg.report's energy model |
| Prot or infuse ready | recharges in `forensics.py` / `execution.py`, instant skills since round 2 |
| Amulet, Entourage, Lord health | `lord.py` |
| Going home, pushes, holds, collapse on a split | plays (`moments.py`, `jobs.py`); not yet as rates from a position |
| The price's blind spots (numbers after the res, a certain boost, the Lord under threat) | candidates, run 46977256024 |

What is new: each event's rate as a function of the position; the usual reactions as probabilities; the roll
itself; the lean end price; the test at decisive moments.

## The order
1. **Now, in parallel.**
   - Opus: (i) an inventory: for each thing the roll needs, what the engine reads, in which module and record,
     and what is missing; (ii) the test at decisive moments, a scoring script on stored price series, outside
     `tools/replay_analysis/`.
   - Fable (Reading): round 2's last steps in this order: 8 (setups of a failed spike: whether a spike kills),
     6 and 11 (NPCs balled, healing NPCs), 10 with 9 (the flag, the obelisk, the vine seed), then 7 (a play's
     figures).
2. **Fable designs the roll** as soon as the inventory lands (option a; recommended, it is the critical path), or
   after step 8 (option b). The design names which rates wait on Reading's later steps.
3. **Round 2's checkpoint, cut down:** lanes merged, one trial, one Train batch (the price's fit of record with the
   blind-spot fixes kept), no reports put to him. Main is one engine again and the fit is the base the lean price
   refits from.
4. **Opus builds the roll's pieces** to Fable's design, in parallel: event rates; usual reactions; the lean end
   price; the roll as a working prototype in its own folder (never in `tools/replay_analysis/`).
5. **Fable joins them into the engine**, checked on the development set and the 323 Classic rows; then the roll's
   checkpoint on GitHub.
6. **Then the words** (Sentences, Report) on the settled price and readings, **then his marking**, once.

Not done before the design: Opus building rates, reactions or the deaths model's inputs (they would guess the
form and repeat what exists).

## Size (estimate, not measured)
Opus jobs: a script or document, a few hours each, no engine checks. Fable jobs: an engine change passing the
development set and Classic rows, a session of a few hours each; Fable's usage is the constraint.
Reading's five steps 2 to 3 days; the design about a day, overlapping; the checkpoint about a day; building the
roll 3 to 5 days; the join and its checkpoint 2 days. About two weeks to a finished price and readings; the words
and his marking after. If the roll shows no held-out gain, today's price stays.

## Open
- Option (a) or (b) for the design's place in Fable's stream.
- PLAN.md changes once ruled: the checkpoint's five reports for him to mark (R-990) are put off; Sentences' round 2
  "to do" waits; round 3 starts with the roll.

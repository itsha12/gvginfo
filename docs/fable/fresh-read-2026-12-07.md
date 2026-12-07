# A fresh read of the build against Denning's words, for the co-ordinator (7 December 2026)

From a fresh Fable reader with no part in the sessions that built rounds 4 and 5. Denning asked for an independent
read and then said: "This should definitely be written up for co-ordinator. It is of critical importance that the
engine direction is building towards what we need in the final report."

Reading only. Nothing in the repository was run or changed. Read on main at 2633ecc8: CLAUDE.md, DIRECTION.md, PLAN
section 12, the day review and its answers, R-1064 to R-1085 with the eight older rulings they amend, DEFINITIONS in
part, round5-brief.md, fa27-briefs-check.md, docs/opus/rounds-4-5/, WRONG-TURNS.md, fable-review-handover.md, and
HANDOFF.md. Also the commit messages of `engine-round-4` (413e9885), `r4-3` (cd815353), and `r5-fights` (dd613417),
and one function on `r5-fights` (`_acts_raw`, `_groups_by_acts`), skimmed. Every figure below is a builder's or an
earlier Fable Analysis's, taken as written. Each point carries a confidence level; Part G says what was not checked.

Build order is not his concern (his words, Part A). The order in Part E is this reader's recommendation, for the
co-ordinator and Fable Analysis to settle.

## Part A. His words, whole

Kept whole on his machine (`.claude/discussion/denning-words/2026-12-07.md`, section 5), not in the repository (R-1026); filed as R-1086 to R-1088. Any Fable that builds from them gets them whole from the co-ordinator.

## Part B. The end state, as the test for every item

Four parts, from his words above. Before any item of the next round is specified or handed in, ask which part it
serves and how he would know.

1. **It sees the game as he does.** In his description of 7 December (R-1082): flags, double runs, splits, and the
   answer to a split are played to get a player advantage or the damage-to-monk ratio needed to kill.
2. **In the form already built**, still to be settled. No wording work now (R-1046).
3. **The data's right call in place of his intuition.** What teams in that spot usually get from each call, measured.
4. **Execution shows when a right call did not end with the advantage expected**, and why.

**What this means for the record: the unit is the decision, not the moment.** For each flag run, double run, split,
answer to a split, hand-off or drop, and stay (Part D, 2), over that decision's own window:

- in each fight, for each side: bodies, attackers (Part D, 1), damage and monks in halves, and the lower monk's
  energy band at the start and the end;
- the seconds spent on each set of terms, and the kills teams usually make on those terms (the measured rate);
- what it bought or cost elsewhere: flag advantage, NPCs, a boost;
- what this team got: kills made, deaths taken;
- where the terms gave an advantage and it did not come, the why (round 4's "why no kill came" record already holds
  attempts, attackers hindered, interrupts on their monks, and their monks' energy).

This is his own shape for a decision's description (6 December, in DIRECTION): the spot and what the team did; right
call or not, with what teams usually gain by it; this team's result; the win-rate change.

Summing over a decision's window also makes the stored state's flicker matter much less than it does for moments
taken from the state changing.

## Part C. Findings

1. **Nothing built so far reads a decision by what it did to the numbers.** Round 4 stores the raw material (who is
   away and why, the ratio in each group, by the second), nothing reads it, and the groups are still wrong.
   *Confidence: high.*
2. **His fundamental point is not in the two documents that steer the work.** DIRECTION.md has no mention of R-1072
   to R-1085, and the coverage grid (PLAN, section 12) has no row for "what a decision did to the numbers in each
   fight". It lives in R-1082, one parenthesis in DEFINITIONS, and the answers note. Item 12 of the build list is
   four bullets with no brief. *High (checked by search).*
3. **R-1083's three levels are coarser than his words, and in two of his own examples they differ from him.**

   | His words | R-1083 as ruled |
   |---|---|
   | Four damage and three monks each: "neither is expected to kill unless they gain a player advantage" | Outnumbering counts only against a lone monk, so "not expected" either way |
   | Five on three is "MUCH more in our favour" a player up | "Expected" at eight on eight and at eight on seven; the difference shows only as the other side's level dropping |

   The builders' own figures side with his words: a team a player up without its ratio kills 0.27 a minute against
   0.11 level; with the ratio met, 0.87 against low monks and 0.36 against high (T2). The answers note's Part C, item
   11 says the kill to make is "a level from the measured kill rate"; R-1083 then words it as a rule. A builder given
   R-1083 will build the rule. *High on the text; the figures are T2's, not checked.*
4. **The measured kill rate can mislead unless it is cut by the cause of the numbers.** A player advantage from a kill
   is a team already winning (R-557; wrong turn 33). The advantage he means is one from a run or a split. Round 4's
   state stores why each player is away, so the cut is possible. Whether T2 made it could not be checked (its
   write-up is not on main). *Medium.*
5. **Piece 3 was joined into `engine-round-4` at 11:58 (4c481df, 413e9885) with "out of the count when he carries for
   the greater part of the play".** His word was "by the second" (R-1077). Fourteen plays now read "Keep them busy (a
   kill is not expected of it): met" for a team whose weapon character carried most of the play. By his hook example
   some of those carries are the mistake itself, and R-1085's moment that would say so is not built. Fable Analysis
   27 said the same and advised joining; the point here is that nothing may read those fourteen as a job done, and
   that HANDOFF on main still shows piece 3 as waiting. *High (from the branch and r4-3.md).*
6. **R-1085 holds only the bad branch.** His words give three options, each a trade: drop the flag (the flag given
   up), hand off to the Mesmer (risk of a return), run in on the Warrior (the flag safe, the kill given up). He reads
   hold v Men as Men handing off or dropping and killing because of it. He also said he was unsure it was a decision
   at all ("The struggle is I don't know if that should be a decision or if it just excuses an execution fault"); the
   ruling came from "Sure, as you recommend." *Medium.*
7. **"Capped and nobody sent" is stored under "nothing done".** With a lead large enough it is the start of a stay
   (Part D, 2): the payoff of the flag game, not an omission. *Medium.*
8. **The moments are still about twice his call rate** (4.1 a match-minute against his 2.8 to 4.0 calls). The 20 s
   length is Claude's figure, set from a record that flickers; the states he called, joined across the flicker,
   lasted a middle 44 to 47 s. Jobs are still "lost" more often than "taken". "Ten moments of each kind read against
   the replay" is marked not done in r4-mends-2.md. *High on the figures as written.*
9. **Item 9 is already built in a first form on `r5-fights`** (three commits, 11:54 to 12:01, behind
   `common.FIGHT_BUILD`, off), with no count handed in on main. Its steadying step ends "the players so joined,
   chained". Chaining is how walkers joined two fights before (wrong turn 34). *Low: the code was skimmed, not run.*
10. **Who is "the split" need not hold up the ratio.** On the 62 traced pairs the three tells agree on 13. The name
    decides how a job is worded. What each fight is left with, which is how he reads an answer ("defend 1 damage with
    1 monk ... both have an opportunity to kill"), does not depend on the name. *Medium.*
11. **"Gaining on flags" (R-1081) holds two things in his sentence**: further along the run now, and the lead
    shrinking over time. It was applied to his chain calls as well as to the two flag words, and the day review's
    question 6 itself (what "level" means for a chain) was not answered: "I'm not sure what the correct approach is."
    *Medium.*
12. **Every monk's pool at 62 (R-1075) is as he said.** DIRECTION notes 915 of 1,782 monks showed 57 as their own
    high. A monk on a lower set can then read up to 5 high, near his band lines at 12 and 28. A count of the
    band-seconds that move would say whether it matters. *Low to medium.*
13. **Earlier mistakes at risk of repeating:**
    - a paraphrase built in place of his words (wrong turns 24, 27): R-1083 and R-1085, above. *High.*
    - a reading fitted to calls already seen (33 to 35): "gaining" is to be scored on the same eleven flag words;
      round5-brief.md lists Men v HC's calls as tests and also says to hold them back, and every session has read
      them. His 79 calls are the first ten minutes of three games, so none can test a stay. Only a new commentary is
      a real test. *High.*
    - the fault kept under a new name (34): finding 9, and piece 3 still reads the group itself at one second.
      *Medium.*
    - a large round that changes no report line: R-1084 is seven items. *Medium.*
    - a clock fault (23, 32): the seconds a team is a player down for a run must use the engine's set-off and
      R-350's join, shown against the other clock. *Medium.*
    - stale sizes: the tested figures that read pressure records were measured at 225 and are listed, not run again,
      at 55% (r5-55.md). *High.*
14. **Not on main (checked):** his 79 calls and `accept_calls.py` (on `engine-round-4` only); ENGINE_NOTES 49;
    `round5-count/`. round5-brief.md cites `day-review-2026-12-07-his-answers.md`; the file on main is
    `day-review-2026-12-07-answers.md`.

## Part D. His three answers: what each changes, and its test

He is not confident in any of the three and asks to be corrected by the data. Recommended: build as he says, store
what lets the data show otherwise (the handover's caution 8), and run each test before a play reads it. If filed as
rulings, mark them as his working view. The next number is R-1086 by HANDOFF; confirm in RULINGS.

### 1. A weapon character carrying the flag inside a fight

**The question put to him:** when a weapon character stands in the fight carrying the flag, is the other side
"outnumbered" for the kill, or does he count as a body?

**His view:** two counts. For defence he is still a player (a damage soak, a health pool), so his team is not a
player down and is not likelier to die. For offence he is out: three against two with a weapon character carrying is
really two against two.

**What it changes.** Each side of each fight carries two numbers: its bodies and its attackers (bodies less weapon
characters carrying). A side's player difference for its own kill to make is its attackers less their bodies. So
R-1083's "outnumbered in that fight" is read that way and can differ for the two sides of one fight. R-344's "about
80% of a player" for the fight's state stands until the test below.

**Tests.**
- Offence: T2 already holds on the ratio (met only by counting the carrier 0.08 kills a minute, met without him
  0.64). Add the player count: three against two with a weapon carrier among the three should kill like two against
  two, not like three against two.
- Defence (his prediction, untested): a team's own deaths a minute in the seconds a weapon character carries inside
  its fight, against the same team in the same match on the same bodies and monks with nobody carrying, and against
  seconds it is truly a player down. He predicts it sits with the first. His own second way that damage defends ("a
  team under pressure puts out less") points slightly the other way, which is why it is worth running.

### 2. The stay: flag advantage spent for time at eight against seven

**The question put to him:** is "stop running and sit eight against seven" a clean, visible moment, or does it show
as a team being a player down for fewer seconds?

**His view:** neither. It is the point where a team starts giving up flag advantage to get more time at eight against
seven. It may come twice: tried once, 0.8 of a flag given up, no kill but their monks getting low; then a run, and a
second try.

**What it changes.** This corrects this reader's first suggestion (counting seconds a player down). Flag advantage is
the thing spent; time at eight against seven is the thing bought. A stay is a stretch in which a team ahead on flags
keeps all its living players at the main fight with no runner out while its lead falls. Stored for each stay:

- the lead at its start and its end (the flag advantage spent), with no cut-off at 1.5 or anywhere else;
- the seconds at eight against seven, and the seconds the other team also kept eight;
- kills made and deaths taken, against the usual on those terms;
- their lower monk's energy band at the start and the end, since energy drawn down is a result that carries into the
  next try;
- how it ended: a runner sent, the lead gone, a boost landing, or the other team conceding the boost;
- the same team's stay before it, so two tries read as one plan.

Round 4's "capped and nobody sent" with the lead stored is the natural start. T1's turn at 0.6 to 0.9 of a flag
(staying +0.6 to +1.0 kills) is in line with his "0.8".

**Tests and cautions.**
- Count first: how many stays a match. If it is near the 25 in 1,007 that the old 1.5-flag stop found, the
  definition is wrong, not the game.
- A team that sent nobody because nobody could run (dead, held in, no flag) has not stayed. DIRECTION already warns
  that "waits" is often "could not" (R-1014's three tests).
- Results on the direct things first (kills, deaths, their monks' energy, the boost conceded), each held on the cause
  of the numbers (finding 4), then inside one match.

### 3. The hybrid Ritualist as half a monk

**The question put to him:** does the hybrid count as half a monk at an eight on eight main fight, or only in small
fights?

**His view:** only in small fights. At the main fight it makes little difference for defence, unless against a
hexway.

**What it changes.** It narrows R-1074: half a monk in small fights (a split and its defence, the 4v4 builds), not
at the main fight. As damage the hybrid stays half everywhere. Without this, a hybrid on either team turns both
sides of an eight on eight from "expected" to "a chance".

**Tests.**
- T2c already agrees with him: no effect overall as a monk (share 0.01), an effect where the attackers bring little
  damage (three on one 0.54, with him beside the monk 0.34), nothing at five or six damage.
- "Small" needs a line. Read it from T2c's cells by the damage the attackers bring, on the whole pool, and put it to
  him with the cells. Do not fit it to a call.
- Against a hexway (two Necromancers, C30's kind): their kills on us with our hybrid at the main fight against
  without. Likely too few; say so if it is.

## Part E. Recommended changes to the next round (the order is the co-ordinator's and Fable Analysis's)

1. **Put the purpose where it steers.** Part B's four lines and R-1082 at the head of DIRECTION, and a row (or a
   column) in the coverage grid for what each kind of decision did to the numbers in each fight.
2. **Item 11 stores the measured rate; the three levels are its label.** Per side of each fight: attackers, bodies,
   damage and monks in halves, the lower monk's band, and the usual kills a minute on those terms, cut by the cause
   of the numbers. R-1083's words are the label on top, mended in the two places they differ from him (finding 3).
3. **Item 12 is built on the decision as the unit (Part B), with the stay as one of its kinds (Part D, 2)**, and it
   gets a brief of its own with Part A and his words of the day review whole.
4. **Read-only counts now, beside item 9.** In eight on eight stretches with no split out, the joining of players
   into fights hardly matters: for every flag run, the seconds a player down and the kills each way, against the
   same teams at eight on eight in the same match; and the count of stays. This says early whether his central
   claim shows in the data and whether the measure can see it. Earlier results are thin or mixed (H29: the kills
   staying is meant to buy "do not show"; H6b leans; T1's turn at 0.6 to 0.9).
5. **Item 10's naming does not block items 11 and 12** (finding 10). Its trace can go on beside them; its question
   to him comes when the cases are read.
6. **The round passes on item 12's output**, read against the replay on a handful of matches, decision by decision,
   and on calls not yet seen. The strict moment test (item 15) stays as a guard, not the pass.
7. **R-1085 stores all three branches** (carried in on a weapon character, handed off, dropped), each with the ratio
   it made and what it cost on flags. The seconds where the ratio is met with the carrier and not without him are
   already stored (`ratio_met` against `ratio_met_all`).
8. **"Capped and nobody sent" is split by the lead** before it is ever worded, so a stay is never a "nothing done".
9. **Before round 4's trial is believed:** the fourteen plays of finding 5 marked so nothing reads them as a job
   done; ten moments of each kind read against the replay; the tested sizes that read pressure run again at 55%.
10. **Item 9's hand-in, before the switch:** groups over 4,000 across and the strict two-fights seconds fallen to
    near nothing; membership changes a match-minute no higher than before; his marked rows; twenty differing seconds
    from matches that are not the commentary games (as Fable Analysis 27 asked).
11. **A new commentary from him is the only held-out test:** a long eight on eight to a Lord push or 28:00 (already
    asked in HANDOFF, "not blocking"). It is also the only place a stay would be called by him.
12. **Saved on main:** his 79 calls and the scoring script, ENGINE_NOTES 49 at the trial's commit, the count
    scripts, the file name in round5-brief.md, and HANDOFF's line on piece 3.

## Part F. What waits on Denning

Nothing here blocks the build.
- One more commentary, a long eight on eight (Part E, 11).
- The line for a "small fight" (Part D, 3), once T2c's cells are read, set out in full with the cells.
- His marks on set 3, as before.
- To tell him, no question: R-1083's two differences from his words are being mended to his words (finding 3), and
  the fourteen plays of finding 5.

## Part G. Not checked

- Any figure: nothing was run. T1, T2, T2b, T2c, the development-set runs, and the acceptance counts are as written.
- Any replay.
- The write-ups not on main: `fa25-read-t1-t2-c40.md`, `fa24-commentary-extract.md`, `fa26-*.md`, and his 79 calls
  themselves.
- `r5-fights` beyond one function, skimmed; whether its final chaining re-joins fights is a suspicion, not a finding.
- RULINGS outside R-1064 to R-1085 and R-335, R-408, R-457, R-462, R-472, R-546, R-557, R-1057; DEFINITIONS outside
  "Counting players" and the ratio lines; the tail of r5-55.md; r5-10-pairs.md.
- Whether the co-ordinator has already acted on any of this since 12:18 on 7 December.

# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
- **Situations set 7, "Round 10, what changed":** his twelve marks, on the site's Situations page.
- **Round 14, his own review of the tested results** (wrong, not tested, too few to tell; R-1162's note), with the new hypotheses,
  PLAN 8 item 13 (his word, 15 Dec: "I will review the tested results with the new hypotheses").
- **Fights and the final Lord play: is the approach right?** His doubt, 15 Dec ("I'm not sure if we are approaching it correctly").
  He talks it through with Fable in the chat "FABLE TALK: Lord play and fights". Until then round 12's list is not put to him and neither is
  built (PLAN 8 items 6 and 7, with L-1 and L-2); the Lord play's parts are still explained to him before any build (R-1194).
- **Situations set 8, "Round 11, what changed":** his fourteen marks, on the same page; our answers (notes, `r11-marks.md`) are
  told to him after he marks. Marks settle PLAN 8 round 12, items g and o.

## How to read this
Rewritten each session; under 80 lines and 6,000 characters below the starter block. Then `docs/WORKFLOW.md` (its build checklist) and only
the notes named beside your item; plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it; a mark at a ruling's start
says it was changed). Notes folder (private, local): side-session-notes/local_6bcc234e-4f57-4447-8ac5-71061502f257/.

## State (2026-12-15; rulings to R-1211, SO THE NEXT RULING IS R-1212)
- **Round 11 is on main** in one piece (`r11-landing` bf8865b1, R-898; his yes, 15 Dec): the flag set-off and second runners, a
  team's second group told as a split, joins and collapses on the whole defence, splits that end only when their players leave, the
  defenders' record, when a split left, doors and ways, NPCs balled, flag records. Built: ENGINE_NOTES 59 to 64.
- **Checks:** Development check 49544391833 green (82 matches, six flag plays moved, each R-1211's). Trial 49544454678: green over 1,009 matches, 60,937 plays; against the trial before R-1211 only
  102 flag and opening plays in 55 matches differ, each from a single run now read as a double.
  No Train batch (R-1055). Checkpoint count (PLAN 12): no play of either team 6.0% of seconds; of team-seconds split 50.0%,
  flag 34.3%, numbers 34.1%.
- **No Classic row is owed**: 332 pass. Men v NwAy 11:00 (g2-5061-missed-1) is now checked against the two-groups record.
  The key's new check form needs this `review.py`: a branch cut before it merges main before its next Development check.
- **Round 12** (PLAN 8 items 6 to 8 and round 11's leftovers, a to o). In preparation, no play moved: the count of fights, the final
  Lord play's list for him, the leftovers traced.
- **R-1174 against R-1209** (when Men v NwAy's split starts, 10:43 or after 12:10): set out in DEFINITIONS, not settled.
- **Hypotheses:** one Opus lead (R-1144, R-1145); batches 1 to 11 in RESULTS, batch reads to 8 filed; N6c waited on round 10, now in;
  lane W's queued (TEST-QUEUE 2d).
- **Replays:** 111 fetched, not trained (R-901). **Fit:** batch 18; no Train batch before the price fit (R-1055) or his word.
- **From round 9, still waiting:** Reading checks fa53, fa54 (R-452; `docs/fable/`); fa48 s3, s4's checks (Fable);
  `round-8` and its five branches kept until he has marked round 9's first report.

## Round 11: decided by Claude this round (his to overrule, R-899)
Batch reads 20 to 23 and the co-ordinator's, in full: `docs/archive/handoff-decided-2026-12.md` (round 10's too). The main ones:
- **Two groups:** they add plays and move none; under 12 s is not told; an even divide is told with no main team named; after its
  own split has ended a group is a new play; added splits are not judged yet.
- **Join or collapse:** a defender already home when he turned joins; one up from the base res counts once 12 s with the defenders;
  any other comer follows R-441's numbers.
- **Splits** end when their players leave, die or are reached, never because the main team's name moved.
- **Double runs:** a second runner who hands the flag to the capper makes a single run; "home all along" is the capper's whole carry.
- **When a split left:** the chase runs to R-1092's end, and every defender's turn is stored.
- **To show him on the marking page:** OG v Dz 2:30 to 3:40 (https://tolkano.com/match/1792254371440225), Men v Apes 5:10 to 5:55
  (https://tolkano.com/match/1793999153370610), hdm v Men 16:22 to 24:58 (https://tolkano.com/match/1792268622438647).

## Cautions
- Men v Apes (149fbdc6): Tolkano runs 12 s ahead of our clock (19 of 19 deaths line up); its times are given him in Tolkano's. Other games: ours is Tolkano's.
- His word, 12 Dec: Frozen Isle and Isle of Wurms are not played until February or March 2027; a Train batch then brings
  back their first-minute errands (PLAN 12). Warrior's Isle and Burning Isle matches can be pulled now.
- Pool-hang launcher under Python 3.14 (checklist 5). Review key: f1-5317-13 set aside (R-527). Fetch before every push.
- Main's `data/model/plays_digest.json`: a Train batch holds the plays to it; made by round 11's trial 49544454678 (1,009 matches).

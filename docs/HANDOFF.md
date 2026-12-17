# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", puts every item open for him below to him, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
- **Crew v hook, 3:46 to 4:18** (https://tolkano.com/match/1789843568188128): Crew's 8 Monk, Warrior and Monk 4 chased hook's split home; by 3:45 hook's split is home or dead, and the three are still around hook's back door. The Warrior and 8 Monk hit no NPC;
  Monk 4 hits some from 4:06, from the stand. Is Crew a) a split, or b) still chasing? Recommended: a), the chase is over once hook's players are home, as Dz's five at hold v Dz 18:04 (https://tolkano.com/match/1791663966877101), which he calls a split. Asked 16 Dec.
- (His review of the tested results belongs to round 14: not raised until round 14 begins, PLAN item 13; his word, 16 Dec.)

## How to read this
Rewritten each session; under 80 lines and 6,000 characters below the starter block. Then `docs/WORKFLOW.md` (its build checklist) and only
the notes named beside your item; plan `docs/PLAN.md`; rulings `docs/RULINGS.md` (search it; a mark at a ruling's start
says it was changed). Notes folder (private, local): side-session-notes/local_6bcc234e-4f57-4447-8ac5-71061502f257/.

## State (2026-12-16; rulings to R-1234, SO THE NEXT RULING IS R-1235)
- **Round 11 is on main** in one piece (`r11-landing` bf8865b1, R-898; his yes, 15 Dec): the flag set-off and second runners, a
  team's second group told as a split, joins and collapses on the whole defence, splits that end only when their players leave, the
  defenders' record, when a split left, doors and ways, NPCs balled, flag records. Built: ENGINE_NOTES 59 to 64.
- **Checks:** Development check 49544391833 green (82 matches, six flag plays moved, each R-1211's). Trial 49544454678: green over 1,009 matches, 60,937 plays.
  No Train batch (R-1055). Checkpoint count (PLAN 12): no play of either team 6.0% of seconds; of team-seconds split 50.0%,
  flag 34.3%, numbers 34.1%.
- **Four Classic rows are owed:** p8-4, 7, 11 (round 12's split work) and f1-c19f-22 (Men v NwAy 10:14, told 8 s late); the gate passes.
  A branch merges main before its next Development check, or those four show as failures.
- **On main from round 12: the archer mend** (his yes, R-1226; ENGINE_NOTES 39): pit or outer by the archer's own number; Solitude's bridge archer is a pit NPC. Check 49813267554: no play moved, 11 split defence
  verdicts changed, gate passes. Both need the prepared data built again (`cache.py warm`).
- **Also on main: the stored facts** (his yes, 16 Dec; ENGINE_NOTES 65 to 70): a fight's parts, Lord damage on plays, a flag in hand, the added splits' ways. Check 49828507058: no play moved; nothing reads them.
- **Round 12's numbers and split piece is on main** (his yes, 16 Dec; `r12-landing` 8abc429d merged as 9900e798; ENGINE_NOTES 72 to 74): 7,220 plays to 7,128; runners
  counted back (R-1230, R-1231), a count's own second and reason (R-1228), when a player turned for a split, the Mesmers' names. Check on main 49936908483: the same plays as
  the branch's, the gate passes. `r13-cut-test` (a tool) is on main too. The prepared data has to be built again (`cache.py warm`).
- **The runner who holds the stand is on main** (N5; his yes, 16 Dec; R-1233, R-1234; ENGINE_NOTES 75; check on main 49947200959).
- **Two more stored facts are on main** (his yes, 16 Dec; ENGINE_NOTES 76; check 49954349732: no play moved): when a runner was back, and each player's fight every 2 s.
- **Left of round 12** (R-1214; in order in PLAN 8, "What is left"): the Lord push, the rest of fights
  (R-1212, R-1213), round 11's leftovers (counted 16 Dec, none ready to build). Not this round: the push on the flagger, the collapse or join word (his marks on a new Situations set first).
- **Standing chats:** the eight are up (16 Dec; WORKFLOW, "The standing chats"), named "Opus builder 1" to "4", "Sonnet counts", "Fable analysis", "Fable builder", "Fable discussion".
- **The price fit's preparation is on main, switched off** (ENGINE_NOTES 71; check 49864895335). Both price runs are read (`r13-price-runs.md`, `batch-read-31.md`).
  The fit waits for the Lord push (R-1055). `r13-fit-switch-on-trial` never lands.
- **Hypotheses:** one Opus lead (R-1144, R-1145); batches 1 to 11 in RESULTS, batch reads to 8 filed;
  lane W's queued (TEST-QUEUE 2d).
- **Replays:** 111 fetched, not trained (R-901). **Fit:** batch 18; no Train batch before the price fit (R-1055) or his word.
- **From round 9, still waiting:** Reading checks fa53, fa54 (R-452); fa48 s3, s4's checks (Fable);
  `round-8` and its five branches kept until he has marked round 9's first report.

## Round 12: decided by Claude so far (his to overrule, R-899; in full in the same archive page)
- One player has turned for a split from the second he leaves his team's fight. A plain error is mended before the price fit even where the score is only "no better".
- Weakness removed counts as "clean, other"; a numbers row's every count carries its own reason; Lord damage in the 30 s after a play is never added to it.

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
- Review key: f1-5317-13 set aside (R-527). Fetch before every push.
- Main's `data/model/plays_digest.json`: a Train batch holds the plays to it; made by round 11's trial 49544454678 (1,009 matches), before the archer mend: the next trial makes it again.

# GvG Info: handoff

## Start a new chat (this block stays at the top of every rewrite, outside the size limit)
Start one coordinator session (Opus, in the desktop app, from the local clone) and paste:
`Coordinator: read docs/WORKFLOW.md and docs/HANDOFF.md, check GitHub and the linked sessions, then tell me where things stand.`
The coordinator renames itself "GvGInfo CO-ORDINATOR", reminds him of every item below he has put off, and starts
and briefs the lane sessions (`docs/WORKFLOW.md`); he starts no other session himself.
"Open for Denning" comes next, always second: every item that waits on him, set out in full (R-329).

## Open for Denning
1. **Set 3:** nine situations to mark on the site (1 to 5 and 7 to 10).
2. **hold v RACK 10:54-11:06 (f1-d492-27, the last failing row; fa29-read-9.md c):** was hold's Water Ele ever on the
   split? (a) never, three players throughout (recommended: 7,100 to 8,500 away); (b) yes, say how. The fights switch
   goes on after his call.
3. **His round 6 tables** (`docs/opus/round6-tables.md`, sent 9 December): to read; any row he would mark.

**Answered 8-9 December, late night:** read 1's and read 3's questions: R-1105 to R-1110 (2139f5f9, 7025f318; round 6
closed, the rebuild is round 7); read 6's question, option a ("12s is way too little to do anything"): R-1111; read 8's Men v RACK 16:50, option a, in the key (f1-45cf-34) (e468748d).
**Answered 8 December, late night:** One v ohno, "gaining", item 5's design Q1 to Q4 and his notes on what a run, a
double run and a wait cost: R-1096 to R-1104 (6470f9f6). **Answered, kept for reference:** Fable Analysis 28's batch 1 (8 December night: R-1093, R-1094, R-1095; situation 6
into the review key in his words; round 6's list). The plays file's store (built and merged, fd624878). Batches 5 and 6
(7-8 December). Earlier answers: R-1055 to R-1090 (search RULINGS); the fuller list is HANDOFF at 32aea2ba. Parked by
him (6 December): the old marking list, the last minutes' view, the team report's 13 points. Not blocking: one more
commentary, a long eight on eight to a Lord push or 28:00.

## How to read this
Rewritten each session; under 80 lines below the starter block. Then `docs/WORKFLOW.md` and only the notes named
beside your item; plan `docs/PLAN.md`, `docs/fable/DIRECTION.md`; rulings `docs/RULINGS.md` (search it).

## State (2026-12-09, small hours; rulings to R-1111, SO THE NEXT RULING IS R-1112)
- Main ef228b61: round 6 merged (trial 48212458658 green; plays differ in 0 of 1,010 matches; 322 Classic): the fights
  by who fights whom behind GVG_FIGHT_BUILD (off), the stored flag facts, kill_terms' strength gap and monks' death
  penalty, `facts3.split_space` (read on to R-1094's direct merge). Review key 322 Classic (7025f318). Numpy pin kept,
  judged at the next trial (group c pinned on two machines; 3 of 18 files differed by 4.7e-14). Fit of record batch 18;
  no Train batch until the price fit (R-1055). Rulings R-1096 to R-1110 filed (8 December night).
- His round 6 tables: side-session-notes/local_6bcc234e-.../round6-tables.md (monk ratio table with Fable 29's marks,
  H2/H12, seven on seven against eight on eight inside one match); the 7 on 8 rates are item 3b, not built.
- Round 7 = the main-team rebuild (`docs/fable/fa29-read-3.md` b, as amended by reads 4 to 7), Fable builder
  local_864b2982: branch r6-rebuild c96d54eb (Step 2 built: the second read by his rule R-1110 under `_followed`,
  `fights_now` stored; switch on 319/3, selfcheck 0); traces T1 to T4 with Fable Analysis 29 (read 8 coming). Step 1
  and read 6's five principles withdrawn (reads 6, 7). Steps 4 to 8 follow (main team, split end by the direct merge,
  the answer by R-1093, numbers in every fight, figures made again), then one trial and his marking.
- Sessions: co-ordinator bk4-coord (local_132540b2); Fable Analysis 29 (local_0522d159, reads fa29-read-*.md, filed
  under docs/fable/ through read 5); Fable builder local_864b2982; Opus spares local_f7c95aca (did round 6's close),
  local_af39f033 (did item 2b and R-1110); Fable spare bk3-fa-2 local_e020b784. Notes folder:
  side-session-notes/local_6bcc234e-4f57-4447-8ac5-71061502f257/.
- Branches kept: r6-rebuild, round-6 and r6-* until round 7 merges, r5-*, py314-switch, the data branches.

## Next
1. Fable Analysis 29's read 8 (the traces; R-1111 from his answer "12s is way too little to do anything", option a of
   read 6's question), then the first mend of `_followed` by the builder, 319/3 the floor.
3. His round 6 tables to him (done 9 December); Fable reads them with the next batch.
4. Set 3's marks read by a Fable Analysis once he has marked.
5. Before the fights switch goes on: review.py taught to score the key's `fight_checks`; run it with PYTHONUTF8=1.

## Cautions
- Review key: f1-5317-13 is set aside under `set_aside` (R-527); re-filing set f1 with `review.py file` would bring
  its Classic grade back. f1-45cf-32's checks rewritten to the new reading.
- Relay Fable's reads and designs to him whole, never a summary.
- Local tests run on Python 3.14 (`py -3.14`, PYTHONUTF8=1); the PC's default `python` is 3.12. `moments.py all`
  hangs after 16 matches on Windows; rerun in rounds with a timeout. Never print or decode a sealed field. No engine
  change on main piecemeal (R-898); a chat changes only its lane's files (R-900). Fetch before every push.

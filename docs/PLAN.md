# GvG Info: the plan from here

**Approved by Denning on 2026-11-30 (R-897 to R-905); the rounds from 10 on are his order of 14 December (R-1190 to R-1192).**
It takes the place of "Steps" and "Build plan from here" in `docs/REDESIGN.md`, whose "Family 4" and "What waits" stand.
Replaced in place as rounds finish: the state of each round is in `docs/HANDOFF.md`, never here. Finished parts are word for
word in `docs/archive/plan-rounds-2026-11.md` and `docs/archive/plan-cut-2026-12.md`.

## 1. The output is the match report
The match report is what GvG Info is for. Everything else (the families, the tests on unseen matches, the cards, the
review pages, the model page) is machinery, and it matters only where it makes a report better or more correct.

**The test of any job:** which part of a report does it add to or correct? A job with no answer is not built; if it
may matter later it goes under "What waits" (`docs/REDESIGN.md`).

What is read for each part of a report, and what is not, is the coverage grid (section 12).

**What a report says of a decision** (R-944, R-956, R-962, R-984 to R-988, R-990). *What happened:* the chance of
winning before and after each key moment, always shown. *From round 2's checkpoint* (R-990): each decision is told in
R-962's form, read at the time he set for its kind (R-984): the guild's result, the usual result of the same call in
like spots, the best other answer, then either team's faults; he marks them on the team report. They are shown only
once R-947's check (do the faults found explain the gap between a result and the usual one) and the gate (R-956: does
the usual result of a call hold on unseen matches, how far off, which way) have landed. Where like spots do not stand
round the spot the usual result is still given and the gap is not said (R-988). Round 3 measures the like spots'
weights and their limit (R-945).

## 2. Work goes in rounds
A round is one bundle of changes, one checkpoint and one marking. It replaces the loop of a question, a ruling, a
build and a run for each small item.

1. **The round's list.** What the round adds to or corrects in the report, put to Denning once, as one list.
2. **Building, in lanes** (section 3). Every change is checked on the small set of games (82 matches, about 7 minutes)
   with the review key. No lane reads every match.
3. **The checkpoint.** The lanes are merged on the round's branch. One trial on GitHub reads every match; if the gates
   hold (his Classic rows, the known truths, the plays as expected) the round is merged into main and one Train batch
   runs, which also adds the fetched matches once he has given the word (section 6). At most two full passes a round,
   both on GitHub, none in a chat, none between checkpoints.
4. **The reports.** Five games, chosen for variety, are exported from the checkpoint's run.
5. **He marks once, on the report itself:** each moment right, wrong or missing, with his words, and any moment the
   report left out.
6. **His marks are the next round's list.** A Classic mark goes into the review key as now, and stays a test.

If the merged trial fails, each lane's branch is tried alone on the small set to find the change at fault. That is
the cost of bundling, and it is paid only when something breaks.

## 3. Lanes
A lane is defined by the files it may change: a change to a measurement file moves what the engine reads from a replay; a
change to a report file or to the site moves nothing. The lanes, their files and who builds them are in `docs/WORKFLOW.md`,
"Who does what". The rules that make it safe:
- A lane changes only its own files. What it needs from another lane goes on that lane's list in the handoff, never built
  across the line. Each lane has its own branch, cut from the round's first commit.
- Only the Reading lane can move the plays, so the checkpoint's comparison of plays tests that lane alone; one piece a round
  moves plays (R-1070).
- A change to the foundation (who counts in which fight, the numbers record, the zones) moves every kind of play. It is the
  Reading lane's alone, and is named on the round's list.

## 4. Who decides what
- **Claude decides the small items and lists them:** cut-offs and thresholds, wording, technical choices, the order of
  work inside a round. Each is one line under "Decided by Claude this round" in the handoff, shown to him with the
  reports. He overrules any of them by saying so, and what he says is a ruling.
- **Put to him before it is built, on the round's one list:** what the round holds; a new kind of play or a change to
  a definition he has ruled on; anything that cannot be undone (data removed, his marks written over); anything that
  spends much (a full pass outside a checkpoint, another Fable lane).
- **His rulings stand.** The register (`docs/RULINGS.md`) goes on, for his rulings only. A ruling still overrides
  Claude's reasoning.
- **He marks only at a checkpoint, and only on the report.** Nothing he has marked is reworded or read again between
  checkpoints.

## 5. The four remedies (now working rules in `CLAUDE.md`)
Every job names the part of the report it adds to; the small set for every check, a full pass only at a checkpoint; small
items decided by Claude and listed; marking and the polishing of words wait for the checkpoint.

## 6. In the background: new matches
Fetching stores a match's replay and changes no figure; training counts it. A stored replay counts only once a Train batch
with "add batch" = yes has taken it in (`data/model/counted.json`, `common.taken_in`; R-901); until then no run reads it, a
trial included. So a round's trial shows the round's changes alone, and the Train batch what the new matches move. "Fetch
replays" runs on GitHub, up to 500 a run, in the same queue as the Train batch; the henchman check follows each fetch.

## 7. Round 0
Done (the archive page above).

## 8. The rounds after it (each round's list is put to him at its start)
Rounds 1 to 11 are done (`docs/HANDOFF.md`). Their lists as set out on 30 November and
1 December, and his answers of 30 November in full, are in `docs/archive/plan-rounds-2026-11.md` (moved word for word
on 13 December 2026, R-1146). What still binds from them:

**Family 4 in three parts** (amending R-889, which held everything for one bundle and one rebuild; R-908 moves its
second part). It is three unrelated things: fixes to known wrong readings (round 1, since they show in reports now),
the reading of the game plan (round 4, R-955), and advice on game plans (round 5, when there are matches enough: a
turtle is rare and reads "too few to call" today). Its hall decisions and the rest of "Family 4: what it is to hold"
stand as written.

**The plan from round 10 on (R-1190 to R-1192; his order of 14 December 2026, agreed in the Fable talk on next
steps).** The rounds are an order, not walls: anything that can run in parallel does, and each item lands when it
passes. Round 11 is on main with no row owed.

*Round 11, the foundation: on main (15 December).* Its five items as set out, word for word: `docs/archive/plan-cut-2026-12.md`;
how each is built: `docs/ENGINE_NOTES.md` sections 59 to 64. What still binds:
- **1. The flag set-off** (R-1199, R-1210, R-1211): read as the act of leaving his team for home, never the pace of a walk. His 63
  flag rows keep their seconds.
- **2. Two groups** (R-1190, R-1202, R-1205): an added split is its own record; a play already told is not moved by it. A player
  home for his flag while a split is in his base is told as joining.
- **3. Doors and ways** (R-1195, R-1196, R-1198): where a team is going is identified only; comparisons are the hypotheses of
  item 13. Halls without a collapse route keep R-385's stand test.
- **4. NPCs balled** (R-1200, R-1201): Dervishes only, a knight or footman among the NPCs.
- **5. Flag records** (R-1207, R-1193): identified, no card and no verdict.

*Round 12, what decides games.* Building goes ahead, its leftovers from round 11 included (R-1214). One piece at a time moves plays
(R-1070); whatever only stores facts runs side by side. Items 6 and 7 are as settled in his talk of 15 December (R-1212, R-1213).
6. **Fights** (R-1197's ten parts, R-1213's fight). One fight for as long as the kind of game stays the same: both teams keeping
   eight; 7 v 7 with neither capping the first flag; a flag game at about 7 v 7, each run's figures kept underneath; 7 v 7 with a
   solo split and its defender. A new one when it changes: a split of several leaves, a collapse, a wipe and base res, the Lord
   push. Small split fights are stored and shown only where something happened. With it the terms it was fought on, the dying player's
   own play and all three kinds of kill attempt. In stages:
   - *The count is done* (15 December, batch read 25; notes `r12-fights-count-3.md`): his stated test, a death answered by a res does not
     end a fight (R-1204), holds. It failed on ends he never gave (the four stretches are the engine's own even rows, so they cannot
     test a fight's edge) and on two cuts not on his list (the flag game starting, a base res with no wipe). So no fight is stored and
     no fourth reading of its edge is built. Stored instead: the ten parts; who stands with whom each second and why the others are
     away; and the marks a cut could be made at, his four (a split of several leaves, a collapse, a wipe and base res, the Lord push).
     Falling back is a mark, not a cut: "keeps falling back, but other than that, it's a straight up 8v8". The default cut is his four
     only, untested; it is tested when the report opens, on about twenty stretches he has never been asked about, put to him with no cut shown.
   - *To count, then build:* a wipe as a stored fact (nobody of a team alive; today 4 of 5 are missed); the seconds a runner is truly
     away, in place of the flag run's window, wherever a reading asks whether somebody is out running.
   - *The ten parts stored as events* with their second, their player and the linked group he is in that second, one session a file, so any stretch is a sum. A part with too
     little in a short fight is told as events, not a rate. Where a fight is cut is the report's setting.
   - *Damage prevented by the second* (he needs it over each fight): first whether gvg.report gives it by event or time; if not, our
     estimate from the replay (the prot on the target, the hit that landed), checked against gvg.report's match totals and its
     recaps (R-707). A blocked attack counts as what that player's attack usually hits for, its 36 kept beside it (R-1215).
   - *The usual of the top third of players* by bar, by category of build faced where that matters, after every part is stored.
   Out: the runner's half of positioning. Left for now: R-1197's list.
7. **The Lord push** (R-1184 to R-1187 as amended by R-1212, R-1181). It replaces the last minutes' view and the 50 Lord lines in 31 games.
   - *Found loosely* (moves plays, takes its turn): a game still open late where a team sends players to stay in the other base; a
     late kill by a team already winning is none. "Still open" needs one reading, Claude's to settle. Checked on his twelve games as
     there or not there, never to the second. Dz v Crew 21:52 reads as one (Fable's reading, his to overrule).
   - *Stored on it* (moves no play): whom each team sends and keeps, counted from setting out, as a list of sends; pit NPCs up, death
     penalty, players alive, the Lord damage lead; the focus on Lord damage against trying to kill; the stops of R-1181; how it ended.
   - *Lord damage and the kill on the ordinary play that got them* (R-1185): small bookkeeping, checked on chic v DUM 17:40
     (https://tolkano.com/match/1794971825434860) and Fun v hold 11:33 to 11:37 (https://tolkano.com/match/1792258899531919).
   - The three pit figures measured again (R-873). End rows of the key (batch read 11 s2), changed when this is built and not before:
     p4-10, p4-11 and p4-12 to the play for 28:00; f1-d492-63, p4-4 and p4-8 get new checks from R-1187.
8. **The price fit's preparation**, so round 13 is the fit itself: DIRECTION's "for the next fit" lists (the faults,
   the inputs to try, the price's parts by rule), each row's Usual and Faults joining after the fit (R-1171).

*Round 12, the order of what moves plays* (batch read 26, 15 December; one piece at a time, R-1070; items g, h and o below sit under it):
- **On main, 16 December** (`r12-landing`; check 49936908483; ENGINE_NOTES 72 to 74): A2 below in its final form with M1, M2, N2, N4, S2 and the Mesmers' names. What follows on them is how they were reached.
- **What is left of round 12, in order:** (1) N5 below, done; (2) two stored facts, done (16 Dec, ENGINE_NOTES 76): when a runner was back, and each player's fight by the step,
  from which who left a fight can be counted (a Sonnet job, no run); (3) the Lord push, item 7, which the price fit waits for; (4) the rest of fights, item 6; (5) round 11's leftovers below (d, h, n, o and what the 16 December counts left of the rest; c, k and l are done, 17 Dec, ENGINE_NOTES 77, 78), with the owed rows p8-7, p8-11;
  (6) with (4), since they are how a fight's count opens and gives its reason: Men v NwAy 10:14 and the wrong wordings of ENGINE_NOTES 73 and 75, each tried alone on 16 Dec and dropped (notes `r12-numbers-faults.md`, read first: a kills stretch opened only by a counted man's death runs rows together, hold v RACK 0:20; a man dead for one reading gives his reason to the whole count, Men v Crew 5:58; a stored hold of 3 s is called a stay, NwAy v Men 0:12). **After (4), since they read which fight a player is in:** the collapse or join word (its meaning is settled, R-1222, R-1224, R-1225, R-1227, R-1229; no marks asked of him before a build; first the table of who left a fight, from the stored fight by the step), rows 149f-10, 427c-6, 149f-33, and item o (RJT v RACK 7:26, 11:54). The count of batch read 30 is in: 1 of 229 pushes is on a flagger who defends at home, dropped.
- **A2, the numbers mend** (`r12-numbers-second` 6bcbc27f; on main with the piece above): each told count carries its own reason, read over
  that count's seconds; a death is a death in the record, not one reading of 0% health; a wipe stays told as on main. Brief: the read's section 5.
  Batch read 27 (16 Dec): no part of it lands yet. Both teams' men away are set against each other and what is left over is the reason (R-1228); both teams' runners
  counted back is counted (notes, `r12-numbers-count-4.md`): a fight level then is the flag run's and no numbers row, the row he had marked correct included (R-1230). Anyone within 800 of his base spawn is read as a runner: a fault to mend first.
- **Next, the two moments under all three (batch read 28, 16 December; notes `batch-read-28.md`), stored as facts no play reads:** M1, who is each team's flagger by the
  second (`moments.py`, new branch); M2, when and from where a defender coming to a split set out, both teams by one reading, asked before "is he home" (`jobs.py`, on
  `r12-turn-second`). Beside them two counts, no code: A, the push again with a run in past their players only dating a turn for the pit, a pit NPC or the back door, never making
  a split itself; N, the runner fault and the numbers tables again. Then the collapse or join word is counted on M2; then the readers one at a time, all landing together on his yes.
  In (16 Dec): M1 `r12-flagger-second` 31add0d4 (HC v Men 20:00 starts 13 s late, R-1156), M2 `r12-turn-second` a7166ee0 (every example holds), A (against his split at Men v hold 17:01),
  N (Men v NwAy 10:14 starts 8 s late). His word on these issues alone, no standard for later builds: "let's not break the good to chase perfection"; the two big faults, mended first, are anyone near his own spawn read as a
  runner, and a player still a runner 60 s after his pickup though the flag has left his hand. The rest may stay as it is.
  **Batch read 29 (16 Dec; notes) sets what is left of the round:** the numbers rows ask M1's fact who is a runner, which closes both faults with no figure, and the cut between kills and players away reads
  R-1228's leftover (N3, a count in memory, then N2, the round's one piece that moves plays); M1b (an earlier start for a man home for his flag, R-1156) was counted and stopped: it breaks hold v RACK 10:52 (R-548) and makes flaggers of men defending at home, so M1's fact stays as it is, HC v Men 20:00 to 20:13 a listed miss. M2 lands as a stored fact. Not built this round:
  the push on the flagger (it would turn his four right rows at Men v hold 17:01) and the collapse or join word (its test is his marks on the next Situations set, comers to a split). A table of who really left a
  fight is owed for that. The round lands in one piece on his yes: M1, M2, N2.
  **Batch read 30 (16 Dec; notes):** N3 stopped (the cut on R-1228's leftover moved hold v RACK 16:18 and hook v hold 20:04), so N2 is the runner test on M1's fact alone, the cut untouched; Men v NwAy 10:14
  then starts 10:22 (owed, said at landing). Later, count first: a stretch from kills opens only on a death of a man counted there (R-557, R-552). Asked of him: whose is a team short only by its runner
  walking back from his cap. After N2, one count: main's pushes on a flagger who is defending at home.
  N2 is built (`r12-numbers-build` 70cdbfdc, with the Mesmers' names), and R-1230 was found built nowhere: of 18 new fights read, 10 are short only by a runner. N4 builds that rule and lands with it.
- **N5, the runner who stays to hold the stand** (R-1233; on main, 16 December, ENGINE_NOTES 75): three of the 38 walk backs are a man holding the stand against their flag; he is set one for one against their runner, and their flag run's record says he was met and held. After the hold a short-handed fight is a numbers row like any other (R-1234).
- **S2, when one player turned for a split** (on main, 16 December): from the second he leaves his team's fight for it; a team's turn (R-508) is untouched.
- **Collapse or join, by its aim (R-1222).** "Who turned first" goes (`jobs.split_plays`, the change rows; ENGINE_NOTES 13). Step 1, before any build: every
  collapse and join he has marked, with the numbers sent, defenders already there, the way taken, and whether they go at the split to kill or catch it or stand with the
  NPCs to hold the pit (R-1224: that is what tells them apart). The count is done (16 Dec; notes `r12-collapse-aim.md`): no measure alone tells his marks apart, but what was given up at the main team and whether the way
  taken cuts the split off were not measured as he now says them (R-1225): next, before any build. S2 is held and read again against this. After the push on the flagger.
- **A push or a split (R-1216), in place of S1a, S1b, K1 and K2 as they were set out.** S1a, the cut by place, failed and stopped (`r12-divide-count.md`): it was one more rule for a main
  team's name, tested on marks he says call some pushes splits. No further form of that rule is built. The next read starts from R-1216: what a group is doing (pushing along the flag path,
  or sent for NPCs or kills), with no main team needed. Fable first sorts his marked front-door rows against R-1216; only those it cannot sort go to him, on a page. He sees one
  table against his marks, set 7 and his rulings before any build. The table (15 Dec) failed as
  two one-second triggers: one back-door control row of 20 read as a push, and NwAy v hook 0:16 turned in both. No form of it is tuned. The unit is a whole visit, read
  by its way in, where it stood and what it threatens (the run, the pit, the players in front of it). His marks on Situations set 9 decide: **they confirm it** (marked
  15 Dec, R-1219): what is built is a push on the flagger against the rest (split or main team pushing for NPCs, not told apart further), over each visit. Set 9 holds only two pure
  pushes on a flagger in 18, so calling everything a split would pass 15. The engine today tells all 14 plain splits as splits
  (firm Classic rows now) and fails only the pushes on a flagger, which it calls splits; the build is that one mend and moves nothing else: thirteen more plays near a flagger are marked (set 10, R-1220): the engine has 3 right,
  5 in part, 5 wrong, nearly all a push told as a split. The build's test is first on all 31 marks: front door, their flag in play, until it goes for the pit NPCs, from inside or at range (R-1221). Step 0, the archers read
  pit or outer by their own number, is done and on main (16 Dec, R-1226; ENGINE_NOTES 39). The push on the flagger itself still waits: its test on the 31 marks held 27, missed HC v cope 4:25, Men v RACK 3:10 and NwAy v Men 13:17,
  and had HC v cope 1:40 in part (notes, `push-flagger-test.md`), so nothing of it is built; the two HC v cope plays are answered by R-1227, which the next design starts from. Who is on a split and who defends it come after. What the defence owes each kind is R-1218: none sent back for the pit NPCs against a push on the flagger. hold v Dz 18:04 (Dz's five by the back door, untold) stays its test.
- **Stored facts: on main, moving no play** (16 December, his yes; Development check 49828507058; ENGINE_NOTES 65 to 70): damage prevented; interrupts, cleans, reses; spikes,
  damage, healing, energy; the Lord damage and kill on each play; the added splits' ways (item b); a flag in hand (item a). Nothing reads them (R-496). Lord damage in the 30 s after a play
  is kept apart and never added; the team's turn is the clock (R-508; answers item n). The facts of a Lord push are a function nothing calls until the push is found (item 7).
- **The Mesmers' names (on main, 16 December):** the naming looks for "Dash" and the record says "Dash PvP", so two Mesmers are swapped in 10 of the 82 games; the mend renames 45 players
  in 30 games and goes with the next piece that moves plays.
- **The price fit's preparation** runs beside it and moves no play (`r13-fit-build` bf7cb4f6; the read's section 7): a plain error is mended even where the score is only
  "no better", both fits scored on the same readings, those before the result.

*From 17 December (ENGINE_NOTES 77, 78):* on main: a flag run told while the other team is held in, items c, k (the stored late double) and l. Left: a wrong stand-off record told by no play (hold v hook 8:32); 19 of 884 captured flags with no run told to their cap
(`r12-run-held-in.md`), three of them a held-in team's own run; **item d, counted:** 38 flags lay twice or more before they were run in, 12 told as one run, 25 by their last stretch alone (`r12-res-runs.md`); no build: a flag brought part way to the front door with no serious attempt to cap is no run
(R-505), which the count did not ask; cope's Warrior, cope v hold 8:06, reads the same (Claude's reading).

*Counted on 16 December, before any build* (notes `r12-split-back.md`, `r12-leftover-counts.md`; the items below stand corrected by this):
- **g, when a split player is back (R-502's clause): stays as it is.** R-1094's measure in its place breaks four Classic rows and his examples at HC v Team 13:20 and Men v hold 10:40, and does not give his two at RJT v RACK 12:26.
- **f, ohno v One: stays told from 11:54.** Keeping two players left behind as a split gets it right and adds four wrong plays of seven (Book v hook 13:06, https://tolkano.com/match/1793213287633406; NwAy v SKT 23:44, https://tolkano.com/match/1789675588805767).
- **p8-4, hold v Dz 18:04: closed** (R-1236): still the chase, and not critical. No further work on telling a chase from a split.
- **Spirits are counted as enemy NPCs: mended, on main 17 December (ENGINE_NOTES 77).** As found by him (R-1236): `Moments.npc_hits` takes a hit on a Ritualist's spirit for a hit on an NPC: 10,082 of 59,067 hits, in 51 of the 82 games. It feeds whether a lone player is splitting
  (R-381, "only when he hits NPCs or trades damage with a defender"), whether a player left alone on a split is busy, stand-offs, and "NPC damage in progress". To mend at its root: the hits are on the team's own NPCs only; a hit on a defender's
  spirit is not one. 22 base res plays moved.
- **p8-11** stays owed: its root is leaving their ground, and R-1134's half breaks nine more Classic rows.
- **c:** the story already tells the new door; only a decision moment's `way` in `moments.py` reads the old one (59 of 987 runs differ front for back). **j:** seven lone stays in 82 games: dropped. **i:** nothing wrong in the 82; the two known are outside them.
  **k:** 8 doubles name one man twice, all at 0:00, and `r1078` is still late at Men v Crew 11:32. **m:** 44 split plays name a door nobody stands at in their seconds: the door they came in by, kept on purpose (the
  phase's door, Men v hold 10:40); whether each entry door is right is not checked. 30 split starts have a player 12 s or more at home: read before any reader.

*Round 12, left from round 11* (counted or found, not built; notes `r12-from-r11.md`). Each is counted on the 82 first. Parts of
round 11 not done:
- **a. A flag in hand, nobody answering a cap, both flags up and nobody capping** (R-1207, R-1095): **done, stored** (ENGINE_NOTES 69). As first counted (414
  stretches of 10 s or more in 73 games; 78 caps unanswered; 81 stretches with both flags up). A record must tell a carrier held up by enemies
  from a team choosing to wait.
- **b. The added splits** (489 in 283 games): their way in and back and when they left are **stored** (ENGINE_NOTES 70); no judged job yet; 41 share a player with a split
  told at the same time. `cases.py` sets them aside (`_two_groups_split`) until then.
- **c. The door a run is told to leave by** is still the old field, wrong on 144 of 989 runs; the new record (`ways.run_ways`) is right.
  The ways on Wurms, Frozen, Warrior's and Burning have never been read on a counted game.
- **d. hdm v HC 3:46 to 4:38** (https://tolkano.com/match/1793741033246603) is told as one run, two by R-706. Two patches are in the
  notes (`r11-run-starts.patch`, `r11-run-starts-rest.patch`); cope's Warrior, cope v hold 8:06 to 9:27
  (https://tolkano.com/match/1792529820170126), may be his to answer first.
- **e. Men v NwAy 11:00** (g2-5061-missed-1, https://tolkano.com/match/1788820552239359): done, checked against the two-groups record
  (15 December). Left: the stored record has NwAy in two groups from 9:13 to 13:53, where R-1209's facts have it one group by 12:10.
- **f. ohno v One 11:26** (https://tolkano.com/match/1789837325566566) is told only from 11:54.

Found on the way:
- **g. RJT v RACK 12:26** (https://tolkano.com/match/1793779842649488): told as one player against three where he marked two. Two
  clauses are rebuilt: when a split player is back with his team (R-502's clause, by the one measure of R-1094 and R-1134), and which
  fight a player is in once he stops trading (R-519); the tests are in `batch-read-23.md` s3. Same game 4:56: the collapse he marked is told with
  nobody named, since R-488's 12 s has the Prot already there: on his marking page. With it Men v Apes 1:52
  (https://tolkano.com/match/1793999153370610), four of Apes he marked as a collapse: told as a collapse by three (Mesmer, Prot, 7 Monk), the
  Dervish as joining because he was home a few seconds before them ("a player already home joins" is Claude's reading). Both wait for the collapse or join build (R-1222, R-1224); set 8 was dropped unmarked.
- **h. 49 rows he marked right had drifted before round 11** (`r11-unchecked-rows.md` s7): sorted, then mended. The 245 rows he
  marked right that carry no check get one, in his words, never by a script.
- **i. Two pushes told wrong:** Book v hdm 3:18 "pushed by 8" (R-401, https://tolkano.com/match/1795208410997439); chic v meow 5:46 to
  12:11 "pushed by 1" for 385 s (https://tolkano.com/match/1795507320293677).
- **j. A lone pusher who stays** and is told by no split play (28 rows; count first).
- **k. Doubles that name one player as both runners:** 93, all but two in the opening. The stored `r1078` still calls Men v Crew 11:32
  late (https://tolkano.com/match/1790979575895112).
- **l. A base res read as a res where he fell** (`fell_rose`; count first); then the exception made for RJT v RACK 12:28 goes.
- **m. Doors:** a split's door name carried over from its last one (OG v cope 23:30, https://tolkano.com/match/1792268603691382); a
  teleporter step missed (옷옷옷옷 v RACK 8:15, https://tolkano.com/match/1792262302849712); 22 stored split starts at the players' own door.
- **n. When a split left:** whose turn starts the clock (the last defender's, as built, or the team's) is settled before anything
  reads it.
- **o. RJT v RACK 7:26 and 11:54:** he marked both the split and the player-down play right; only the split is told now. Set 8, which asked it, was dropped
  unmarked (his word, 15 December: "do it again after the next engine build"). The new set then asks this, and one fight or two (OG v Dz 2:30, Men v Apes 5:10),
  if still unclear, beside what the build changed.

*Round 13, the price.*
9. **The price fit and Train batch** (R-1055: one fit), taking in the fetched matches. First mend every input read off a bar seen over the whole match
   (a res in hand, `no_res_dead_diff`: they see the future; ENGINE_NOTES 71).
   Batch read 31 (`batch-read-31.md`), before round 12 lands, no engine change: the cut test as a script on GitHub (an input at t read from the record cut at t is the same; every input);
   three Sonnet counts (the share of `no_res_dead_diff` in the price of record; who carries a res, by line and second profession (R-1232, `res-carriers.md`), among those with the occasion; the price 30 s before the steps of 40+ points): **done 16 Dec** (`counts-1.md`). `no_res_dead_diff` is 33rd of 60 inputs (importance 0.037): a small fault, for the fit. With the occasion to res, a hard res is seen on 77% of mids with Ritualist second, 75% of Mesmer/Monks, 69% of fronts with Ritualist second, 39% of paragons, at most 1% of everyone else. Steps of 40+ with no death near are only 6; after the 450 of 15+ the gaining team is priced 59% and won 54%. Not done: who left a fight; it needs each player's fight by the second stored, which no file holds. Price faults' C1 is withdrawn.
   **The cut test, done 16 Dec** (`r13-cut-test` 146ab78c; `r13-cut-test.md`; batch read 32): besides the res, a pit's place is worked out from this match's hits on the Lord, so it knows at 0:00 whether he is hit later (in the price of record, through the fight state). Mend: the pit from the hall's learned place, for every reading, behind `FIT_BUILD`; first a Sonnet count of how far each match's pit lies from it. One Opus job after round 12 lands: the res with `no_res_dead_diff`, the pit, the Lord's health at the second's start, read 31 D's pairs, then the cut test again. Degen laid evenly goes at the deaths model's refit. Stored facts owed to the next Reading round: when a runner was back (the flag run's record), each player's fight by the step.
   After it lands: the res read by what is seen by t and that table; the three too-kind spots as candidates (the Lord's with the push); the candidates again; then the one fit.
10. **Held results stored beside their decisions** (R-1183).
11. **The win-rate coverage map:** where the win chance moves in an average match, by kind of spot; for each, whether
    a play names it, a tested hypothesis speaks to it, execution explains it. Not built before the fit.

*Round 14, what is missing.*
12. **What a build wants** (a split build, an eight on eight build), measured from the line-up, with his corrections;
    with it the decision to split at all, advice on game plans and answering a turtle (Family 4).
13. (When round 14 begins, remind him: he reviews the tested results, wrong, not tested and too few to tell, R-1162's note, with the new hypotheses; not raised before, his word, 16 Dec.) **Review of the coverage map and new hypotheses,** from the map's largest uncovered rows and from a new commentary
    or blind set of his (the held-out test); the fifteen old figures dropped from the tactics page (R-896) as
    hypotheses; the three blind situations left of the flag proposals (when to send the first runner, no flag sent
    while their boosts land, a held team's flag) in the blind set. With them, hypotheses for doors and flag paths
    (which door or way a run, a split or a collapse takes, and Druid's, Jade's and Imperial's flag-run choices, R-1196,
    R-1198), tested on the held-out set (his word, 14 Dec: "when it comes to hypotheses, we need some for doors and
    flag paths"), and for a flag in hand and double runs: were they the right decision (R-1207). With them, pushes and splits by what the other team does about them (R-1218):
    sending players back against a push on the flagger; a back-door split that pulls back when a flagger comes home. With them, his own review
    of the tested results: the wrong, the not tested and the too few to tell (R-1162's note; his word, 15 Dec: "I will
    review the tested results with the new hypotheses").
14. **The opening on Warrior's Isle and Burning Isle;** Druid's Isle's vine seed and Isle of Meditation's top obelisk.
15. **Five readings that let held results be stored:** T6b (a run sent after a kill that puts the team up), H21-cost
    (the runner's usual run time), H57 ("held in base" on a run), the H6 cut (the monks' energy band on a numbers
    play), H34 ("push in from the stand" as a decision).

*Round 15, the report.* 16. **Report wording.** 17. **The graphs** (flag advantage and death penalty over the win-rate
graph) and the filter for the most impactful decisions.

*Round 16, the close.* 18. Fetch of remaining matches; final training if necessary. 19. Clean-up of GitHub and Claude
files; clean-up of the site. 20. The engine to a private repository, the site to a public one (GitHub's free run
minutes for a private repository checked first).

**Put off, parked, dropped, replaced (R-1192; the sweep's nine, R-1193).** Put off: the fall back (giving ground) and
with it H19; who waits at the res shrine; the openings on Frozen Isle and Isle of Wurms; breaking out of a team held
in its base (looked at again once the fetched matches are trained); footmen as a target; healing on pit NPCs by which
NPC; half-running back on a split. Parked: the query tool (`ask.py`, R-845). Dropped: how a team comes out after a
base res; the morale boost as its own execution event; chains along the flag lead (a hypothesis if he wants it).
A permanent limit: a runner killed before he picks up his flag cannot be read. Replaced: the last minutes' view, by the final Lord play. Maybe left out: the runner's half of
positioning.

## 9. His answers (2026-11-30; R-903, R-904)
Still standing: no marking again of the old pages (the Flag advice cards and the Execution rows); the five games of a round
are proposed by Claude (different halls, a split build among them, one decided at 28:00) and he swaps any.

## 10. Risks
- A bundle that fails takes longer to take apart than a single change.
- Some of Claude's small decisions will be wrong for one round, until he sees them in a report.
- Five reports a round will not show rare plays; picked moments top them up, as the Game review did.
- New matches move figures he has already seen, cards among them.
- Two Fable lanes at once spend the allowance twice as fast.

## 11. Where the rules stand
`CLAUDE.md`, `docs/WORKFLOW.md` and `docs/RULINGS.md` (R-897 to R-905, R-908 to R-920).

## 12. The coverage grid (R-913, R-958)
Every part of a report, for each team: what is read of its decisions and of its execution, what is read of the other
team's side of the same play (the mirror: each team's own entry in the team report, R-912), and the unit it costs in.
A part is on the grid whether or not anything reads it: "not read" is an answer, a missing row is not. Checked at
every round's start (below).

Each row carries R-958's four states, and a row is done when it has all four. **Time:** the time its result is read
at (his for each kind of decision, R-984, "his"; Claude's for a kind he did not name, R-984, "Claude's"; a death's
20 s, R-985; "not set" for the other execution events). **Example:** its worked example approved (R-987). **Usual:**
its usual result printable, which waits on the gate (R-956). **Faults:** its faults joined to the decision
(`cases.py usual`), which waits on R-947's check (do the faults explain the gap). Both still wait on the gate and the
price (R-1161); they join the round after the price is fitted (R-1171).

| Part | Decision | Execution | The other team's side | Costs in | Where it stands | Time | Example | Usual | Faults |
|---|---|---|---|---|---|---|---|---|---|
| Start: builds, line-up, chance | n/a | n/a | n/a | win points | in the report | n/a | n/a | n/a | n/a |
| The opening | read; account (round 1) | deaths only; its first flag as any run | read for each team | win points, flags | in the report | not set | no | no | no |
| The opening: the halls' first-minute errands (R-878): Druid's Isle's vine seed, Isle of Meditation's top obelisk (R-880) | not read | n/a | the same errand | flags, NPCs | round 14, item 14 (R-1191); the obelisk's caps read 2 to 3 s early (R-970); no vine seed in the win model (R-971) | n/a | no | no | no |
| The opening: the errands of Warrior's Isle and Burning Isle (R-878, R-879); what killing the Burning Isle sentinels is for (R-1143) | not read | n/a | the same errand | flags, NPCs | round 14, item 14 (R-1191): the matches fetched (R-901), a print when a Train batch has taken them in, then the build | n/a | no | no | no |
| The opening: the errands of Frozen Isle and Isle of Wurms (R-878, R-879) | not read | n/a | the same errand | flags, NPCs | put off (R-1192): not played until February or March 2027 (his word, 12 Dec). **Reminder: a Train batch run in February or March 2027 brings this row back** (What waits 6; R-924) | n/a | n/a | n/a | n/a |
| Flag runs: their run, run again | read; cards | deaths; saving a run (step 1) | the answer is their decision | flag seconds, flags | in the report; read at the end of its exchange (R-986); the set-off and the last second anybody could still set off read (round 11, ENGINE_NOTES 59; R-1199, R-1193) | his | yes | waits gate | built; waits R-947 |
| Flag runs: in hand, double run | the double run read; a flag in hand stored, read by no play; identified, not judged (R-1207) | as above | as above | flags | the double run read (ENGINE_NOTES 59; R-1210, R-1211); a flag in hand (ENGINE_NOTES 69); whether it was right is a hypothesis, no card (R-1207, amending R-554) | his (overcap 90 s) | no | no | no |
| Saving a flag run: a snare, a knockdown or a spell at the runner interrupted, by a team mate or by the runner himself (a player's Pin Down among them); snare or Cripple removed, and which condition the removal took; knockdown prevented | n/a | read (step 1) | the snare or knockdown landed: their good play | flag seconds | read; where each snare or knockdown on a runner landed, stored only (round 11, ENGINE_NOTES 64; R-1193) | not set | n/a | n/a | n/a |
| The runner pushed: his own defence on the pusher, each time it is ready over the push; his team's help (a team mate on the pusher, a hex or Energy Surge on the pushers: good play; none: a fault); his speed skills | n/a | read (step 3) | the pusher: a snare ready and unused while the runner got away; his time away from his team | flag seconds, deaths | round 2, built; the pusher's snare round 2, step 13a; his time away round 4 | not set | n/a | n/a | n/a |
| Positioning to play defensively: a runner or a monk who could have stood in range and did not | n/a | the monk's half: round 9, item 2 (deaths with no monk in reach); the runner's half not read | n/a | flag seconds, deaths | the monk's half read; the runner's half out (R-1197, R-1192; R-1182): a player out of his own casting range of the enemy his defensive skills were needed on (Men v RACK 3:37) | n/a | n/a | n/a | n/a |
| The way the flag is run; the route of a run (W7) | n/a (R-879, R-882); the door the run leaves its own base by is read on three halls (Jade, Meditation, Druid's); compared, too few (batch read 8) | route recorded, not judged | n/a | deaths, flag seconds | the halls' ways stored, read by no play (round 11, ENGINE_NOTES 62; R-1195, R-1196, R-1198); the door the plays tell, round 12, item c; their hypotheses, round 14, item 13 | n/a | n/a | n/a | n/a |
| A flag handed on, dropped or left lying; a flag returned; a runner dropping it to answer a split (R-923) | read (notes 17 to 19); the drop to answer a split stored | not read: whose drop, the seconds it lay, the flag lost | who came for it | flag seconds, a flag | the drop to answer a split stored, read by no play (round 11, ENGINE_NOTES 64; R-923) | not set | no | no | no |
| A push on a flagger | read; account (round 1) | deaths; the runner pushed (step 3) | the two rows above | flag seconds, deaths | in the report | Claude's (60 s) | no | waits gate | built; waits R-947 |
| Splits and their answer | read; account and trade line (round 1) | deaths; target choice (step 5); escapes (step 4) | the answer and the collapse: read as decisions | NPCs, kills, flags | in the report; two groups told (round 11, ENGINE_NOTES 60, 61; R-1190); the added splits' ways and leaving stored (ENGINE_NOTES 70), their job round 12, item b | his (60 s) | yes | waits gate | built; waits R-947 |
| Split: target choice by attempt, NPCs among them | n/a | read (step 5) | the defenders' targets on it, the same way | NPCs, kills | read; footmen as a target put off (R-1193) | not set | n/a | n/a | n/a |
| A split or a push: how fast NPCs fell against what its bars usually take (`npcpower`, R-433) | n/a | built and stored (round 8), read by nothing | the defender keeping them up | NPCs | still no, until a play needs it (R-1161) | not set | n/a | n/a | n/a |
| Split: NPC damage taken against the job | n/a | read (step 5) | n/a | deaths, the job | read | not set | n/a | n/a | n/a |
| Split: NPCs balled for a Dervish (Dervishes only, R-1201) | n/a | read: his swings on knights and footmen that landed on two NPCs or more | n/a | NPCs | stored, read by no play (round 11, ENGINE_NOTES 63; R-1200, R-1201): a ball is one swing on two or more NPCs, a knight or footman among them | not set | n/a | n/a | n/a |
| Split: escapes (snare or Cripple stoppable; archers' Pin Down) | n/a | read (step 4) | the collapse: its snares landed (good play); a snare ready and unused while he got away | deaths | read | not set | n/a | n/a | n/a |
| Split: when it left (the seconds from the defenders turning for it to its leaving) | n/a | stored | defenders chasing a split that has left: their seconds away from their main fight | deaths, player-seconds | stored, read by nothing (round 11, ENGINE_NOTES 61; R-1193); whose turn starts the clock, round 12, item n | not set | n/a | n/a | n/a |
| Split: the escape's path (the space of a split); half-running back | n/a | not read | the defenders in reach: their walked seconds to it (R-1093) | deaths, NPCs | the space stored, judged by nothing; half-running back put off (R-1193) | n/a | n/a | n/a | n/a |
| Healing NPCs and the team | n/a | one figure a team | their heals on an NPC stopped | NPCs, Lord health | read; healing on pit NPCs by which NPC put off (R-1193) | not set | n/a | n/a | n/a |
| The main fight while a split is out | read | read at 6 v 6 or fewer (step 2, R-914) | the one row reads both teams | kills | round 2, built; its sentences round 2 | his (60 to 90 s) | yes | waits gate | built; waits R-947 |
| Giving ground: the main team falls back by choice (R-1169, R-1173) | stored as fields, no call (R-1169) | n/a | whether the other team follows | ground, NPCs, flag seconds, deaths | put off, with H19 (R-1192, R-1173) | not set | no | no | no |
| Kill attempts: timing, strips, Deep Wound, pressure on monks | n/a | read | the defence's side is the death's | kills, deaths | in the report; stored as events, read by no play (ENGINE_NOTES 67); round 12, item 6, the fights (R-1197, parts 1 and 2) | not set | n/a | n/a | n/a |
| Kill attempts: the setups of the spike's skills (tier 1), on the target or on the caster himself | n/a | read (round 8; R-1141) | n/a | kills | read (R-1161, R-1141) | not set | n/a | n/a | n/a |
| A play's figures: setups, Spell Breaker, interrupts (tier 3) | n/a | not read | each team's own | energy, kills | round 12, item 6, the fights (R-1197, parts 1 and 3; R-1193) | n/a | n/a | n/a | n/a |
| A play's figures the engine keeps already (some fifty measures a side, `execution.MEASURES`, worded in `cases.py`) | n/a | read; in no report | each team's own | by measure | the fights' parts, round 12, item 6 (R-1197); their wording round 15, item 16 (R-1191) | n/a | n/a | n/a | n/a |
| Spikes saved: caught of thrown, how soon the prot landed (tactics `X4`, `X5`) | n/a | read on every attempt; told only at a death | their spikes that did not kill | deaths not taken | stored as events, read by no play (ENGINE_NOTES 65, 67); round 12, item 6, the fights (R-1197, part 2, with the prot by name and Infuse Health; R-1193) | not set | n/a | n/a | n/a |
| Deaths: why, missed prot, heal, interrupt | n/a | read | the attack's good play | deaths | in the report; the dying player's own play, round 12, item 6, the fights (R-1197) | 20 s (R-985) | yes | n/a | read |
| What became of a death: ressed when and by whom, the res stopped, or the seconds dead to the base res | n/a | read (step 13b) | their interrupt on the res | player-seconds dead | read; the res cast in detail stored, read by no play (ENGINE_NOTES 66); round 12, item 6, the fights (R-1197, part 7) | not set | n/a | n/a | n/a |
| Energy over a fight: taken, the monks' lowest | in the price: the monks' energy (R-974, R-981) | an excuse at a death only (R-666, 2) | the energy they took | energy | the monks' energy stored every 2 s, read by no play (ENGINE_NOTES 67); round 12, item 6, the fights (R-1197, part 10; R-1193) | n/a | n/a | n/a | n/a |
| A numbers advantage from kills (no family, R-557) | n/a | read (question 3, R-732) | holding a player down | kills, NPCs, ground | one line in the report; an execution event with its own time (R-957); the terms a fight is fought on, round 12, item 6 (R-1197) | not set | no | n/a | no |
| A team held in its base (R-621; tactics `P20`); breaking out of it | no decision; the break-out not read | read (the hold and its first 20 s) | the team holding it in | players, NPCs | one line in the report; an execution event with its own time (R-957); breaking out put off, looked at again once the fetched matches are trained (R-1193) | not set | no | n/a | no |
| The morale boost (taken, or given up) | read (the boost plays) | n/a | the team that denies it or takes its own | morale, kills | one line in the report; its own execution event dropped (R-1192) | his (their boost 30 s) | yes | waits gate | built; waits R-947 |
| Base res in the danger zone; who waits at the shrine | read; who waits not read | at its own second (step 12, R-907) | the team that bases: its kill attempts; whether it comes out together or one at a time (tactics `P2`) | deaths, flags | read; who waits at the shrine put off, how the basing team comes out dropped (R-1192) | his (leaving before it 30 s) | no | waits gate | built; waits R-947 |
| The Lord push, the play for 28:00 | read | Lord damage, NPC healing one figure | the defence, in the same units | aggressiveness at 28:00 (R-632, R-635); Lord health for a Lord kill | round 12, item 7: one Lord play, the final one (R-1184 to R-1187, R-1180, R-1181), its contents settled (R-1212); anything earlier on a Lord is the result of the play its players are in, whose record carries the Lord damage and the kill (R-1185; stored, ENGINE_NOTES 68); the build's tests in HANDOFF State | not set | no | no | no |
| Aggressiveness: enchantments and weapon spells on a team's own Lord (50 each, 300 under Entourage, R-634); Blind or Blurred Vision on the players attacking a Lord (a miss counts 30; R-917) | n/a | in the score; said nowhere | the defence that Blinds a Lord's attackers; the team that leaves it on them | aggressiveness | round 15, item 16, the report wording (R-1191; R-916) | n/a | n/a | n/a | n/a |
| The game plan | not read; its first piece is what a build wants | n/a | each team's own plan | win points | round 14, item 12, what a build wants with the decision to split, advice on game plans and answering a turtle (R-1191; R-955) | n/a | n/a | n/a | n/a |
| Each team's decisions and execution together | n/a | n/a | n/a | | round 2: the team report (R-912) | n/a | n/a | n/a | n/a |
| Who has the job to kill, on each side of the map | read: the kill to make as the measured kills a minute on the fight's terms, with R-1083's names as its label (R-1064, R-1074, R-1086, R-1088) | why no kill came: attempts, attackers hindered, interrupts on their monks | the same record reads both teams | kills | stored (ENGINE_NOTES 49, 50) | not set | no | no | no |
| Nothing done where a choice was open (the job to kill and no attempt; capped and nobody sent where nobody could run or there was no lead: with a lead and a player free it is a stay, and the team behind with a flag at home and a free player is keeping eight, the row below, R-1095) | read as moments | n/a | the other team's same moments | flags, kills | stored (ENGINE_NOTES 49, 51) | not set | no | no | no |
| Chains along the flag lead | n/a | n/a | n/a | flags, a boost | dropped as a reading, a hypothesis if he wants it (R-1193) | n/a | no | no | no |
| What a decision did to the numbers in each fight: a flag run, run again, a double run, a split, the answer to a split (R-1082, R-1084) | recorded: for each decision, the bodies, attackers and ratio in each fight over its own window, what teams usually kill on those terms, what it bought elsewhere | where the terms gave a kill to make and none came: why no kill came (round 4's record) | the same decision on the other side of each fight | kills, deaths, flag advantage, NPCs | stored (`decisions.py`, ENGINE_NOTES 51) | the decision's own window | no | no | no |
| Keeping eight: the flag given up for the fight (R-1095, R-1087), in three forms: the team ahead stays (eight against seven); the team behind does not run; nobody caps first (zugzwang needs both flags ready to cap) | the stay read (R-1151, R-1165); the two other forms not read | kills made against the usual on those terms; their monks' energy at its start and end | the team that runs seven on eight, or gives up the boost | flag advantage, kills, a boost | the two unread forms (the team behind does not run; nobody caps first) counted only, round 12, item a (R-1095) | its own length | no | no | no |
| The flag brought into a fight: carried in on a weapon character, handed off, or dropped (R-1085; R-1086, his working view) | recorded (ENGINE_NOTES 51): three branches, each a trade, none a fault | no fault for the kill not made while he carries (R-1085) | the kill to make it gives or takes from the other side | kills, flag advantage, a flag | stored, with who brought it, whether a hand-off was open and where it was put down (round 11, ENGINE_NOTES 64; R-1085) | to the cap, the hand-off or the drop | no | no | no |
| His held results stored as facts beside their decisions (R-1183): no wording, no verdict, no win chance, read by nothing until he says the kind is ready (R-496) | stored as sizes only for five (H9, H32, H30, H56, T10); six need a new reading first (T6b, H21-cost, H57, H6 cut, H34, H19) | n/a | each result's other side as filed (RESULTS) | as each result: flags, deaths, kills, NPCs | round 13, item 10 (R-1183, R-1191); the five readings T6b, H21-cost, H57, H6 cut and H34, round 14, item 15; H19 put off with the fall back (R-1192) | n/a | n/a | n/a | n/a |

Its count at a checkpoint is the ledger, in win points (R-958): a first one at round 2's checkpoint, counted from the
run (the movement of the chance of winning inside one moment's window, inside more than one, inside none); round 3
makes it add up (R-948).

**How the grid is checked** (R-919, amending R-913's one question, which he found too vague; R-958 replaces its
question (2)). At a round's start, four questions, each with its material in the chat: (1) the moments he added on
the last round's reports as left out, each with the row it falls under or "no row": a new row, or a one-off? (2) the
ledger's largest "not explained" items, each with its link and time: what happened there? (3) one play of the kind
the round works on, told as the report tells it for each team: what did a player on either side do well or badly
that is not in it? (4) the rows marked "not for now" or "waits": for each, a round, or still no. And at each
checkpoint a count printed with the run's report: the seconds each team spends in each kind of play and in none (a
stand-off, a stretch nothing was called in: seconds no part of a report speaks of), and how many plays of each kind
carry an execution entry other than a death.

**The check of earlier rulings** (R-1128, standing: part of every round's start, beside the four questions; the
practice is Fable Analysis 42's read 1, section 5). At each round's start Fable checks whether any earlier ruling is
holding the work back: (1) it lists the rulings the round's readings rest on, by number; (2) it sets each against what
he has said since (his latest marks and guide), and where a ruling names a play, against a print of who stands where
at that play; (3) a ruling goes to him as a or b, before anything is built on it, when a later mark of his reads the
same shape the other way, when a build that follows it has failed his rows twice, or when the print shows the play was
not as the ruling's question described it, each with the play, its replay link and time, what changes in a report,
and a recommendation; (4) every question that describes positions is checked against a print before it reaches him.
A ruling stands until he answers, and an answer is not re-asked in the same round unless the question itself was
wrong. A builder's row that fails because an earlier ruling and a later one disagree is not mended: it comes back
named, for an a or b.

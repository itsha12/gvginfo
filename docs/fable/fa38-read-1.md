# Fable Analysis 38, read 1: S2 and the small-name count (11 December 2026)

**The answers.**
1. **S2 is left out of round 7. The trial goes without it.** It fails a row he marked correct (f1-3d0f-15, HC v cope
   2:08), loses two open checks that held, and at its own named test gets to five defending where he says three. A
   failing Classic row is not weighed against a gain (R-494), and nothing is tuned to save it (R-465). Read against
   positions it is also not a gain on balance: section 1.
2. **The count does not measure a fault.** 21,246 s is how often a team's name sits on one to three players, and a
   large part of that is his own rulings at work (three at home while five go round the back: R-1112, R-1113,
   R-506). The count cannot tell the right seconds from push v True's wrong ones, and neither can the line of the
   judgement: the same line gives both. Section 2 says what would tell them apart. **Nothing of it belongs in round
   7.** One measurement, no mend, heads round 8's list.
3. **The trial** needs one line on `r6-rebuild` and a turned copy of the key: section 3. No Fable builder.

**Is the question right?** In two parts.
- "S2 in or out": yes, and the builder's own question (does the loss at HC v cope weigh against the gain at Men v
  hold) is the wrong frame: a marked row that passed and now fails ends it.
- "What the count means for the name": the count was asked for (by Fable Analysis 37) as if seconds with a small
  name were the fault. They are the place the fault lives, not the fault. The right question is which of those
  seconds have a name that moved off a group that never broke up. That was not counted, so no mend can be named and
  none is.

**For Denning: nothing.** No question; nothing here is advice.

**Read whole:** the brief; `fa36-handover.md`; `fa37-read-1.md`; `fa36-read-4.md`; `rebuild-s2-count.md`, with
`sbs_rows.md`, `key_rows.txt`, `games_s2.txt`, `s2_scratch.diff`, `count_trace.diff`, `count_summary.md`, the
snaps and names of the failing row; `docs/HANDOFF.md` at main 3237866c; WORKFLOW "Holding these rules";
`rebuild-switch.md` section 1; the header of `train-batch.yml` on `r6-rebuild`.
**Read in part:** `moved_s2.md`: every gone and new play of HC v cope 3d0f3fc5, Men v hold 572c2f95 and push v True
597fe160 (72 lines), four of them against `snap_572c2f95.txt` and `snap_597fe160.txt`.
**Run by me** (two small counts on the builder's files, no engine run; `fa38-read-1/ov.py`, `ov2.py`): the count's
stretches set against the team's own told split and against S2's moved plays; main's key for its `live_at` and
`retires_at` checks and the rows of HC v cope.
**Not read or run:** the 474 changed plays; S2's moved plays in 옷옷옷옷 v Team, NwAy v Men d6ef0b00 and the other 25
games (the decision does not turn on them); why S2 drops HC's split of two (not traced by the builder or by me);
`count_list.md` stretch by stretch; any replay's map by eye; any score; the commentary file and anything of HC v Men.

## 1. S2

**What the builder's three rows show** (their positions are in the hand-in; I checked each line against the snaps):

| Row, report id, time | He said | 226f463d | With S2 | Positions |
|---|---|---|---|---|
| f1-3d0f-15, HC v cope 3d0f3fc5, https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map, 2:08 | "HC's split: two players (Ranger, Hammer)": correct | told 2:08 to 2:22; main fight 3 v 5 | **not told**; the Ranger alone to 2:24; main fight "4 v 5" to 2:22 | Hammer and Ranger together in cope's pit 2:10 to 2:16; three of HC on five of cope at cope's front door. **S2 is wrong twice here**: the split and the count |
| w1p1-149f-12, Men v Apes 149fbdc6, https://gvg.report/report/149fbdc6-f703-5171-a24e-9165a20cecb6#map, 2:10 | 5 v 3 | "5 v 3; then 5 v 2 from 2:14", from 2:02 | "5 v 2", from 2:06 | 2:10 four of Men on two of Apes with two more of Men near; 2:14 five on one. Neither is plainly his 5 v 3; S2 loses the words that matched him |
| f1-572c-62, Men v hold 572c2f95, https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map, 19:36 | "5v4 men has player advantage" | from 19:38, "then 5 v 1 from 20:14" | from 19:44, no "then" | five of Men on four of hold from 19:34. **S2 starts it ten seconds late** |

**Four more of its plays, read by me against positions** (the same ids):

| Game, time | With S2 | Positions | |
|---|---|---|---|
| push v True 597fe160, https://gvg.report/report/597fe160-569e-5180-ae19-0f1b1ce79e10#map, 12:02 to 12:22 | new: "push down 1 v 5, push's front footies, from players split elsewhere" | 12:00 three of push on five of True at push's front door; 12:04 to 12:08 six on five; 12:12 four on five; 12:16 three on six | **false.** push is never one. The play it replaces (226f463d: "2 v 5", 11:58 to 12:10) was wrong too, and less so |
| same, 10:54 to 11:10 | new: "push down 3 v 6, the field on push's side, from kills" | three of push on six of True 10:56 to 11:00, two of push dead | right, a gain |
| Men v hold 572c2f95, 7:04 to 7:20 | hold's split "4 players against 6 defending; AoB Derv, 7 Monk collapse" (226f463d: against 5, from 7:00) | all eight of Men on seven of hold at Men's back door from 7:04 | no better: both count a part of an eight on seven |
| same, 20:30 to 21:13 | new: "Men up 5 v 1, hold's front door, from kills" | five of Men on hold's Air Ele in hold's pit 20:32 to 20:40; hold has six dead at 20:44 and eight at 21:04 | half a minute of it is a team standing in an empty base. 226f463d told the same 5 v 1 inside one play that ended 20:42 |

**The named test, Men v hold 10:40** (same game): with S2 "5 players against 5 defending", 10:40 to 11:08. Positions:
five of Men on **three** of hold at hold's back door 10:40 to 10:44, five of hold from 10:46. The AoB Derv is back
and the false "Men up 2 v 1, from kills" is gone, which are gains. His three is still not told; f1-572c-37 stays open.

**Why S2 behaves so, as far as the hand-in shows.** S2 hands a fight to the split wherever half its players are
ones the split reading tells. So it is only as good as the split reading at that second, and the split reading is
least sure exactly where the main team's name is small. In my count 100 of S2's 128 gone plays and 79 of its 114
new plays start inside a stretch where one of the two teams has its name on one to three players, or within four
seconds of one. All three of the builder's rows and Men v hold 10:40 itself are such seconds (HC's name on three,
Men's on two or three, Men's on the Ranger alone). *(A limit of this count: I have no figure for how much of these
30 games' clock lies in such stretches, so 78% and 69% are not set against a chance rate.)*

**So:** S2 is not a `_numbers` mend that happens to touch the name; it sits downstream of the name. It is not built
in round 7 and it is not read again until the name's small-name seconds have been measured (section 2). When it
comes back it carries four tests beside Men v hold 10:40: HC v cope 2:08 (the key's row), push v True 12:02 (no
"1 v 5"), Men v Apes 2:10, Men v hold 19:36.

The `_numbers` item of round 7 therefore closes as "measured, one candidate tried and left out". Men v hold
10:40's open check stays open, as Fable Analysis 37 set down.

## 2. The count

**What it holds** (builder's table; all 82 games, `GVG_MAIN_BUILD` on, S2 off): 21,246 s in 72 games; name on one
player 992 s, on two 5,052 s, on three 15,202 s; "the front lane: one part on it, the others round the back"
10,750 s and "divided: the part most of its players are in" 6,342 s; 386 s kept by the hold.

**What I added from the builder's list** (`ov.py`, `ov2.py`; rough, because a split play is counted by the size in
its first words over its whole span):

| At those seconds, the team's own told split is | Seconds |
|---|---|
| bigger than the named main team, by the back door | 7,154 |
| bigger, by the front door | 944 |
| the same size as it | 3,178 |
| smaller | 2,328 |
| none told | 7,642 |

And by length: 1,094 stretches; 559 of them under 12 s (2,566 s in all), 297 of 12 to 28 s, 173 of 30 to 58 s, 50
of one to two minutes, 15 of two minutes or more.

**What that means.**
- **The largest bucket is the shape he ruled on.** A bigger part round the back and three named at home or on the
  front lane is Apes v cope 6:26 to 9:20 (the longest such stretch in the list, 172 s; R-1112: the five are a
  split), hdm v Men 26:54 (R-1113), and the R-506 lines (1,852 s, by ruling). These seconds are N2 doing what he
  answered. They are not to be mended.
- **push v True 9:10 to 9:58 is in the same bucket and on the same line.** Its false split of three is "bigger than
  the name, by the back door", given by "the front lane", exactly as Apes v cope's right one is. So neither the
  size of the name nor the line that gave it separates right from wrong. Fable Analysis 37 named what does, from
  positions: push's five had been the main team at home half a minute before, never broke up, stepped out of their
  own back door and were back inside forty seconds; Apes's five went to the other base and stayed three minutes.
- **7,642 s have no split of that team told at all**: the name is on three or fewer of six or more alive and the
  rest are neither named nor a split. Nobody has looked at where they stand. Runners and players coming back from a
  res would be harmless; a scattered team with numbers plays told over it would not be. 1,111 numbers plays overlap
  the count's stretches.
- **Half the stretches are under 12 s.** With the hold on, the name itself should not flicker; whether these are
  the name growing from three to four and back, or the count of the living crossing six, the list does not say.
- 1,712 s are R-392 (a dead main team's survivors keep the name): by ruling, not a fault of the name.

**For the name: nothing is specified, and nothing goes into round 7.** The count has done its job: it says the
fault cannot be found by counting small names, and that a rule on size or on the line would break his rulings.

**For round 8's list, first item, a measurement only (an Opus builder; it changes no answer and may be run at any
time):** for every stretch of the count, on 226f463d with the switch on, three facts beside what is there now:
1. who held the name in the 30 s before the stretch, and whether the larger part now unnamed is that same group
   still together (the name left a group that did not break up);
2. where that larger part stands through the stretch: its own base or half, the other team's base, or neither;
3. how long it is away from the named part.
Then ten stretches drawn at random from each cell, each with its report id and time on the same line, and
`snap.py` printed over them, for one Fable read. push v True 597fe160 9:10 to 9:58 and Apes v cope ce7e957d 6:26
to 9:20 are the two named tests: the measure must put them in different cells. No cut-off is tried until that read
(R-465). S2 comes after it, not before.

## 3. What the trial needs (an Opus builder; no Fable builder for any step)

1. **The switch.** `GVG_MAIN_BUILD` is off by default on `r6-rebuild` (`common.MAIN_BUILD`), and no workflow sets
   it, so a trial as the branch stands would read the old name and none of the hold, 6a, 6b, g2, 7a to 7c or N2.
   One commit on `r6-rebuild`: the default on, as was done for the fights switch at 41d68592. `GVG_FIGHT_BUILD`
   stays on. S2 was never on the branch; there is nothing to take out. Before the push, two whole runs of the 82
   development games: with no variable set, the plays file equal byte for byte to the file N2 was accepted on
   (`on.json`, md5 c84dcfab…); with `GVG_MAIN_BUILD=0`, equal to the switch-off file of 226f463d. `jobs.selfcheck` 0.
   Pushed and confirmed with `git ls-remote origin r6-rebuild` before it is named anywhere.
2. **The key.** Main's key is not touched before the merge. All eleven of its `live_at` and `retires_at` checks name
   the fights switch (rows f1-5168-31, f1-45cf-34, f1-d492-27, f1-15a2-16); none names the main-team switch, so
   nothing new is to be turned for it. The trial's plays are scored with a turned copy made by `make_switch_key.py`
   from main's key at the tip of that hour (6 retired, 5 made live), kept outside the repository. Expected: **322
   Classic pass, 0 fail**, self-check 0, open checks 10 of 12 (f1) and 1 of 11 (w1p1) holding, as the builder's
   base. If the trial's own gate scores with main's key as filed, it will show the retired checks failing; the
   builder says in the hand-in which rows those are and that the turned copy reads 322 and 0. Any other failing row
   stops the trial's reading: hand in, tune nothing.
3. **The run.** "Train batch" with `trial` = "new readings" and "Use workflow from" = `r6-rebuild`; one run, by the
   one session the co-ordinator names; read from GitHub, a failed run said as failed. Then `compare.py` against the
   round 6 trial (run 48212458658): plays will differ widely, and the hand-in says so by kind and by game rather
   than calling it clean. One check that the trial ran the accepted build: for the 82 development games its plays
   equal the local switch-on file, game by game.
4. **Beside the score, in the hand-in:** `beside.py`; the truths (T3 expected at HOLDS, T7 as at 92f9c7b8); the
   size and defenders at each of his marked split rows; and the tests carried, each printed as it now reads with its
   report id on the line: Fable Analysis 37's list (push v True 9:22 to 9:58; hdm v Men 27:36; Apes v cope 9:30;
   Men v hold 9:36; ohno v Book 15:44; Crew v cope 17:22; Team v hook 25:58; hold v RACK 9:42 to 9:58; xxx v Men
   0:56; BcS v hook 25a90723 4:32; hold v BcS 13:44; BcS v hook 9d84b1e6 20:56), Fable Analysis 35's less the one
   withdrawn, and Men v hold 10:40 (f1-572c-37, open).
5. **After the trial**, in this order: the checkpoint's plays frozen; his marking with the lists kept for it
   (`fa36-handover.md`); the readability test of `knowledge/model.md` by a fresh Opus session before the merge; at
   the merge, the key's switch checks turned on main. Only once the plays are frozen does an Opus builder file the
   commentary rows and make counts 1 to 3. Nothing above is specified from HC v Men.

## Decided by Claude (his to overrule)

- S2 is left out of round 7 and the `_numbers` item closes there as measured; Men v hold 10:40's check stays open.
- S2 is not read again before the name's small-name seconds are measured; it then carries the four tests named.
- No mend of the name is specified from the count. The measurement in section 2 is proposed as the first item of
  round 8's list, to be put to him with that list at round 8's start; it is not added to round 7.
- The trial reads with `GVG_MAIN_BUILD` on by default on the branch, scored with a turned copy of main's key.

**Handover:** none written; this session is small enough for the trial's read.

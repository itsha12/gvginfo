# Fable Analysis 38, read 2: round 7's trial (11 December 2026)

**The answers.**
1. **The gates hold for the branch that was tried.** With the key turned: 322 Classic pass, 0 fail. All 15 truths
   hold on the full run (T3 +21%, T7 +0.40). The 82 development games are the accepted file, play for play. The
   run's own failure is the three `retires_at` rows of main's key as filed and nothing else, as read 1 foresaw.
2. **But the trial did not try what will land on main, so the plays are not frozen yet and a second trial is
   needed.** `r6-rebuild` was cut from `r6-fights` (83c34bf5) and has never held round 6's other three branches,
   which are on main: the stored flag facts (`flagstate.py`, `decisions.py`), the kill rate's two fields
   (`killrate.py`) and the space of a split (`facts3.split_space`, `hallmap.py`). The merge joins them for the
   first time. `split_space` reads the split record (`Moments.attempts`) and the followed fights, and round 7
   rebuilt both. That joined tree has run on no game. Section 2.
3. **The second trial is the round's second and last full pass.** It runs on the joined tree with main's key turned
   just before it, so its own gate reads green. If it fails, round 7 does not merge without his word.
4. **The tests carried read as Fable Analysis 37 read them** (the development plays are the same file). Seven are
   not met; none is a row of the key; all go to round 8 with his marks. Section 3.
5. **The merge builder's steps:** section 4. An Opus builder; no Fable builder.

**Is the question right?** Not quite. "Do the gates hold, so the plays are frozen and round 7 merges" takes the
trial to be a trial of the merge. It was a trial of the branch. The gates answer the first half only. The question
that decides the merge is whether the branch joined with main gives the same plays, and nobody has run that.

**For Denning: nothing.** No question. His short marking can start once step 2 of section 4 has passed (about an
hour of a builder's time), because that step fixes the development games' plays, and his kept lists are all
development games.

**Read whole:** the brief; `round7-trial.md`; `gbg.txt`; `score_trial_switch.txt`; `gate_key_as_filed.txt` (its
failing lines); `truths_trial_run.txt`; `digest.txt`; the head of `compare_r6_r7.txt`; the headings of
`tests_trial.md`; `docs/HANDOFF.md` "Next" at main b61d3959; the key steps of `train-batch.yml` on `r6-rebuild`.
**Checked by me with git** (no engine run): `git ls-remote` (main b61d3959, `r6-rebuild` 40630f47, `trial-output`
fa3e3fb4); the merge base of main and `r6-rebuild` (83c34bf5); that round 6's merge ef228b61 is not an ancestor of
`r6-rebuild`; what main changed under `tools/` since that base (five engine files, 627 lines); a dry merge
(`git merge-tree`): one conflict, `docs/CHANGELOG.md`; where the trial's gate takes the key (from `origin/main`,
lines 229 to 231 and 291 to 293); where `split_space` is called and what it reads.
**Not read or run:** the joined tree on any game; any of the 928 games outside the development set against
positions (nobody has: the truths and the gate are what stand for them); `beside_trial.md` and `coverage_trial.md`
beyond the builder's tables; `tests_trial.md` line by line; anything of HC v Men.

## 1. The gates, as the trial stands

| Gate | Result | |
|---|---|---|
| His Classic rows, key turned (6 retired, 5 live) | 322 pass, 0 fail; by kind all full (split 87 of 87, numbers 48 of 48, flag 63 of 63) | holds |
| The run's own gate, main's key as filed | 319 pass, 3 fail: f1-5168-31, f1-45cf-34, f1-d492-27, each on its retired check alone, its live check "now passes" | as foreseen; these are the rows to turn |
| The truths, 1,007 matches | 15 hold, 0 fail | holds |
| The development games against the accepted file | 82 of 82 equal, 7,039 plays | holds |
| Errors | 0 in 1,010 games | holds |
| Open checks | f1 10 of 12, w1p1 1 of 11; f1-572c-37 (Men v hold 10:40) open | as expected |
| Coverage | counted locally after the mend: in no play 13.6% of each team's seconds (round 6: 14.3%), 6.2% of match time for both (6.5%); numbers plays +1,105 | written; ends on the known stop (the series holds no parts) |

Against round 6's trial every game moves (median 90% of a game's plays), which is the two switches going on and was
expected. Most "changed" flag, opening, boost and base res plays changed only in the numbers records stored beside
them. I accept the builder's account of this; I did not sample it.

The coverage mend (three stored records named in `NOT_EXEC`) is right: no play reads them.

## 2. Why a second trial

- Main, since the base: `decisions.py` (+28), `facts3.py` (+228), `flagstate.py` (+295), `hallmap.py` (+44),
  `killrate.py` (+48). `r6-rebuild` has none of it. It changes `decisions.py`, `facts3.py` and `flagstate.py` too, by
  a few lines each. Git joins them without a conflict, which says the lines do not overlap. It does not say the
  joined code reads the same.
- Round 6's trial ran these with both switches off. This trial ran the switches on without them. So `split_space`
  with names, on round 7's split record and round 7's main team, and the flag facts beside the rebuilt fights, have
  been run together on nothing.
- What I expect: no play moves (round 6's pieces store facts that no play reads), and the joined tree stores more
  beside each play. What could go wrong: a record of round 6 stops loudly on a shape round 7's split record now
  has (R-460 would make it an error in the run, not a blank), in a game outside the 82.
- Two full passes a round are allowed and one is spent. The second is this one. R-1055 still holds the Train batch.

## 3. The tests carried

All thirteen read exactly as at N2, because the development plays are N2's file. As the builder lists them:
- **Not met, carried to round 8:** push v True 597fe160 9:22 to 9:58 (the false split of three and the lone Air
  Ele); hdm v Men 368cb5d2 27:36; Crew v cope cd870ad3 17:22; Team v hook 90810e04 25:58; BcS v hook 25a90723 4:32;
  hold v BcS 480337e8 13:44; BcS v hook 9d84b1e6 20:56.
- **Small losses, carried:** Apes v cope ce7e957d 9:30 (Apes's call); Men v hold 572c2f95 9:36 (hold's boost play);
  ohno v Book 9eb315c2 15:44 (16 s); hold v RACK d492aa6c 9:42 to 9:58; xxx v Men b31ffe18 0:56 (10 s).
- **Open in the key:** Men v hold 572c2f95 10:40, f1-572c-37.
None of them fails a row he marked. Four of the seven sit at small-name seconds, which is round 8's first item
(read 1, section 2). They go to him at his marking as the engine's known faults of this round, each with its link
and time, not as questions.

## 4. The merge builder's steps (an Opus builder, Reading lane)

Stop and hand in at the first step that does not read as written. Tune nothing.

1. **Join.** A new branch `round-7` from `r6-rebuild` 40630f47; `git merge origin/main` into it. One conflict is
   expected, `docs/CHANGELOG.md`: keep both sides' lines. Any other conflict: stop. After the merge, every file that
   is written on main only must be main's: `git diff origin/main round-7 -- data/ docs/HANDOFF.md docs/RULINGS.md
   docs/DEFINITIONS.md docs/fable knowledge` shows nothing (the branch's copy of the review key is old; it must not
   come through).
2. **The development set on the joined tree**, whole, both switches at their defaults (on):
   - 0 errors, `jobs.selfcheck` 0;
   - `compare.py` against the trial's plays of the same 82 games: no play gone, none new, none changed in a key a
     reader takes; the only keys that differ are the records round 6 stores (ENGINE_NOTES 50, 51, 52 name them).
     The hand-in lists every differing key by name with its count;
   - the turned copy of the key: 322 pass, 0 fail;
   - with `GVG_FIGHT_BUILD=0 GVG_MAIN_BUILD=0`: main's own plays file of these games at b61d3959, byte for byte;
   - `coverage.py` runs to the known stop and no earlier (no record unnamed).
   If a play moves or a game errors: hand in for one Fable read; no trial.
3. **Push `round-7`**, confirm with `git ls-remote origin round-7`. From here the development games' plays are
   fixed and the co-ordinator can open his short marking.
4. **Turn the key on main, then the second trial, with nothing between.** The trial's gate takes the key from
   `origin/main`, so a trial from `round-7` fails on the same three rows unless main's key is turned first. One
   commit on main, the key only, made by `make_switch_key.py` from main's key at that minute (6 retired, 5 live),
   said in its message. Then at once "Train batch", `trial` = "new readings", "Use workflow from" = `round-7`. In
   that window no Development check and no other run is started from main (main's engine still reads with the
   switches off and would fail the turned rows), and never two Train batch runs.
5. **Read the second trial from GitHub.** It passes when: the run is green; its own gate reads 322 and 0; 15 truths
   hold; 0 errors; and against the first trial (run 48808148065) no play is gone, new or changed in a key a reader
   takes in any of the 1,010 games, the differing keys being round 6's records only. Game 029c0e7c is checked for
   equal plays like the rest and not opened. These plays are then the frozen ones.
   If it fails: revert the key commit on main, hand in, and round 7 waits for his word. There is no third pass.
6. **The readability test:** a fresh Opus session reads the trial's `knowledge/model.md` alone and explains each
   part in GvG terms. What it cannot explain is handed in before the merge.
7. **His marking**, short, on the kept lists (HANDOFF "Next", 1), with the tests of section 3 beside them. His marks
   go into main's key in his words the same session; a mark the plays do not meet is filed as an open check for
   round 8, not mended here.
8. **The merge.** `git merge origin/main` into `round-7` once more (his marks and the documents since step 1), the
   development score read again with main's key as it now is (no turned copy any more): 0 fail. Then `round-7` into
   main in one piece (R-898), the message naming both trial runs. A Development check on main: green.
9. **After the merge:** HANDOFF rewritten; CHANGELOG, ten lines at most; ENGINE_NOTES 11 to 13 say both switches
   are on by default on main and name the trial; `r6-rebuild` and `round-7` left in place until he has marked. Then
   the commentary: an Opus builder files the HC v Men rows and makes counts 1 to 3 on the frozen plays, and a Fable
   Analysis that has not read his rows reads the counts (not me: I have read `fa36-read-4.md`'s account of them
   only, not the rows, but Fable Analysis 36's handover should be followed to the letter).

## Decided by Claude (his to overrule)

- The plays are frozen after the second trial, not after this one. His marking may start after step 3, on the
  development games, which that step fixes.
- A second trial is run, on the joined tree; it is the round's last full pass.
- Main's key is turned one trial's length before the merge instead of at it, so that the run's own gate is green;
  it is turned back if that trial fails.
- The seven tests not met do not hold the merge; they go to round 8.
- The coverage mend stands.

**For WRONG-TURNS, one line (the project's):** "11 Dec 2026. Round 7's trial was run from `r6-rebuild`, which was
cut from one of round 6's four branches and never held the other three, merged to main two days before. The
trial's brief (Fable Analysis 38's read 1, section 3) checked the switch and the key and did not ask what main had
that the branch had not. Found at the read of the trial with `git merge-base --is-ancestor`. The rule: before a
checkpoint's trial, main is merged into the branch and the trial runs from the joined tree; the brief says so."

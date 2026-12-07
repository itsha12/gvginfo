# Round 4: the mends after the day review, and the joiner's handover (7 December 2026)

Written by the joiner of round 4 (pieces 1 and 9) for its successor and BACKUP co-ordinator 1. Sources: the
co-ordinator's message relaying `day-review-2026-12-07-his-answers.md` Parts A to D, and Part 4 of
`day-review-2026-12-07.md`. No sealed file opened.

## State of `engine-round-4`

**On GitHub at f564b8dc** (confirmed with `git ls-remote origin engine-round-4`: f564b8dc2a8eba592464612244252ab3760334c8).
The local worktree is `<home>/code/gvginfo/.claude/worktrees/r4-join`, on branch `engine-round-4`. It is clean.
The run worktrees are removed.

Commits this turn, on top of 369bcc46, each its own:

| commit | what |
|---|---|
| 63cb968a | `energy.py`, R-1075: every backline monk's pool is 62. Piece 7's "own single high" (read on three or more samples) is dropped, with its records beside the pool (`own_high`, `pool_own_high`, `OWN_HIGH_MIN_SAMPLES`). The file is back to its pre-piece-7 state; nothing else read those fields. |
| d77be0ad | `situation.py`: `in_main_team_at_end` is read at the first main team kept (every 2 s) after the player's split span ends. At the step holding the span's last second he is still on the split, which is why it was False on all 968. Fault B itself waits for the next round. |
| b18af784 | `flagchain.py`: no "next flag late" link while a team holds its own stand through its own boost. If the stand is lost later, the wait is counted from the loss (`needed_from` in the detail). A chain read back to the same reset as an earlier chain that ends no later stores only the links after that earlier chain (`continues` = its index, `to` = each chain's end second). |
| be73a63f | `statemoments.py`, R-1080: a job taken or lost, and players on our ground, must hold 20 s (was 10 s) before either is a moment. "Nothing done" after a cap stays at his 10 s (R-1057). |
| f564b8dc | `data/commentary/denning_calls.json`: his 79 calls, the file `fa25-acceptance-79.json` unchanged (paraphrases with times). `tools/golden/accept_calls.py`: the acceptance script, which now prints the found rate at his calls moved 45 to 150 s each way beside the rate at his seconds. |

**Checks after each of the four engine commits:**
- Development set: 82 matches, 0 errors.
- `review.py score` with main's key: 323 Classic, pass.
- `compare.py` against 369bcc46: 6,936 plays, 0 changed, 0 gone, 0 new.

No play moved.

## What each mend did to the stored records (development set, 82 matches)

**Mend 1 (monk pools):** no change to any play or moment. It removes the records beside the pool.

**Mend 2 (`in_main_team_at_end`)**, by distinct "back from a split" entry:

| how the split span ended | in the main team | not in the main team |
|---|---|---|
| main team joined | 119 | 237 |
| left | 90 | 317 |
| routed | 20 | 150 |
| killed | 4 | 30 |
| match ended | 0 | 1 |

B, as Fable Analysis 26 defined it ("main team joined", and the player not in the main team), is now 237 entries, down from 356. The field is still stored only, with no test on it.

**Mend 3 (chains):**
- Links fell from 4,661 to 2,770, and "next flag late" links from 1,011 to 579. The chains stay at 586.
- On 40 development matches before the mend, 1,300 of 2,006 links were repeats. 108 of 166 boost chains had the same reset as the boost chain before.
- hdm v Men: Men's -1.00 link at 9:19 is gone. The boost at 7:54 continues the 5:54 chain and carries no links of its own.
- What is left: a chain can still share links with a stretch behind that ends after it. In hdm v Men, the boost at 5:54 lies inside hdm's stretch behind from 0:29 to 10:11, so their links overlap. That repeat is not cheap to stop without choosing one story over the other, so it is left.

**Mend 4 (lengths), measured in the three commentary games:**
- **Players on our ground:** the stays he called (his named split players in the other team's base or pit) lasted 20 to 332 s. That is 9 stays; the shortest 20, the lower quartile 21, the median 47.
- **A job taken or lost:** the job he called for a team held unbroken in the stored state for 4 to 58 s. That is 13 of his 15 RATIO calls; the median is 14, and 2 calls find no job within 15 s.
  - Joined over gaps of 12 s or less, the same jobs held 6 to 210 s (median 44).
  - The stored job flickers far faster than he reads it. That is the joining of players into fights, the next round's first item, and no length mends it.
- Nothing in the measurement points above 20 s, so both lengths go to the floor of 20 s.

Moments over the development set:

| moments | before (at 369bcc46) | after |
|---|---|---|
| all | 7,416 (4.82 a match-minute) | 6,297 (4.10 a match-minute) |
| job | 3,318 | 2,296 |
| on our ground | 467 | 370 |

The other kinds are unchanged.

**His calls a minute beside the stored moments a minute**, after the mends. "His span" runs from his first call to his last.

| game | moments a match-minute | moments a minute in his span | his state calls a minute | all his calls a minute |
|---|---|---|---|---|
| hdm v Men | 4.07 | 4.14 (24 in 5.8 min) | 2.93 | 3.97 |
| Men v HC | 5.80 | 5.51 (54 in 9.8 min) | 2.76 | 2.86 |
| Crew v hook | 5.41 | 5.77 (56 in 9.7 min) | 2.78 | 2.89 |

The engine still stores about twice as many moments as he calls.

**The saved acceptance script on f564b8dc** (`cd tools/replay_analysis; python ../golden/accept_calls.py`; about 5 minutes on the three games):

| found | his team | other team | none | tries |
|---|---|---|---|---|
| at his seconds | 79% | 11% | 10% | 71 |
| moved 45 to 150 s each way | 68% | 14% | 18% | 617 |

The day review had 85/10/6 against 74/12/14 on 369bcc46; the drop is mend 4's fewer moments. The gap between his seconds and moved seconds is about the same.

Fields: 67 same, 38 differ, 51 shown, 42 absent, 83 not state fields. At 58990c40 it was 64 / 30 / 48 / 42 / 83. Not traced, but a likely cause is that the script now also judges `flag_lead_next` (Fable Analysis 26's mend 7).

## What is done and what is left of the day review's list (Part C, before the trial)

1. Piece 3: **left**. It is being mended on `r4-3` in parallel, and joins after Denning has seen its moved rows. See below.
2. Monk pool 62: **done** (63cb968a).
3. `in_main_team_at_end`: **done** (d77be0ad).
4. Chain "next flag late" through own boosts, and the repeats: **done** (b18af784), with the one overlap above left.
5. Ten stored moments of each kind read against the replay (the job taken, the job lost, the job held with no attempt, capped and nobody sent, outnumbered and not leaving, on our ground): **not done**. It was not in my list from the co-ordinator, and it is read-only work.
6. Moment lengths: **done** (be73a63f).

Part D: items 1 and 2 are **done** (f564b8dc). Items 3 to 6 (ENGINE_NOTES 49 filing, HANDOFF, RULINGS R-1072 onward, DEFINITIONS, keeping the day-review notes) are **left**. The documents belong to the co-ordinator and main.

## How to join piece 3

1. In the r4-join worktree, `git fetch origin r4-3`. Then join it the way pieces 1 to 8 were joined: `git checkout origin/r4-3 -- <its files>` (never copy files: line endings), or a merge if it touches files the join has changed.
2. In `tools/replay_analysis/situation.py`, the marker `R4-JOIN WEAPON SWAP` stands at two places (around lines 50 and 66).
   - Swap: replace `WEAPON = weapon_standin` with `from common import weapon_character as WEAPON`, as the comment at line 51 says.
   - The stand-in function `weapon_standin` can then go, if nothing else reads it.
   - The state and the plays then tell a weapon character (an Assassin) the same way.
   - Check that piece 3's `common.weapon_character` takes the same arguments as `weapon_standin`. Read both before swapping.
3. Run the three checks. Piece 3 moves plays (its moved rows are what Denning sees), so `compare.py` must show exactly the moved rows its notes name and nothing else. Piece 6 also named 1,624 `tested_call` changes when it joined.
   - The scratch driver is at `<home>/AppData/Local/Temp/claude/s/725330215063/scratchpad/drive.py <engine dir> <out.json> <jobs>`. Never run `moments.py all --jobs N`.
   - Make a detached run worktree under `.claude/worktrees/` at the commit, then run, with `PYTHONUTF8=1 PYTHONIOENCODING=utf-8`:
     - `python drive.py <wt>/tools/replay_analysis <out> 6`
     - `python ../golden/review.py score <out> --key <home>/code/gvginfo/data/model/review_key.json`, which must give 323 Classic, pass
     - `python ../golden/compare.py <before.json> <out>`
   - The baseline before piece 3 is `dev_m24.json` in the scratchpad (be73a63f). It matches f564b8dc, since the last commit touches no engine file.
4. Run `accept_calls.py` again, push, and confirm with `ls-remote`.

## How to run the one trial on GitHub (after piece 3 is joined; never two runs queued)

- Actions → "Train batch" (`.github/workflows/train-batch.yml`) → "Use workflow from" = `engine-round-4`.
  - `trial` = `new readings` (piece 3 moves plays, so the digest is made again).
  - `add_batch` = `no`, `pick` = `0`; the rest at their defaults.
- Or: `gh workflow run train-batch.yml --ref engine-round-4 -f trial="new readings" -f add_batch=no -f pick=0`
- It takes about 17 minutes. The output lands on the branch `trial-output` and in the run's summary.
- Read the result from GitHub, never assume it. A failed run is reported as failed.

## The ENGINE_NOTES 49 draft (`r4-engine-notes-49-draft.md`): stale figures to replace when it is filed with the trial commit

- Free moments: it gives 878. It was 719 at 369bcc46 and is still 719 now (mend 4 does not touch "free").
- Moments a match-minute: it gives 5.00. It was 4.82 at 369bcc46 and is now 4.10.
- Real differences from his calls: the draft says 12, HANDOFF's overnight line 10, the co-ordinator's list 13. My acceptance list at 58990c40 had 12 (C1: H19, H23, C23, C25; C3: C17, C18; C5: M28, C15; C6: M26, C26, H16; C8: C5), plus four missed moments (H21, C2, C13, C19) as a class of their own. File one count, with the trial commit's figures.
- The commit table needs the five commits above. The paragraphs to add:
  - the pool at 62 (R-1075);
  - `in_main_team_at_end` mended;
  - the chain mends;
  - the lengths at 20 s from his games (R-1080);
  - the acceptance rate beside the moved-seconds rate (79/11/10 against 68/14/18).
- The acceptance figures in the draft (60 / 7 / 4 at 58990c40) should be shown beside the moved-seconds rate, or replaced by it.

## Scratch (outside the repository; a restart can clear it)

`<home>/AppData/Local/Temp/claude/s/725330215063/scratchpad/`:
- `drive.py`
- the `dev_*.json` runs: `dev_m24.json` is the current baseline, `dev_fb.json` is 369bcc46
- `lengths.py` and `lengths_after.json` (mend 4's measurement)
- `late_m.py` (mend 3's measurement)
- `b_end.py` (mend 2's measurement)
- `accept.py` (superseded by `tools/golden/accept_calls.py`)

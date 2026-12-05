# Resigns and the match's end: what the death counts held (2026-12-05)

Read only, on stored batch 18 data: the 1,007 counted matches, the batch's stored held-out price series and tables, and main's engine code at b4d882f6.
- Nothing was fitted into the engine, nothing ran on GitHub, and no term was added.
- Specified by Fable Analysis 17 (TEST-QUEUE.md, "Next", row 0) and read by it; measured by Opus Builder C15.
- Scripts, tables and full outputs are kept beside the session notes, not in the repository (`hypotheses-kit/`):
  - scripts: `c15_ex.py`, `c15.py`, `c15_check.py`, `c15_src.py`, `c15_reread.py`, `c15_res.py`, `c15_where.py`, `c15_near_ex.py`, `c15_near.py`,
    `c15_men.py`, `c15_men2.py`;
  - outputs: `results/c15*.txt`.
- No report line is proposed here.

Common rules:
- A figure here is a count, not advice.
- Cut points are Claude's unless the specification set them.

**What is true today.**
- **At every match end, every living player of the losing side dies when the result is recorded.**
  - After a resign: the Lord dies with no damage on him, and everyone else dies in the same 0.2 s.
  - After a Lord kill: the rest die 1 to 3 s after the Lord.
  - At 28:00: the loser's players die at the result's second; the winner's do not.
- **The death counts never held these deaths.**
  - The engine's end of a match (`Moments.over`) is the result's second (`objectives.match_results`), rounded down.
  - When `Moments` is built, it cuts every death at or after that second out of `st.death_times`.
  - Every table behind the usual-deaths yardstick, H37, H37b and H38 is built through `Moments`.
- **Resigns end 98 of the 1,007 matches (9.7%)** on the mark kept as the definition: no damage on the Lord in the 5 s before his death, with
  the 28:00 ends apart.
- **Every resign comes from a game the price had already called lost:** all 98 were under 10% 30 s before the result.
- **Nothing read so far changes:** the yardstick's two figures, H37b, and H38's 16 Lord falls all stand.

## 1. How the matches end

A side's end event is its Guild Lord's death (`st.npc_dead`). "Alive before" means alive 2 s before it, on C4's corrected record of dead and up
seconds.

The first count told the ends by how the side's players died. Mark B's 98 resigns (below) come from its first four rows: 51 from the first,
the 4 near-misses, 41 from "everyone left dies within 1.5 s" and 2 from "someone left alive after 3 s".

| end, first count | team-matches | alive before, mean | deaths at the end | of those, held by the tables |
|---|---|---|---|---|
| resign, first count: every living player and the Lord dead inside 1.5 s, the Lord at full health 2 s before | 57 | 4.61 | 263 | 3 |
| near-miss: the Lord untouched, not every living player inside 1.5 s | 4 | 3.00 | 9 | 0 |
| Lord dies, everyone left dies within 1.5 s | 392 | 3.72 | 1,458 | 23 |
| Lord dies, someone left alive after 3 s | 23 | 4.26 | 69 | 2 |
| Lord dies, everyone left dies within 3 s | 324 | 3.52 | 1,141 | 30 |
| Lord dies with nobody left alive | 131 | 0 | 0 | 0 |
| **28:00** (the result at 1,678 s or later) | **73 matches** (and one Lord kill at 27:57) | 3.97 (loser) | 567 | 3 |
| ended, not told: no Lord death in the replay, one side's players all dying at the result | 3 matches (27:50, 27:51, 27:54) | | 23 | 0 |

- One more match (a7d72fe7) has a replay cut short at 13:05, with no deaths at all at the end.
- The three "ended, not told" may be resigns or Lord kills out of the observer's view. The replay cannot tell them apart.

### The mark of a resign

Three marks were counted:

| mark | resigns | result before the Lord's death | Lord health recorded |
|---|---|---|---|
| A: result before the Lord's death, Lord at full health 2 s before, no damage in the 5 s before | 55 | 55 | 55 |
| **B: no damage on the Lord in the 5 s before his death** (kept) | **98** | 98 | 59 |
| C: B, or damage in those 5 s under a tenth of his health 2 s before (beside B) | 110 | 110 | 71 |

- **The first count (57, "every living player and the Lord dead inside 1.5 s, the Lord at full health") and mark A both undercount.**
  - Both need gvg.report's Lord health record, and 432 of the 929 Lord deaths have none.
  - Mark A misses 39 Lords with no health record who took no damage. In every one of them the result comes first and everyone left dies
    together.
  - It also misses Lords with chip damage (30 to 63 damage on a Lord at full health).
- **B is kept** because a Lord cannot die of no damage, and B needs only gvg.report's Lord damage record, which every match has.
- **C adds 12 resigns with chip damage**, but only where health is recorded. Seven Lords with no health record died with under 100 damage in
  5 s and cannot be told by C.
- **"The result comes first" is a sign, not a separator.** It holds for every resign on B and C, but also for 10 of the 632 Lord deaths with 500
  or more damage in the last 5 s.
- **On B:**
  - Resigns fall between 4:31 and 26:47, with a middle of 10:31.
  - The resigning team has 5.9 players alive and the other team 8.0, 30 s before the result.
  - Seven of them fall between 4:55 and 5:10.

### A check of B that does not lean on the Lord record

**The check:** the other team's players within `common.PIT_R` (1,500) of the Lord in the 10 s before his death, read every second from the
position track. A Lord killed out of the observer's view would have attackers on him.

| Lords | deaths | nobody of theirs there | 1 | 2 | 3 or more | no Lord position |
|---|---|---|---|---|---|---|
| B | 98 | 28 | 4 | 2 | 35 | 29 |
| C only | 12 | 0 | 0 | 1 | 11 | 0 |
| other damage under 500 | 187 | 0 | 3 | 15 | 169 | 0 |
| 500+ damage | 634 | 0 | 0 | 7 | 627 | 0 |

- **"Nobody of theirs at the Lord" is not part of the mark.** In 41 of the 69 B Lords whose position is known, some of the other team stand
  within 1,500. Teams resign with the enemy in their base.
- Those Lords still carry the resign's other signs:
  - no damage in the last 5 s;
  - the result 0.2 to 0.3 s before the Lord's death;
  - everyone left dying together (38 of 41).
- **The caution:** for 15 of the 35 B Lords with three or more of theirs there, damage was recorded in the 30 s before but none in the last 5 s.
  These are a push that stopped when the team resigned, or a Lord record that missed the last hits. The data cannot settle which.
- The full list with links is in `results/c15_near.txt`.

## 2. Against the raw record, 20 matches (R-707)

The 20 were 10 resigns, 5 Lord kills and 5 team rows at 28:00 (seed 15). Each was read from the stored replay's raw JSON on the `replays` branch,
without the engine.
- **The Lord's death second agrees in 20 of 20.**
- **The deaths at the end agree in 18 of 20.** The two that differ each have one more death in the raw record. In both, C4's corrected record
  had that player down at the 2 s mark.
- **The losing side loses in every case.** The two 28:00 rows drawn for the winning side show no deaths at the end.
- **An end death has no entry in the raw kill list** (`deaths`, the damage sources of each kill). The deaths just before the end that were real
  kills have entries.
- **gvg.report's own team death count (`meta.teams[].deaths`) leaves the end deaths out exactly.** In all 20, the difference from the replay's
  deaths equals the deaths at the end. So `data/matches` deaths have never held them either.
- **On every death the tables hold** (16,876):
  - 16,153 have damage sources in the raw kill list.
  - 723 (4.3%) have no damage recorded. Only 19 of those are in the last 10 s before the end, so they are not end deaths. They are queued as a
    separate question.

## 3. The figures again with the end deaths set apart

**What reaches the tables:** only 61 deaths from the end windows (1.5 s before a Lord's death to 3 s after, or from 1.5 s before the result at
28:00), and 57 of those carry damage in the raw kill list. They are real kills in the second before the end.

**Three sets were run:**
- resigns and 28:00: 6 deaths, 3 at the main fight;
- every end death the tables hold: 61 deaths, 39 at the main fight;
- those 61 with no damage recorded: 4 deaths, 1 at the main fight.

**The yardstick's two figures** (H37b; deaths over usual, fifth 5 less fifth 3, deaths a match):

| | before | resigns and 28:00 | every end death | no damage recorded |
|---|---|---|---|---|
| the last 90 s: deaths over usual, and its share of all | +3.74 of +11.56, **32%** | +3.73, 32% | +3.71, 32% | +3.74, 32% |
| with the game in the balance (25 to 75%): the gap | **+0.66** | +0.66 | +0.66 | +0.66 |

- The gap fifths are read from windows with 90 s or more left, so no end death enters them.

**H38's 16 Lord falls:**
- **None is a resign.** All 16 are Lord kills with damage on him.
- **Their end deaths were never in the count.** 13 of the 16 have no own death inside the fall.
- With resigns and 28:00 set apart, H38's output is identical byte for byte.
- With every end death set apart, one fall goes from 4 own deaths to 3 and stays a slide. The kinds of all 16 are unchanged.

## 4. Where the resigning team stood

The steady price is the median of seven 5 s readings of the held-out series. These figures are on mark B; C gives the same shape.

| steady price | under 10% | 10 to 25% | 25 to 40% | 40 to 60% | over 60% |
|---|---|---|---|---|---|
| 30 s before the result | **98** | 0 | 0 | 0 | 0 |
| 60 s before | 95 | 2 | 0 | 1 | 0 |
| 120 s before | 92 | 4 | 1 | 1 | 0 |
| 300 s before | 81 | 10 | 3 | 2 | 2 |

- **No match is ended by a resign from a position the price did not call lost.** The highest price 30 s before is 9%.
- **Seven resigns had a price of 25% or more 60, 120 or 300 s before.** The price is given at 300 / 120 / 60 / 30 s before the result:

  | resign | link | price | alive 30 s before |
  |---|---|---|---|
  | Dz at 4:55 | https://gvg.report/report/e7d338ff-a25e-5637-acca-45a343972351#map | 32% / 23% / 24% / 3% | 8 against 8 |
  | **Men at 5:05** | https://gvg.report/report/8a3b4cf2-14f1-5d62-a313-2a78eb0b8c98#map | **65% / 47% / 55% / 1%** | 8 against 8 |
  | Crew at 5:37 | https://gvg.report/report/0e7eb6e1-9ccd-5927-af54-6467e42e73d1#map | 38% / 1% / 2% / 3% | |
  | BcS at 6:13 | https://gvg.report/report/0c702715-9b49-5c03-a286-094f4e08e93c#map | 32% / 6% / 3% / 2% | |
  | ohno at 7:13 | https://gvg.report/report/feb79f44-b1b8-54b3-ad60-56ca68cd302c#map | 60% / 16% / 6% / 3% | |
  | BcS at 10:31 | https://gvg.report/report/9058fd45-ae2a-565c-acd9-22836be9d45d#map | 99% / 35% / 1% / 1% | |
  | hold at 15:26 | https://gvg.report/report/0a683b06-f139-5649-aea9-1b60ab4037e1#map | 52% / 2% / 3% / 3% | |

  On C, GW크 at 10:19 and HC at 17:04 are added.

### The Men match and the Dz match: what the price read

A price cannot see a resign coming, so something it reads moved. The terms below are the batch 18 fold model's own term scores (`eval_terms`)
at each 5 s reading.

**Men, resign at 5:05:**
- The price goes from 49% at 4:20 to 1% at 4:25 in one step, with no death on either side.
- **Almost all of the fall** is one input, `morale_certain_diff` (own morale less the other team's, with a boost that cannot be stopped counted
  as landed, R-996). It goes from 0 to -80: cope holds the stand, and Men's flag is read as unable to reach it before the boost.
- The input moves the log odds through its pairs with the Lord terms, whose other halves are blank there:

  | term | moved the log odds by |
  |---|---|
  | aggressiveness & morale certain | -2.28 |
  | Lord health & morale certain | -2.00 |
  | the Lord's guard & morale certain | -1.09 |
  | morale certain alone | -0.40 |

- Two of Men's knights die at 4:40 (-0.82). Nothing else moves.
- **The positions:**
  - Men's seven tracked players stand about 700 from their own Lord at 4:15, then walk out to about 2,400 by 4:25 to 4:35.
  - They come back to about 550 from the Lord by 4:55 and stay there.
  - cope stay 2,000 to 3,500 from Men's Lord throughout.
- So the price did not read "a team that has stopped playing". It read a certain boost, and priced it at about 48 points in one step through
  terms whose Lord halves were blank. Men then went home and resigned 40 s later.

**Dz, resign at 4:55: not the same shape.**
- The price falls in steps from 4:05 on:
  - health down and the fight going against them (4:05 to 4:10);
  - the first death (4:10 to 4:15);
  - then deaths every few seconds from 4:25 to 4:40, each adding its death penalty to `morale_certain_diff` (-15 a death) and to the dead's
    seconds down.
- Dz go from 8 alive to 2 between 4:25 and 4:55, walking fast toward their own Lord (from about 8,300 to 2,500 away) with Men following.
- This is a slide and a run home, then the resign.

The same kind of step over all 1,007 matches is counted in `docs/opus/price-steps-1.md`.

**For the Reading lane's list (not a verdict):**
- whether the certain-boost term's pairs with blank Lord terms should be able to move a level game by 48 points in one 5 s step;
- whether the price should read "a team that has stopped playing".

## 5. H38's falls on resigning teams

On mark B, 13 of H38's 366 falls are on teams that resigned, and 2 more on matches that ended, not told.

- **Only one "nothing seen" fall is simply a team about to resign:** Men 4:20 to 4:25, 45 s before its resign (section 4).
- fabafc13 (One, 26:40, "nothing seen") is 71 s before an end that is not told.
- The other twelve resigns come 127 to 1,121 s after the fall's start, middle about 500 s: the resign comes long after the fall.

| fall (H38's kind) | team | the result | seconds from the fall's start |
|---|---|---|---|
| 2:00 (the flag) | OG | 20:40 | 1,121 |
| 2:30 (one or two deaths) | ohno | 7:13 | 283 |
| 3:15 (deaths one at a time) | Team | 20:08 | 1,014 |
| 3:40 (one or two deaths) | chic | 10:34 | 415 |
| 4:20 (nothing seen) | Men | 5:05 | 45 |
| 5:55 (deaths one at a time) | Team | 17:57 | 722 |
| 6:10 (one or two deaths) | ohno | 17:04 | 655 |
| 6:20 (a slide) | 옷옷옷옷 | 13:37 | 438 |
| 6:35 (NPCs and the Lord) | RACK | 13:55 | 441 |
| 8:25 (a slide) | BcS | 10:31 | 127 |
| 8:30 (one or two deaths) | BcS | 17:55 | 565 |
| 11:25 (NPCs and the Lord) | hold | 15:26 | 242 |
| 13:35 (one or two deaths) | Team | 23:58 | 624 |

## 6. Cautions

1. **Readings built without `Moments` were not checked.** The cut is made when `Moments` is built: it changes `st.death_times` in place.
   - `features.py`, `nodes.py`, `scoreboard.py`, `fights.py`, `episodes.py` and `phases.py` read `death_times` and do not build `Moments`
     themselves.
   - Whether a full run and a Train batch always build it first, so that the win model and the deaths model never saw end deaths, is on the
     Reading lane's list.
2. **B rests on gvg.report's Lord damage record.** A Lord record that missed the last hits of a real Lord kill would be read as a resign
   (section 1, the check).
3. **"Alive before" uses C4's corrected record,** which put a player down at the 2 s mark in 2 of the 20 raw-checked matches.

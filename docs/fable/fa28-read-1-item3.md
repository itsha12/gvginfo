# Item 3's hand-in read (Fable Analysis 28, 8 December 2026)

Read: README.md, table_dev.traded.md and table_dev.sound.md whole; the shape of the .json. Not read: the code of
r6-killrate 7dae97a0, the "with difference" tables in the .json, how `strength_gap` is blended.

## Verdict

The two fields are what was asked and the hand-in passes (plays the same, 323 Classic, nothing unread). The table is
the right table and is **not ready to show Denning as it stands**. It is the development set (82 matches), it has no
ranges, and the cut that would answer his question is thin in every cell. It becomes his first table at the
checkpoint with the five changes below. Naming the monks inside killrate is fine for this round.

## What the table suggests (development set: to be tested at the trial, none of it a finding)

Rows are a side's damage less their monks, by their monks. "Five on three at eight on eight" is the row 2 / 3 or more.

1. **Strength alone moves the edge about as much as the terms do.** Row 2 / 3 or more: stronger by 200 or more
   +0.72 a minute, within 200 +0.27, weaker by 200 or more -0.40. Row 1 / 3 or more: +0.20, -0.02, -0.43. So "kills
   ahead" was indeed carrying the stronger team.
2. **Death penalty on the monks moves it as much again, both ways.** Row 2 / 3 or more by their monks' death
   penalty: none -0.05, 1 to 15 +0.62, 16 to 30 +0.85 (thin). By our own monks': none +0.48, 1 to 15 -0.33 (thin).
3. **With no death penalty on their monks, a damage surplus at the main fight reads even.** Sound pool (eight on
   eight, nobody away), their monks at no death penalty: 2 / 3 or more -0.03; 2.5 or over / 2 monks +0.08; 2.5 or
   over / 3 or more +0.11 (thin). This is his instinct of R-1089 ("I wouldn't really call it 'expected'") and
   R-1090's "even: kills both ways". If it holds on the counted pool it says the kills at eight on eight come after
   the first monk has died, not from the terms.
4. **"Behind or level" was harsher than either cause alone** (row 2 / 3 or more: -0.18, against -0.05 at their
   monks' death penalty none and +0.27 within 200): it holds the weaker team and the team whose own monks carry
   death penalty together.

## Why it cannot be shown yet

- **The three causes are tangled and the table cuts them one at a time.** The stronger team is the one whose
  monks have no death penalty and whose opponents' monks have it. Each single cut therefore shows some of the
  other two. The cross cut (strength by their monks' death penalty) is thin in every cell on 82 matches.
- **No ranges.** A cell of 1,500 side-seconds holds a dozen kills; +0.3 a minute can be chance.
- **A row is one side of a fight.** Row 2 / 2 monks reads -0.69 in the sound pool: a side with four damage facing
  six. Shown alone it looks like a surplus that loses. Each row needs the terms it usually faces beside it.
- **Death penalty none is also the early game**, when monks have full energy. The seconds into the state and the
  monks' energy are terms of the record already and are not in this table.

## What it needs before the checkpoint (the script only; no engine change)

1. Run on the trial's counted pool, not the development set.
2. A range on every edge, by drawing whole matches again, as the record's table does.
3. The cut that answers his question: **within 200 of level strength only**, their monks' death penalty by our
   monks' death penalty (none, 1 to 15, 16 or more each: nine cells). That holds strength still and shows the two
   death penalties against each other. Beside it the same for stronger and for weaker, cells shown only where not
   thin.
4. Each row with the terms it faces (the other side's damage less our monks), at least for the sound pool.
5. For Denning, only his rows, in his words, with the old "kills ahead" figures beside (his three tables, asked 8
   December): five on three at eight on eight (2 / 3 or more); five on two (2.5 or over / 2); two on one three on
   two (1 / 1); three on two with two monks holding (1 / 2); and the same a player up. The full table stays in the
   file.

One more cut worth a column, not a requirement: point 3 again with the monks' energy band, to see whether "no death
penalty" is "fresh monks" or "full energy".

## Decided by Claude

- Strength stays cut at within 200 and beyond for the checkpoint; the share of side-seconds in each is printed, and
  the cut is the table's, not the engine's.
- Thin stays under 30 matches.

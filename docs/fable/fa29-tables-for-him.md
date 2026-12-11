# Your round 6 tables: what holds against what you said (Fable Analysis 29, 9 December 2026)

From `docs/opus/round6-tables.md` (1,007 matches, the fights as the engine groups them today). Checked against the
script that made it (`krtable7.py`). All rates are kills a minute. "Level" below means the two guilds within 200
rating of each other and no death penalty on either side's monks, which is the fairest cell to read your claims on.
No win chance anywhere.

## First, your question: "what is the 0.72 / 0.46 8v8? isn't it just... the same?"

You are right, and the row's name is wrong. A true eight on eight with five damage and three monks on both sides
**is** the same both ways: 0.62 made, 0.62 taken (Table 3). It has to be: every kill is one side's kill and the
other side's death.

The row called "five on three at eight on eight" is not that. It is **one side's position**: any side with two
more damage than the other side has monks, against three or more monks. It says nothing about head count and
nothing about what the other side has. Looking at who is in it:
- only 44% of the time is the other side in the same position (those seconds add equally to both numbers);
- 23% of the time the other side has only one more damage than our monks (four damage on three, for example a
  runner out or a damage dealer dead);
- **39% of its seconds the side is a player up.**
So 0.72 against 0.46 is "five damage on three monks, often against a team that is worse off". The gap of +0.26 is
the other team being worse off, not the position.

What the row should be called: **"two more damage than their monks, against three or more monks (any numbers)"**.
The same goes for the other three row names. I will have them renamed, and the true mirror rows (both sides the
same) put first.

## The highlights

**1. Five on three at eight on eight: many kills, almost no advantage. Your instinct holds.**
You said (7 December) it probably should not read "expected": lots of kills happen eight on eight because the
fighting is more intense, with neither team at an advantage.
- True mirror, both sides five damage and three monks: 0.62 each way. The most kills of any even fight.
- Level guilds, no death penalty: 0.44 made against 0.31 taken, +0.13 (+0.08 to +0.20). Small.
- Where the advantage does come from at eight on eight: which guild is stronger. The stronger side makes 0.97 and
  takes 0.27; the weaker the reverse.
**Holds.**

**2. "MUCH more in our favour" a player up. Holds, and it is the biggest thing in the table.**
Five damage on three monks, level guilds, no death penalty:
- even numbers: 0.44 made, 0.31 taken;
- a player up: 0.48 made, **0.08 taken**: +0.40 (+0.31 to +0.50).
The player advantage does not make you kill much faster. It stops you dying. **Holds**, with that twist.

**3. Seven on seven is safer, and it protects the weaker team. Holds.**
You said teams run flags to avoid fighting a strong eight on eight, because seven on seven (four damage on three
monks each side) is safer.
- The same two teams in the same match: 0.55 kills a minute each way at eight on eight, **0.19** at seven on
  seven (a drop of 0.36, range 0.32 to 0.41, 223 matches). With a runner out on each side: 0.17.
- The stronger side's kills fall from 0.82 to 0.23. The weaker side's deaths fall by the same. The stronger side's
  own deaths only fall from 0.29 to 0.15.
- The monks' energy is the same in both, so it is not that.
So seven on seven takes away about three quarters of the stronger team's kills. That is exactly the reason you
gave for running against a team that is better eight on eight.

**4. Two damage on one monk at even numbers: not expected to kill. Holds.**
Level, no death penalty: 0.18 made, 0.18 taken, a gap of 0.00 (-0.05 to +0.05). The lowest kill rate in the table.
A player up it becomes 0.22 against 0.03: the kill is there once the monk's side is outnumbered, as you said.
(The other half of your claim, "or his energy is low", is not in this table.)

**5. Two monks hold three damage. Holds, more strongly than you put it.**
A side with three damage against two monks, level, no death penalty: it makes **0.08** kills a minute. A player up:
still 0.08. Two monks hold three damage even when outnumbered, which is what you said.

## The rest

**6. Five damage kills three monks more easily than two kill one, though the ratio is lower.** Level, no death
penalty: 0.44 a minute for five on three, 0.18 for two on one. **Holds** (your "synergy").

**7. Five damage on two monks (a split answered with a monk, a six-damage spike build): both sides at risk.**
Level, no death penalty: 1.38 made, 0.54 taken. The side facing two monks kills three times as fast as anything
else in the table, and it still dies at about the eight on eight rate. **Holds**: "kill them faster than they can
kill us" is the right description, and the side on the two monks is clearly ahead in that race.

**8. Death penalty on the monks is as big as a player advantage.** Not a claim of yours on this table, but the
table says it loudly. Five on three, level guilds: their monks at 1 to 15 death penalty, +0.70 (+0.51 to +0.91);
at 16 or more, +1.08; our own monks at 1 to 15, -0.52. Against +0.13 with none on either.

**9. A player on death penalty is killed more often (your H2). Holds.** A kill attempt kills 28% of the time on a
target at 0, 40% at 1 to 15, 46% at 16 to 30, 55% below 30, and 22% on a boosted target. These are raw shares; the
earlier test that held the fight alike gave about two thirds of each step.

**10. A player killed on death penalty dies again more often (your H12). Holds, but smaller than first read.**
0.32 deaths in the next three minutes at 0, 0.38 to 0.40 on any death penalty. About +0.06, where the first test
gave +0.15.

## What this table cannot tell you

- **Seven against eight from a kill** (how long it lasts and what each team does with it): not built yet.
- **Low monk energy**, a weapon character carrying the flag, the hybrid Ritualist: not in these rows.
- Everything here is on the engine's old grouping of fights. On 82 matches your rows did not move when the
  grouping was changed to your rule, except "three damage on two monks" at the main fight, which reads about a
  third milder. The tables are made once more when the new grouping is switched on, with stand-off seconds (teams
  facing each other out of range) in and out, side by side.

## One thing I would change in how you read it

The "old, by kills ahead" lines look like a strong effect (from -0.40 behind to +1.40 four kills up). Most of that
is simply which guild is stronger: the "by strength" line beside it goes from -0.56 to +1.04 on its own. A team
that is ahead on kills is usually the better team. Read the "level" cells, not the kills-ahead ones.

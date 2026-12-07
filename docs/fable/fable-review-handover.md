# Handover from the Fable Analysis that wrote the day review (7 December 2026)

For a fresh Fable Analysis, to carry on as that session would. Read this, then the four files it names. All are in
this folder (`...\side-session-notes\local_ff49063f-5259-4e32-9104-6d09307c1b6c\`):

1. `day-review-2026-12-07.md`: what was built on 6 and 7 December, every call Claude made, the questions, the review.
2. `day-review-2026-12-07-his-answers.md`: **Part A is Denning's words, whole. Read Part A before anything else and
   give it whole to any Fable that builds the kill ratio.** Parts B and F are what he ruled; C the build list; D what
   to save.
3. `round5-brief.md`: the counts and the build spec for the next round's first two items. Finished.
4. `round5-count/`: the scratch scripts and their outputs (`count.py`, `mutual.py`, `look.py`).

The role: reading and writing only. No engine change, no commit to main, no Train batch, no full run. Checks by
scratch scripts outside the repository (a scratch worktree under `.claude/worktrees/`, removed after; run Python with
`PYTHONUTF8=1`). Never open a `*-SEALED.md` file. Everything put to Denning is set out in full in the chat (R-329),
with replay link and time; "resed", never "raised"; no questions about report wording.

## 1. His words, and how I read them

**The headline he took:** round 4 did not do what it was built for. He asked what fills the gap. Answer given and
accepted: the joining of players into fights rebuilt at its root, then who is the splitting team, then the kill ratio
once, as he described it (R-1084).

**The kill ratio (his long description; Part A).** My reading, which he accepted:
- The kill to make is a **level, not one line**. It depends on damage less their monks (in halves), on whether the
  monk's side is outnumbered **in that fight**, and on the monk's energy.
- Two damage on one monk at even numbers (three on three) is not expected to kill. It is a kill to make when the
  monk is low on energy or his side is outnumbered (three on two). Two monks hold three damage even outnumbered.
- Five on three kills, more so with a player advantage. Monks and damage each have "synergy", so the lines are not
  clean and the measured rate is what the engine should use.
- Both sides can have a kill to make at once ("kill them faster than they can kill us"): a split defended by a monk,
  a six-damage spike build, the 4v4 builds at 1.5 each.
- **The flag game, double runs and splits exist to buy a player advantage or the ratio.** A team runs, a player down
  for a short time each run, until its lead is large enough to stop running and keep eight; the other team must then
  fight seven on eight for a minute or more, or concede the boost. Not defending a solo split gives up NPCs for a
  player advantage at the main fight.
- So every decision (flag run, double run, split, answer to a split, who carries the flag in) is to be read by
  **what it did to the player count and the ratio in each fight, and for how long**, beside what it bought.
- The data agrees with him on all of it (T2, 1,004 matches): two more damage than monks kills 0.38 to 0.51 a minute,
  one more 0.12 to 0.18; a team up a player without its ratio 0.27 against 0.11 level; two on one against a
  low-energy monk 0.30, a high one 0.06; a ratio met only by counting a weapon carrier 0.08, met without him 0.64.

**The flag carrier.** Out of the damage count by the second he carries, never for the whole play (he called piece
3's reading "a big miss"). No execution fault for the kill not made while he carries. Carrying in on a weapon
character where a hand-off to a Mesmer or a drop was open is a decision of its own, a new kind of moment.

**"Gaining on flags"** is not "ahead on flags": ahead is the tally (R-408); gaining is "further ahead in our run than
they are in theirs", the other team's lead shrinking. It explains his two calls no reading fitted (Men v HC 9:49;
Crew v hook 3:45) and his chain calls in hdm v Men. Store both; score "gaining" on his eleven flag words.

**Smaller points.** A state held 10 s is too short to be a moment (set from how long the situations he called
lasted, not under 20 s). The "1.5 flags" stop line is replaced by his own test (a lead large enough to hold them a
player down about a minute). "Seconds to a boost" read as things stand is fine and not a question.

## 2. What is ruled

Filed on main at d8dd6300 by the co-ordinator's report (not checked by me; confirm with `git ls-remote` and by
search in RULINGS). The next ruling is R-1086.

R-1072 to R-1082 (Part B):
- An Assassin with weapon attacks, axe or dagger, is a weapon character for R-1064.
- A side with no damage in a group never holds the job to kill there (narrows R-462).
- A Ritualist by his bar (amends R-457): spear = one damage, and a weapon character; healing or protection = one
  monk, no damage; the common hybrid = half a damage and half a monk.
- Every backline monk's energy pool is 62.
- The pressure line is 55% of maximum health at that moment (amends R-1065's 60%).
- R-1064 is by the second he carries.
- A double run: the next flag by a player other than the capper who sets off before the capper could have got back;
  "late" after the cap; R-472's "home anyway" exclusion stays.
- The usual defender with no Mes/A can be the Word of Censure smite monk.
- 10 s is too short for a moment.
- Ahead and gaining on flags are two things.
- His description of the kill ratio and the flag game.

R-1083 to R-1085 (Part F):
- The levels: expected = two or more damage than their monks; a chance = 1.5 more, or one more against a lone monk
  who is outnumbered in that fight or low on energy; not expected = the rest. Both sides at 1.5: "a chance for both".
- The next round's order (below).
- The flag carried in on a weapon character is a decision of its own; no execution fault while he carries.

Which number is which: read RULINGS; do not trust this list for the numbering.

## 3. The next round (R-1084) and where it stands

Order: (9) the joining of players into fights; (10) who is the splitting team; (11) the kill ratio once, as he
described it; (12) the decisions read by the ratio they make; (13) gaining on flags; (14) damage on one player, the
missing kinds of moment, the facts moved to the main team of R-335, fault B; (15) the acceptance test made strict.
Full text: `day-review-2026-12-07-his-answers.md` Part C.

`round5-brief.md` covers 9 and 10:
- Root of 9: a group is made by chaining nearness, so walkers join two fights (Crew v hook 7:41: sixteen in one
  group, 6,575 across). The engine's own readings of joining, leaving and who trades with whom (R-464, R-374, R-488)
  become the way every group is formed. Count old against new before switching.
- Size: strictly two fights in 2.1% of fight seconds (a floor), over 4,000 across in 12.2%; 761 of 5,428 plays within
  6 s of a strict second (a floor of plays at risk, not a forecast).
- Root of 10: a split is named by ground, so defenders who push a split back become "the split". 62 pairs in 32 of 82
  matches. Its trace can run beside 9; its build waits for 9's branch.
- Held back: Men v HC's calls, as a test the build has not seen.

Before round 4's trial and for the fifth round, by the old co-ordinator's last report: `r4-3` mends piece 3 by the
second; the joiner does the pool at 62, the dead field, the chain link, the moment lengths, and saves the 79 calls
and `accept.py`; `r5-55` moves the pressure line to 55% and runs the fifth round switched on, on round 4. I have seen
none of these results.

What a fresh Fable Analysis should do next, as I would: read each hand-in against his words in Part A, not against
its own brief; check item 9's old-against-new count before anything is switched; write the briefs for items 11 and 12
(the ratio as a measured level; each decision with the numbers it made) once 9 and 10 have handed in.

## 4. Cautions (from the review's Part 4, and what came after)

1. **Nothing built so far changes a report line.** Round 4 stores records; no play moved. Say so plainly whenever
   progress is told to him.
2. **"60 of his 71 moments found" is near chance:** 85% at his seconds against 74% at seconds he did not call. The
   engine stores about six moments a minute where he calls about three. Every acceptance figure is to carry the rate
   at shifted seconds beside it, and to score on the same kind and the same players.
3. **A reading of his words is tested only on calls it has not seen.** Three times in two days a reading was fitted
   to the calls in front of it (his flag words; "level" on the holds; the state "by group"). Hold calls back.
4. **A one-second reading applied to a whole play** was piece 3's fault. Look for the same in anything that reads a
   play's first or middle second.
5. **The fifth round with its switch on has not been run with round 4.** The pressure line roughly doubled the
   pressure records at 60%; round 4's "job held and no attempt" and "outnumbered and not leaving" read them. The
   second and third rounds' tested sizes that read pressure records were measured at 225 and must be run again.
6. **Only the "free" moments have been read against the replay** (eight of ten held after the mend). Ten of each
   other kind before any count is believed.
7. **The stored state flickers:** a stretch's median is 3 s. Fewer, firmer moments before more kinds.
8. **His rulings can sit beside data that differs; build as he ruled and store what lets the data show.** The hybrid
   Ritualist as half a monk: the data shows it in small fights only, not where five or six damage are present.
9. **Saved means on GitHub.** At my last sight not there: his 79 calls as test rows, `accept.py`, ENGINE_NOTES 49.
   The review, his answers, the brief and this note are in this folder only.
10. **A clean merge is not a tested engine**, and a builder's "no play moved" is true only on the branch it ran on.
11. **Never put a figure to him whose basis is still open** (the price is still under review, R-1055: one fit, after
    set 3, the flag decisions and the Lord push). A verdict is a reading, not advice, until a held-out test.
12. He uses no report until the project is done: nothing interim, no wording questions, rounds are Reading only.

## 5. What still waits

- **On Denning:** his marks on set 3 (our own split), on the site under Situations. The sealed results stay sealed
  until he has marked; a fresh Fable Analysis reads the marks. T8 and the one fit of the price wait on them.
- **A question to come, not yet put:** from item 10, when players of both teams leave their main teams at about the
  same second and meet (Men v HC 8:34, four and four), is that two splits or a split and its answer. To be put to him
  with the cases and links once the 62 pairs are read.
- **Not checked by me:** the fourth moved row of piece 3 (HC v Team 10:06) on the carry record; why the builder's
  note has a Men weapon carrier at Men v NwAy 4:22 to 11:16 where the carry record shows none; any builder's
  development-set run; the figures of T1, T2, T2b, T2c, T6, T10 (taken from Fable Analysis 25 and 26).

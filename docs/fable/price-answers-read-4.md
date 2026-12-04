# Cap to cap tested against his own flag words (Fable Analysis 3, 4 December 2026)

On Denning's two points about `docs/fable/price-answers-read-3.md`. Read for this note: his lines F1 to F60 on
`knowledge/tactics.md`, his flag rulings (R-040, R-426, R-472, R-489, R-505, R-553, R-1014, R-1017 to R-1022), and his 67 marks
on the flag advice cards (`data/model/flag_card_marks.json`). I ran nothing. This note replaces read-3's section 1.3, its
questions 1 and 3, and its Part 3. Read-3's sections 1.1, 1.2 and 1.4 and its questions 2 and 4 stand.

**In short: cap to cap fails as the unit of a decision, for both reasons he gives. Most of his examples put two or more
decisions inside one stretch, some decisions are made in one stretch and paid for in the next, and a stretch has no length a
price window could use. I withdraw it. And reading his marked cards showed me that I was wrong about the engine too: its flag
cards already work the way he describes, a question put to a team at an event in the game, the answer read over the time
that follows, and what came of it three minutes on. So the right plan is not a new unit. It is the same form, with the
questions that are missing added and the one question that is not an event in the game (30 s before a boost) replaced.**

## Part 1. For Denning

### 1.1 What I got wrong, twice

- **The unit.** I chose cap to cap because it covers every second of every match. That is the test for a way of telling a
  match, not for a decision. A decision needs a second at which it is made, a price at that second and a window after it. A
  stretch that may last twenty seconds or ten minutes gives none of these.
- **The engine.** I wrote that the engine asks at a second and looks only at what the team did then. That is true of "30 s
  before their boost" and not of the other two. A card you marked reads: "HC's Mes/A sets off for a flag. Team holds the
  stand, boost in 86 s. The answer: Team sends a runner 47 s later. What followed, 180 s on: ..." (Team v HC, 2:57,
  https://gvg.report/report/9b5cdf62-edce-5ca9-a6a4-c02d48c7eb96#map). That is a question, an answer read over time and a
  window. And since 20 November your marks on those cards have "wait: look for a kill first, then send" beside "send" and
  "hold". You have used it 8 times in 67 marks (send 32, hold 23). The thing I proposed to build partly exists. I proposed
  replacing it without having read it.

### 1.2 How a decision lives: a question, an answer, a window

**A flag decision begins when something happens in the game that puts the flag question to a team.** That event is the
decision's second, and the price is read there. **The answer** is what the team then does, read forward until the next such
event for that team, or three minutes: sent at once; waited and then sent, with what the wait got; held; sent a second player;
sent nobody. **The window** is fixed from the question's second, as on the cards now (what followed, 180 s on), and the change
in win chance is shown over it. The stretch from cap to cap is at most a heading under which decisions are listed. It is
never itself a decision, and no price is read over it.

**The questions the game puts to a team about its flag**, as I find them in your words:

| | What happens | The question | In the engine today |
|---|---|---|---|
| A | The match opens | What to do with the flag and the eighth player (F42 to F46) | The opening is a play. Whether each of its choices is told is not checked. |
| B | A player of the other team sets off for a flag | Flag again, stay, or double run (F40, R-489); or wait for a kill first | Yes. Your 67 marks are on these cards and on C. |
| C | Our flag goes in | Send for the next flag now, or keep eight (F1, F2) | Yes ("Run again, or not?"). |
| D | Their flag goes in, and no question about that flag was open (they walked it up with the team) | The same as B | Not checked. |
| E | Our flag is in a player's hands in position at the stand, and they hold it | Cap now, or hold and cap just before their boost (F39, F10, F6, R-040) | Read as a fact (R-553). Its cards were ruled but not yet built. |
| F | Our run fails: the runner dies, the flag is returned, a hand-off is returned (F52) | Run again, or not | No. The return is recorded; nothing is asked. |
| G | The last second at which any living player could still set off and stop their boost, with nobody yet on the flag | Go now, or concede this boost (F18, F55, F56) | No. In its place the engine asks at 30 s, which is no event in the game and is too late (R-1018). |

Beside these, and decisions of their own that you have already ruled: pushing their flagger or answering a push on ours (F47,
R-591), and a hand-off (F52).

**Your example: run, the runner dies, the flag is returned, run again.** Two decisions, as you say. The first is an answer to
B or D ("send"). The death and the return are event F, which puts the question again, with its own second, price and window.
The engine does not ask F today. That is the gap your example found.

**A ten-minute stretch.** Take a team held in its base while the other team holds the stand from 10:00 to 20:00 (the times
are an illustration, not a measured match):
- 10:00, their flag goes in (B or D). Price read at 10:00. Answer: nobody sent. Window to 13:00.
- About 11:15, the last second a run still fits (G). Price read there. Answer: concede. Their boost at 12:00 gives them, say,
  30 points of morale across the eight. Window to 14:15.
- About 13:15, G again for the boost of 14:00. A new second, a new price, a new window.
- 13:40, the team does send; the runner dies at 14:05 and the flag is returned (F). Run again, or not: its own second.
- About 15:15 and 17:15, G twice more. By now the other team stands at the full +10%, the boost gives it nothing, and by your
  own account (F55) conceding can be right. The record says so beside the decision.

So ten minutes is five or six decisions, each read at its own second with its own window. Where two windows overlap, the
ledger already shares a swing between the plays open at that time. And through all of it the other plays on that team (held
in its base, down in numbers, a split) are named beside each decision, which is your "what makes a run cost too much".

### 1.3 Your examples, run through cap to cap

"Decisions" is how many separate decisions the example puts in one stretch from cap to cap. "Question" is the letter above
that holds it in the form of 1.2.

| # | Your example (source) | Decisions in one stretch | Where cap to cap fails | Question |
|---|---|---|---|---|
| 1 | They leave one back, we are eight: send one back too, or hold and wait for them to cap first (F42) | 1 | Holds | A |
| 2 | Both leave one back: cap first, or play the 7 v 7 (F42) | 1 | Holds | A |
| 3 | They bring no flag at all: cap or hold (F44) | 1 | Holds | A |
| 4 | Who they bring the flag up on, and when they transfer it (F45, F53) | 2 | The hand-off is a second decision in the same stretch | A, hand-off |
| 5 | Our flag is on our split defender: cap first to free him, send him home, send another back at once (F46) | 3 | The third is made in the first stretch and paid for in the second | A, C |
| 6 | Leave a player back and cap first: down a player about 45 s (F49) | 1 | Holds | A |
| 7 | They leave to flag: flag again, stay, double run (F40, R-489). Team v HC 2:57, link above | 1 | Holds, but the question often falls in one stretch and the answer in the next | B |
| 8 | Wait for a kill first, then send (your mark "wait"; F34). Team v HC 3:46, same link | 1 | Holds | B |
| 9 | Cap as soon as reasonable after them (F5) | 1 | Holds | B, D |
| 10 | Up on flags, the runner may wait before capping if the backside is outnumbered (F6) | 2 | Getting into position and capping are two decisions | B, E |
| 11 | A flag in hand: get in position, then cap at once or hold until just before their boost (F39, F10, R-040) | 2 | The same | E |
| 12 | A backup flag beside the stand; needing 1Y or 2Y for the next flag (F1, F2) | 1 | The decision is made at our cap and pays only after their next cap, in the next stretch | C |
| 13 | Double running, one waiting back; a double run before our own cap or at any point (F16, F58) | 1 | The same: decided in one stretch, paid in the next | B |
| 14 | Half running, with the hand-off contested (F16, F17, F52) | 2 | The hand-off and its return are inside one stretch | hand-off, F |
| 15 | A flag dropped in base and picked up much later: deciding not to run, perhaps to run later (F33) | 2 | Not running, then running, in one stretch | B answered "wait" |
| 16 | Not running on purpose: death penalty, under pressure, would be wiped (F18, F56, F60) | 1 for each boost | In a long stretch it is asked again at every boost | G |
| 17 | A split on our NPCs so the runner cannot be spared; collapse, then take a flag on the way back (F60) | 2 | Wait, then run, in one stretch; the reason is a split | B or G, with the split named |
| 18 | The gamble: sit in the pit, ignore the flag, hope the split wins (F60) | many | The ten-minute stretch | G at each boost |
| 19 | Contesting a boost is worth less the nearer they stand to +10% (F55). hdm v One 10:34, https://gvg.report/report/0121638f-833a-5966-a282-d3a89894da44#map | 1 | Holds; it is a fact on the decision | G |
| 20 | We cap, they cap, we try to kill for a minute, then send with about 60 s left (F57, F58) | 2 | "No runner" after our cap is in one stretch, "wait, then send" in the next | C, then B or D |
| 21 | Hold the flag about 1:55, cap, then send no one for a minute (F58) | 2 | One plan across two stretches | E, then C |
| 22 | Run, the runner dies, the flag is returned, run again (today) | 2 | Two decisions in one stretch | B or D, then F |
| 23 | Who runs: the flagger, a frontliner, a player from a split or the res; running on the 8 monk (F59, F19). Book v Apes 11:58, https://gvg.report/report/0408be72-d8e9-570b-a194-6690f709c11a#map | 0 | Not a decision of its own: a fact on every send | any |
| 24 | Pushing the flagger; help sent to a flagger who is pushed (F20, F21, F41, F47) | its own | Not a flag-run decision at all (R-591) | its own |
| 25 | While the runner is out, the team plays safely; an extra damage sent back to help the run; the backside falls back once he is capping alone (F7, F11, F12) | 1 to 2 | These are about the main team during a run, which a stretch does not tell | facts on the answer to B; not checked whether read |
| 26 | The team that capped first is behind on flags; losing the stand just before a boost is normal (F25, F26) | 0 | Not decisions: readings of the flag position | none |

**The count.** Rows 1 to 22 are decisions about running a flag. Of those, 8 hold as one decision in one stretch (1, 2, 3, 6,
7, 8, 9, 19). The other 14 fail in one of three
ways: two or more decisions in one stretch (4, 10, 11, 14, 15, 17, 22), a decision made in one stretch and paid for in the
next (5, 12, 13, 20, 21), or a decision asked again and again in a long stretch (16, 18). The form of 1.2 holds all 22. Two
things in it are not yet checked against the engine (the opening's choices, and row 25).

### 1.4 What changes in the plan, and in my four questions

**The plan.** Not a new record that replaces the flag cards. The flag cards as they are, with:
1. question F added (our run fails: run again or not);
2. question E built (a flag in hand in position: cap or hold), as you ruled in R-553;
3. question G in place of "30 s before their boost";
4. questions A and D checked, and built where they are missing;
5. on every card, the facts I listed last time: who went, how many players were on the flag, what the wait got, what the
   boost would give, and what else was running on the team.
The measure stays: what a team spends is players away from the fight, and what it buys is time on the stand.

**Question 1, new options. What is a flag decision built on?**
- (a) A question the game puts to a team, its answer read over the time that follows, and a fixed window: the form your
  marked cards already have. The list is A to G above.
- (b) The stretch from cap to cap. I no longer propose it.
- (c) Something else you name.
- Recommended: (a). What I need from you: is the list A to G complete? What else in a match puts the flag question to a
  team, that is not on it?

**Question 2, unchanged.** Should "could not run" mean that no living player could have made the run in time? Recommended:
yes. It amends R-1014.

**Question 3, changed.** I withdraw "replace all three flag questions": two of them are sound and carry your marks. What is
left: **should "30 s before their boost" be replaced by the last second at which any living player could still have set off
(G)?**
- What the data says: at 30 s, 839 of 1,025 teams that sent no flag could no longer run.
- (a) Yes. (b) Keep 30 s. (c) Ask at no fixed point before a boost; let B, D and F carry it.
- Recommended: (a). It is the last moment the choice exists, and it is asked only when nobody is yet on the flag.

**Question 4, unchanged.** One more fit of the price before the end, in which its three known blind spots are tried.
Recommended: yes.

## Part 2. Rulings

- **R-1024.** A stretch from one cap to the next is not a flag decision (2026-12-04, on Fable Analysis's proposal of it as the
  flag record's unit). One stretch can hold two or more decisions: a team decides to run, the runner dies, the flag is
  returned, and the team decides to run again. Caps can be ten minutes apart. A flag decision has its own second, at which the
  price is read, and its own window over which the change in win chance is shown. The proposal is withdrawn.
- To the note on R-1019: the cap-to-cap unit is withdrawn as the boost-clock unit was. Proposed in its place, not yet ruled:
  the form of the present flag cards (a question put by an event in the game, the answer read over time, a fixed window), with
  the missing questions added (`docs/fable/price-answers-read-4.md`).
- Waiting on his answers: questions 1 to 4 as they stand in 1.4.

## Part 3. The count asked of a builder (replaces read-3's Part 3)

For an Opus builder, read-only, not urgent, behind the round's builds. Nothing is built into the engine.

**First, say what exists.** For each of A to G: is it asked today, by which reading, and how is its answer read (how long
forward, which answers)? Quote one card of each kind that exists. This is from the code and `docs/ENGINE_NOTES.md` sections
15 to 19 and 22, not from a run.

**Then count, over the counted matches**, from the engine's existing readings and with no new threshold:
1. how often each of A to G happens a match, and for B and C how the answers divide (at once, waited then sent, held, a
   second player, nobody), with decisions and matches;
2. F: a runner who dies carrying, a flag returned, a hand-off returned; how soon the team ran again, or that it did not;
3. E: a flag in a player's hands in position at the stand for 15 s or more while the other team holds it; when it was capped
   against their two minutes;
4. G: for each boost that landed or was stopped, the last second any living player could have set off, whether anybody was
   on the flag by then, and what the boost gave (`Moments.boost_worth`);
5. his point, measured: the number of questions in each stretch from cap to cap (how many stretches hold 0, 1, 2, 3 or more),
   the length of those stretches, and how many matches have no boost at all;
6. for "no runner yet" after a team's own cap (760 decisions, finding 6): the ruler's gap split by whether somebody set off
   in the next 60 s, and by whether the team made a kill in that time;
7. ten matches drawn at random, each with its questions listed in order with times and link, to be read against the game.

**What I expect:** most stretches of a minute or more hold two or more questions; F happens about once a match; G with
nobody on the flag is rarer than the 30 s question made it look. I may be wrong on each.

**Do not:** build a play, change a reading, or name a better call. Every figure with its matches and a range; under 30 matches
is "too few". What cannot be read is counted and named (R-460).

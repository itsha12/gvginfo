# Round 6, item 5: the first reading from the stored decisions (a design, for Denning before anything is built)

Fable Analysis 28, 8 December 2026. For `docs/fable/round6-item5-design.md`. Nothing here is built. It is a new kind
of reading, so it goes to him first (R-899), and no play reads it until he says it is ready (R-496). Section 7 holds
the four questions for him, set out in full. No report wording is asked and no win chance is used.

## 1. What it is for

His aim (7 December): a report that "sees games like I do", that "replaces my own intuition on what is right with
data telling us what the actual numbers say about what the right play is; with execution showing when right calls
don't end with the advantage expected". And: flags, double runs, splits and the answer to a split are played "to
get to the ratios we want in order to kill" (R-1082).

Round 5 stored the two halves. For every second of every fight, each side's terms (bodies, attackers, damage and
monks in halves, the lower monk's energy, why the numbers are what they are: `kill_terms`). And every decision with
its own window (`decisions`: a flag run, a double run, the wait after a cap, a flag on the ground, a split, the
answer to a split, a flag carried into a fight). Nothing reads either yet. This design is the first thing that
does: **each decision told as a trade**.

## 2. The reading: a decision is a trade, in the game's own units

For each decision, four things:

1. **What it paid.** The players it took out of a fight and for how long; what that did to the terms of each fight
   they would have stood in; and so the kills teams usually make and lose on the terms as they were, against the
   terms with those players back.
2. **What it bought.** In the fight: the same count the other way (a split that pulls three defenders to hold four,
   and leaves the front three against four). Elsewhere: the flag (a cap, the tally, who is gaining, a boost made
   safe or denied), NPCs, and the choice it put to the other team (section 4).
3. **What it usually comes to.** From every counted match the game is not in: on those terms, at a team in that
   state (item 3: its strength and the death penalty on its monks), the kills a minute each way, times the seconds.
4. **What this team got.** The kills each way, the flag, the NPCs, as they happened. Where the terms gave a kill to
   make and none came, or a death came on terms that do not usually give one, the execution reading already built
   says why (the kill attempts, the saves, the prots, the energy), linked from the decision.

Units: seconds on each set of terms, usual kills each way, flags and boosts, NPCs. No win points.

**It is a reading, not advice.** It says what the decision traded and what such trades usually return. It does not
say the other choice was better. That was tried and is closed (R-1038): teams choose their call, so the teams who
ran and the teams who stayed in "like spots" are not alike, and no such verdict held on unseen matches. Whether a
call is the better one still comes from his hypotheses, tested on their direct results. This reading supplies the
sizes those tests and his own judgement need.

## 3. How "what it did to the numbers" is counted

**With and without.** At each second of the decision's window, each fight's terms are read twice: as they were, and
with this decision's players counted back with their main team. The difference is what the decision did. The other
team's players stay where they were in both, so its decisions are not mixed in. The usual kills are read for both
sets of terms; the gap between them, summed over the window, is the decision's price in the fight.

This answers the overlap in the record (flag runs cover 62% of team-seconds on the development set, splits 35%,
answers 27%): each decision is credited only with its own players, and two decisions of one team running at once
each show their own part. A double run and its flag run are one trade, not two (the record's gap 2).

**The usual is read at the start as well as over the window.** A stay that is winning lasts longer, so "kills over
the stay" flatters long stays (Fable Analysis 27 found exactly this and did not report it). So each decision also
carries what teams usually got from that start, whatever the decision then became. Where the two disagree, the
start is the one to trust.

**A cause is kept apart.** A team already a player up from a kill is a team already winning (R-557). The terms
carry why the numbers are what they are, and a decision made while the other team is a death down is told beside
that, never as the decision's own gain.

**A cell too thin says so.** Each usual figure carries its count of matches and its range. A decision on terms seen
in too few matches is told with its seconds and its terms and no usual.

## 4. Each kind

| Decision | Pays | Buys | The other team's choices it sets up |
|---|---|---|---|
| A flag run | the runner's seconds away, and what the fight's terms are without him (nothing, for defence, when a weapon character carries inside the fight: R-1086) | the cap, the tally, a boost made safe or denied, their runner drawn out | run again, stay, double run (his line F40); push the runner; split |
| A double run | two players' seconds away | the flag made safe sooner; the capper back sooner | the same |
| The wait after a cap, and keeping eight (R-1087, R-1095) | flag: from the last second a run would still have got there in time (section 5), the lead given up and the boost risked | seconds at eight against seven, or eight against eight, on those terms | concede the boost, or risk a sustained seven against eight (his words, R-1082) |
| A flag carried into a fight (R-1085) | a weapon character's damage while he carries | no player sent away; the flag near the stand | none; three branches, each a trade: carried in, handed off, dropped |
| A split | the split's players out of the main fight; its own danger: the seconds it could be outnumbered before its help arrives (item 2b's space; R-1093, two teams until merged) | NPCs; the ratio in its own fight and at the front; space | push the split out (an answer, or a full collapse), push a flag out, turtle; a split of their own (a base trade, R-1091) |
| The answer to a split | who was sent, in halves (nobody, a monk, a damage dealer, more), and what the main fight's terms became | the split held or killed; NPCs kept | none of its own: it is the reply |

**Keeping eight** has three forms (R-1095): the team ahead stays; the team behind does not run; nobody caps first,
which is zugzwang only when both teams have a flag to cap with. Where both teams keep eight there is no decision to
read: the play is the fight, and it is told as the fight. The stay may come more than once in a lead (R-1087): each
wait is its own trade, and a second try is told after the first, with what the first left (their monks' energy).

**A split is read as he read Crew v hook** (fae27012, 4:40 to 7:10): what it did to the ratio in each of the two
fights; which choice hook took (it answered with three and kept four at the front, then turned at 6:40); what Crew's
four took meanwhile (an archer and two knights by 6:38); what the front made of three against four (hook's 8 Monk
killed at 6:15); and the danger the four ran, from how near hook's players stood and how long before Crew's main
team could reach them.

## 5. When a wait starts to cost

A team that is ahead does not have to run at once (his line F6; a flag in hand is a timing choice, F39). So a wait
is free until the last second at which a run from where the runner stands would still cap in time: before their
cap, or before their boost lands. R-1014's three tests already read that with no hindsight (the runner alive, a
flag to carry, the run fits at his usual pace). From that second the team is giving up flag for the fight, and the
trade starts there. Before it there is nothing to price, however long the wait.

This needs no line for "how long is a stay" (R-1080 said 10 s is too short and left the length open): the game
gives the second.

## 6. What must be true first, and how it is tested

**Before it is built** (round 6's items, and the record's known gaps):
- the fights and who is in them (item 1); which group is the main team, the split and the answer (item 2);
- the usual read at a team's own state (item 3); gaining on flags and the flag's state each second (item 4);
- a wait that goes on past the team's own boost has no window after it (hdm v Men, Men's sit to 9:19): mended;
- the table of usual kills on each set of terms is made at a trial, read for each match from the matches that do
  not hold it.

**The build, in a later round, in this order:** the with-and-without terms stored on each decision; the usual at
the start and over the window; the trade as a stored record beside the decision, nothing reading it; then the hand
check; then ten decisions put to him as trades to mark.

**How it passes.**
1. Read against the replay, decision by decision, on a handful of games: Crew v hook fae27012 (the split, 4:40 to
   7:10); One v ohno 1036f735 (corrected 8 Dec: One's flag in hand at the stand from 0:32 to 0:52 with nothing capped, then put down and back at One's spawn at 0:53.6; ohno's flag lying in ohno's base, where it was put before the clock, until 4:10; the reading of the wait is asked of him); SKT v Team ca9fff05 (0:35, both keep eight: no decision); cope v One f30bb176 (8:59 to 9:55, numbers
   from kills kept apart); Men v HC 9:49 and Crew v hook 3:45 (gaining).
2. His 79 commentary calls as a check, not a test: every session has read them.
3. The held-out test: a commentary of his not yet seen (a long eight on eight to a Lord push or 28:00). It is the
   only place a stay would be called by him.
4. The usual figures: each is made from matches that do not hold the game it is used on, and a figure is shown only
   where it holds on those.

**What it will not do.** Name the better call. Read a decision on the Lord or at 28:00 (those proposals wait).
Word anything for the report. Use the win chance.

## 7. For Denning: four questions

**Q1. Is a decision told as a trade the right form?**
In GvG terms: for each flag run, wait, split and answer, the report's raw material would be "this is what it took
out of the fight, this is what it bought in the fight and on the flag and NPCs, this is what teams usually get from
that, this is what you got". It would not say "you should have stayed".
- (a) Yes: the trade, with sizes, and the better call left to the hypotheses. *Recommended.* It is what the data
  can say truthfully, and it gives execution its place: the gap between the usual and what the team got.
- (b) The trade, and also a verdict where the numbers are lopsided. This was tried for flags and did not hold.
- (c) Something else you have in mind.

**Q2. Is "the same fight with those players back" the right way to say what a decision did?**
Example: a runner leaves a fight of eight against eight; for 40 seconds it is seven against eight. The reading
would compare what teams usually kill and lose at seven against eight on those terms with eight against eight on
those terms, for those 40 seconds, and call the difference the run's price. For Crew's split of four, the same: the
front as it was, three against four, against the front with the four in it.
- (a) Yes. *Recommended.* It is simple, it is the question "what did sending him cost us in the fight", and it
  keeps two decisions running at once apart.
- (b) No: the players would not simply have stood in the main fight (say how you see it).
What to weigh: the players put back are counted as average for their kind, so a great runner or a weak split
character is not seen.

**Q3. Does a wait start to cost at the last second a run would still have got there?**
In GvG terms: after your cap you are ahead. Waiting costs nothing while your runner could still set off and cap
before theirs caps or their boost lands. From that second you are keeping eight: paying flag for time in the fight.
The engine would start the trade there, and read nothing before it.
- (a) Yes. *Recommended.* It matches F6 and F39, and it needs no chosen length for a stay.
- (b) No: the choice is made earlier or later than that (say when you would call it in a game).
The same test would serve the team behind: it is keeping eight from the last second its run would still have
stopped their boost.

**Q4. Are these the choices a decision puts to the other team?**
The reading would name which one the other team took, from its own stored decisions.
- After your flag run: run again, stay (keep eight), double run, push your runner, split.
- After your split: answer it (with a monk, a damage dealer, or more), collapse on it with the whole team, push a
  flag out, split themselves (a base trade), turtle, or ignore it and fight the front.
- After you stay: run and fight a player down, or keep eight too and give up the boost.
Recommended: these lists, unless one is missing or one is never a real choice. "Push a flag out" and "turtle" are
from your account of Crew v hook; "ignore it and fight the front" is from your line S41.

## 8. Decided by Claude (his to overrule)

- Units are seconds on terms, usual kills each way, flags and boosts, NPCs; no win points.
- A double run and its flag run are one trade. A second stay in one lead is its own trade, told after the first.
- A decision made while the other team is down from a kill is told beside that cause, not as its own gain.
- A figure from too few matches is not shown; the count and range ride with every figure.
- The usual is read at the start as well as over the window, and the start is trusted where they differ.

## 9. Checked, and not checked

Checked against: R-1014, R-1038, R-1078, R-1080 to R-1095, R-557, R-899, R-496; his lines F6, F39, F40, S8, S41,
S42 ("whether a split paid cannot be said in general": the trade says what it paid and bought, not whether it
paid); the record as ENGINE_NOTES 50 and 51 describe it, with its five gaps. Not checked: his older marks on flag
cards and split rows one by one against this form; whether the table has matches enough once the cause, the monk's
energy and the team's own state are all terms (item 3 will show); the code of `decisions.py` beyond its header;
that "with those players back" can be read on the new groups before item 1 is in.

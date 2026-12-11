# Fable Analysis 29, read 1: Denning's answers of 8 December (late night) to Fable Analysis 28's items

Read for it: his message whole; `docs/fable/round6-item5-design.md`; R-408, R-946, R-1014, R-1017, R-1023, R-1038,
R-1045, R-1049, R-1055, R-1081, R-1082, R-1086, R-1087, R-1089, R-1090, R-1095 in the register; his lines F2, F6,
F38, F39, F40, F43 on the tactics page; the review key, searched by game for One v ohno and hdm v Men.
Not read or counted: any replay, any branch's code, the stored decisions. Where a point rests on a count that has
not been made, it says so.

## (a) Do his answers change the direction?

**Item 5's design: yes, in five places. Its form stands.** He agrees that a decision is told as a trade and that
what it did is read as "the same fight with those players back", "generally, subject to what my answers say above".
What changes:

1. **When a wait starts to cost (section 5) was wrong and is replaced.** The design had a wait free until the last
   second a run would still get there. He says waiting is never free: "You start losing flag advantage (or potential
   flag advantage) as soon as you are not running." The cost stops only at a full back-up: the stand capped, their
   flag at its spawn with nobody running, and a flag of ours in hand by the stand or safe on the ground by it. The
   design cited his lines F6 and F39 for "free"; I read them again. F6 says a team up on flags need not cap at once
   when its backside is outnumbered, and F39 says a flag in hand is a timing choice. Neither says a wait costs
   nothing. That was a misreading, and it is the same kind as WRONG-TURNS 48 to 50: a rule reasoned from his words
   and not set against them.
   His own tally (R-408) already measures what he describes: 1 for the stand, plus the share of the next run
   already done, plus up to half for the following runner back at the spawn. His "max" in this answer is that tally
   at its top. So the cost of a wait at any second is the tally the team would hold had it kept running, less the
   tally it holds, and it stops growing at the full back-up. No chosen length for a stay is needed, as before.
2. **A flag run pays more than the runner's seconds.** Two costs he names: the carrier cannot split or defend a
   split (the run costs options), and he has no weapon sets while he carries (spikes land off his shield set, no
   40/40 set, so more interrupts on him, less output, more risk of dying). He is unsure whether to leave these out.
   Nothing is interim (R-1023), so I decide it below: the second is a count on stored data and goes in; the first
   is stored as what happened, with no size.
3. **A flag run also buys safety.** This is new and it matters most. "It is a numbers play still but one that's not
   quite captured in just 'can we kill' and that is 'can we avoid deaths'." A team facing a side stronger eight on
   eight runs flags to make it seven on seven, four damage on three monks each way, and a team playing for 28 wants
   NPCs and no deaths more than kills. So the trade must carry kills made and deaths taken as two figures, each
   with its usual, never only the edge between them. A run that lowers both alike has bought safety and paid kill
   chances. Whether that was right depends on what a death and a kill are each worth to that team at that second,
   which is his win-points question (section b).
4. **Flags and splits are separate decisions with separate answers.** The design's lists of "the other team's
   choices" mixed them. Read from his answer: the flag choices when the other team leaves to run are run again,
   stay, or double run (his line F40); whether to split is its own choice at any time, and a team that has split
   still chooses at its cap whether to run. Against a split: answer it with some players, collapse on it with
   everyone, or leave it and fight the front; a split of their own is a base trade (R-1091). A turtle is not a
   choice of its own: "a turtle is really just a full collapse that never leaves the base."
5. **The answer to a split buys as well as pays.** The design gave it nothing of its own. He says it "may also buy
   the ratio in its own fight and at the front". This bears on question 3 below (who goes back when a split is
   priced), which I raised in my read-in before his answers came.

A double run pays as a flag run does (the fight's terms without him, and the two costs of point 2) and buys the
tally and their runner drawn out.

I will replace the design's sections 2, 4, 5 and 7 in place once he has answered questions 1 and 3 below. Nothing
of item 5 is built this round, so no builder waits on it.

**The main-team design: not changed.** He has not answered its two questions. One thing bears on it: he does not
know what "a knot" is, so the question the fights and the main team both wait on is not answered. It is rewritten
in section (c).

**Round 6's close: not changed.** It still waits on his answer to the main-team design's question 2 and on the
split-space hand-in. His two answers on item 4 confirm what `r6-flags` built (a flag left in its own base before
the doors open reads as at home; `held_s` is stored). Calling the trend of the holds "gaining" is a name on a
stored figure and goes on the next round's list.

**The check of his tables with the fights switch off and on (my read-in, point 1): go ahead as planned, with two
rows added** to `denning.md` by the script: four damage on three monks on both sides at seven on seven, beside five
on three on both sides at eight on eight, each with kills made and deaths taken a minute and not only the edge.
That is his claim of point 3 read straight from the table: seven on seven with a runner out each side should show
fewer kills both ways.

## (b) His question on win points

His question: "if we are measuring the what it did to the numbers, does this not naturally flow to win points? At
Time A I make a decision, the cost on average is 0.3 flags, and the result is 0.4 kills. Can we not just see the win
price at that moment before the decision and then apply the cost and result to get what the net is? And that will
tell us if it was the right decision?"

**Yes. That is where it goes, and it is the only way to get there.** A flag run paid in flags and bought in kills
cannot be netted in either unit. The one unit both convert to is the chance to win, read at that second of that
game: a kill is worth more with their base res far off than with it close, and a third of a flag is worth more
when a boost is near than when the team is already at full morale. His third point makes it sharper: a team
playing for 28 values a death avoided above a kill made, and only the price at that spot can say by how much. So
the design's "no win points" was a limit on what this round stores, not on the end. It should have said so.

**Why the trade is stored in the game's own units first.** Three reasons, in order of weight:

1. *The price is being reviewed and is fitted once more, later* (R-946, R-1055: after the readings of our own
   split, the flag decisions and the Lord push exist). Seconds on terms, kills, deaths, flags and NPCs do not change
   when the price is fitted again. A net in win points made today would be made again after the fit. That is also
   why no win-chance figure can be shown to him now: any I gave him would rest on a price still under review.
2. *The price has to be able to value each side of the trade, and that is not yet checked.* It is known to size a
   death by the seconds to the base res and by who is left. Whether it gives a fair worth to a part of a flag
   advantage, to an NPC in a game going to 28 (his own doubt, R-968: not shown either way so far), or to a team
   that is safer at seven on seven, is not known. Each becomes a check the fit must pass, added to the list R-1049
   already holds: a team said to be at 80% wins about 80% of the time, in spots that differ only by that thing.
3. *The two sizes must be true of this team in this spot before they are netted.* "0.4 kills" is what teams on
   those terms usually make. A much stronger team makes more on the same terms, and a team whose monks carry death
   penalty loses more. That is what round 6's item 3 is for (the usual read at the team's own strength and its
   monks' death penalty). Until the usual is right for the team, a net would mostly say which team was stronger.

**"Decisions that cost more than they gain would be wrong decisions?" Yes, with two things said beside it.**
- Each size is an average with a range, and so is the net. Many decisions will come out as close trades, and that
  is true to the game. A decision is called wrong only where its net is clear of its range.
- A verdict made this way is still tested before a report says it (the project's rule: a verdict is a reading, not
  advice, until it shows a gain on matches it has not seen). The earlier attempt to name the better flag call
  failed that test. This route is different in the way he approved on 4 December (R-1038): the sizes come from
  results that can be seen and tested one at a time (kills on given terms, the flag in), and the price is applied
  after, instead of reading the win chance straight off teams who made each call.

And it gives execution its place, as he asked for: a decision whose net was good on the usual figures and that
still lost ground is a right call that did not end with the advantage expected, and the execution reading says why.

So the order I propose is question 1 in section (e).

## (c) The question on small groups inside a fight, in plain words

(This replaces the question that used the word "knot". By a knot Fable Analysis 28 meant a few players fighting each
other a short way off from the rest of the same fight. The word is dropped.)

**When a few players are fighting each other a little apart from everyone else, is that part of the same fight, or
a second fight with its own numbers?**

Why it matters: the engine counts the numbers of every fight (seven against eight, five damage on three monks).
Count the same seconds as one fight or as two and the numbers come out differently, and so does every kill it says
was there to make.

You have told us two cases where a small group **is** its own fight: at Men v RACK 15:20 the Men players who chased
RACK's monk to the front door, and at Men v hold 10:40 the three defending by the split. The rule that gets those
right also cuts up ordinary fights at the flag stand. Three examples, the third being the chase for comparison:

1. **HC v cope**, https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map, **1:20 to 1:30.** HC's Hammer
   is on cope's Mes/A and 8 Monk at the flag stand, well past his own team. The engine reads two fights: the
   Hammer against those two (1 v 2), and the other six of HC against the other five of cope (6 v 5). At 1:20 the
   Hammer is 3,441 from his nearest monk, and cope's 8 Monk is 1,730 from cope's 7 Monk. By 1:30 cope's two monks
   are 926 apart and the Hammer is 1,970 from his.
2. **Dz v Team**, https://gvg.report/report/15a20f7a-0112-519a-a5f9-797a6822bf1b#map, **6:28.** Two of Dz's smiters
   are fighting Team's Stand Mes and Ritualist. The engine reads that as a 2 v 2, and a 6 v 4 beside it, both at
   the stand. Dz's two are 3,256 from Dz's one monk; Team's Prot is 1,368 from its Stand Mes.
3. **Men v RACK** (the chase you said was right),
   https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map, **15:10.** Men's nearest monk is 1,449 from
   the nearest chaser. RACK's 7 Monk, the one being chased, is 2,943 from RACK's Prot.

So distance from your own monks does not separate them: the Hammer in example 1 is further from his monks than the
chasers in example 3.

In examples 1 and 2, what do you see?
- (a) **Two fights, as the engine reads them.** The Hammer's fight is 1 v 2 and the main fight is 6 v 5 while he
  is there.
- (b) **One fight, because the team being dived on is still together.** cope's Mes/A and 8 Monk still have cope's
  other monk near, so the Hammer is fighting cope's whole team: one 7 v 7. The chase differs because RACK's monk
  had left his team as well. (Measured, this makes one fight at HC v cope 1:30 but still two at 1:20 and at Dz v
  Team 6:28, where the dived team's monks are just out of range of each other.)
- (c) **One fight for another reason.** For example: everyone is still at the stand and nobody has run off toward
  a door; or the players dived on are holding their position, not running away. Say what you look at.

No recommendation. Your call on examples 1 and 2 themselves (one fight or two, and what makes the chase different)
is what is needed.

## (d) Rulings his answers settle (for a builder to file on main, from R-1096)

- **R-1096.** One v ohno, on the corrected facts: One was not in zugzwang at the stand and should have capped
  (One's flag in hand within a second or two of the stand from 0:32 to 0:52, ohno's flag lying in ohno's base).
  (2026-12-08, Fable Analysis 28's read of round 6 item 4, question 1: "on your corrected description, yes One was
  not in zugzwang, they should cap.") Confirms R-1095's corrected example; the words "his confirmation of the
  reading asked" come out of R-1095.
- **R-1097.** A flag carried before the doors open and left in its own base is a flag at home. (Same answer: "Yes
  leaving the flag at home is usual in some situations and should be read as a flag at home. It's basically the
  same as just not taking the flag at all, it just moves it a small bit up at no cost (game hasn't started yet).")
  Confirms what Fable Analysis 28 had decided: it counts as at home for whether a team can run (R-1014) and for
  keeping eight (R-1095).
- **R-1098.** "Gaining on flags" is also said across exchanges of caps: an advantage built or lost over several
  runs. (Same read, question 2, option a: "Yes, that is what I meant. With running flags, often an advantage is
  built (or lost) over several flag runs. That is what I meant by gaining." hdm v Men 3:53,
  https://gvg.report/report/0f1fd794-46cd-5fb1-a661-a7ec5f1cbadd#map: Men's holds 68, 66, 30 s, hdm's 10, 13, 18 s.)
  Adds to R-1081: two readings are stored, who is further along its run this second, and the trend of each team's
  holds from one exchange to the next, which says nothing before two exchanges.
- **R-1099.** A wait after a cap is never free. A team that is not running is giving up potential flag advantage
  from the second it stops, until it has a full back-up. ("waiting always costs SOMETHING in terms of flags until
  you have a full back up (that is, when you flag is capped and you have a flag in hand right next to the stand, or
  safe on the ground right next to the stand). Once you cap, if you wait, it is not free. You start losing flag
  advantage (or potential flag advantage) as soon as you are not running." And: "If we just cap stand and wait,
  even if they don't run, we are at 1.0 flag advantage, and we are 'costing' the potential flag advantage we could
  have.") The most a team can hold: the stand capped, nobody of theirs running, its flag in hand by the stand, and
  its double runner waiting back at the spawn, which he calls unrealistic as a waste of a player. Answers item 5's
  question 3 against its recommendation; replaces the design's section 5. Read by Claude as: the cost is measured
  on R-408's tally, as the tally the team would hold had it kept running less the tally it holds. Adds to R-1087
  and R-1095.
- **R-1100.** What a flag run and a double run pay, beyond the runner's seconds and the fight's terms without him:
  the carrier is not there to split or to defend a split, and he has no weapon sets while he carries. ("A flag
  carrier is generally unavailable to split or to defend splits. So a flag run costs options. [...] the flag player
  doesn't have use of weapon sets when he is carrying the flag. So he always takes spikes not on shield set and
  doesn't have 40/40 available to cast. That means more rupts, less offensive output, and more death risk.") A
  double run pays the same and buys the tally and their runner drawn out. He was unsure whether to leave the two
  costs out ("maybe we want to ignore this for now? I'm not sure"); see "Decided by Claude".
- **R-1101.** Flags are also run to avoid deaths, not only to make a kill. ("It is a numbers play still but one
  that's not quite captured in just 'can we kill' and that is 'can we avoid deaths'. A team that is very strong
  8v8, sometimes we want to run lots of flags just to avoid fighting 8v8. [...] we just want them to have to keep
  running (or to give up the boost) so that we are a bit safer fighting 7v7 (because it's 4 damage v 3 monks on
  both sides). An example is if we are playing for 28, our goal is lord damage so kills matter slightly less for
  us. Our goal is NPCs and stalling the game out. So we want to avoid deaths, even if that means giving up kill
  chances.") Adds to R-1082. Read by Claude as: every decision carries kills made and deaths taken apart.
- **R-1102.** Flags and splits are different decisions with different answers; a team that runs can also split,
  and a team that has split still chooses at its cap whether to run. A turtle is a full collapse that never leaves
  the base, not a choice of its own. ("I think we have conflated flags and splits a bit. A team that decides to
  flag (or run again) can ALSO choose to split. These are different decisions with different answers. And a team
  that decides to split STILL has to make a choice when they cap of whether to run a flag or not." "a turtle is
  really just a full collapse that never leaves the base, so I don't think we need it's own choice.") Answers item
  5's question 4.
- **R-1103.** The answer to a split may also buy the ratio in its own fight and at the front. ("For the answer to a
  split, it may also buy the ratio in its own fight and at the front, if that make sense?")
- **R-1104.** A decision is told as a trade, and what it did is read as the same fight with those players back.
  ("For Q1 and Q2, I agree with the recommendations generally, subject to what my answers say above.") Item 5's
  questions 1 and 2, option a each. **Not yet a ruling in one part:** which players go back when a split or a run
  drew an answer (question 3 below).

**Not rulings:** his question on win points (answered in section b; question 1 below asks him to confirm the
order). "I don't know what a knot of players is": no answer yet; the question is rewritten in section (c).

**The review key.** No row of the key changes. I searched it by game: One v ohno has no row, and hdm v Men's two
rows (s1-9, s1-11) are other plays. His call at hdm v Men 3:53 is one of the 79 commentary calls, not a key row;
the note beside it should say the call is read on the trend of the holds (R-1098).

**Other pages the same builder changes:** `docs/DEFINITIONS.md`, the lines on gaining (R-1081, now with R-1098) and
on keeping eight (R-1095, now with R-1096, R-1097, R-1099); R-1095's bracket in the register; and **Denning:**
lines on the tactics page's flag section, in his words, for R-1099, R-1100, R-1101 and R-1102.

## (e) What I still need from him

Four new or rewritten questions, then the four he already holds.

**1. Win points: is this the order you want?**
In GvG terms: every decision is stored now as a trade in the game's own units (seconds on which numbers, kills
made, deaths taken, flags, NPCs). After the one fit of the price that is already planned, each side of the trade is
priced at that second of that game and netted, and a decision is called wrong where its net is clearly below zero
and that holds on games the engine has not seen.
- (a) Yes, in that order. *Recommended.* Nothing stored now has to be made again when the price changes, and the
  fit is given three new things to get right: the worth of part of a flag advantage, of an NPC in a game going to
  28, and of being safer at seven on seven.
- (b) Price the trades now on today's price, and again after the fit. You would see nets sooner, on a price whose
  review is not finished.
- (c) Something else.

**2. The question on small groups inside a fight**, as rewritten in section (c): HC v cope 1:20 to 1:30 and Dz v
Team 6:28, one fight or two, and what makes the chase at Men v RACK 15:10 different. No recommendation. The fights
and the main team's rebuild both wait on this one.

**3. When a split is priced, do the players who answered it go back as well?**
Crew v hook, https://gvg.report/report/fae27012-dd9a-5d52-a821-89a22a89d957#map, 5:18 to 6:40. Crew's four are at
hook's back door, hook answers with three, and the front is three of Crew against four of hook. You agreed that
what a decision did is read as "the same fight with those players back". For this split there are two ways to do
that:
- (a) Only Crew's four go back. The front is then seven of Crew against hook's four, with hook's three still at
  the back door facing nobody. That is how the design was written.
- (b) Crew's four and hook's three answerers both go back: the split is set against the plain eight on eight (here
  seven on seven) that would have been there. *Recommended.* It is how you described it on 7 December (defending
  one damage with one monk "creates a ratio where Team A has 4 damage & 3 monks v 5 damage & 2 monks"), and it fits
  what you say now, that the answer also buys the ratio in its own fight and at the front. The split and its
  answer are then told as two decisions that together made the terms of both fights.
- (c) Something else.
The same would hold for a flag run that draws their runner out: both runners go back.
What to weigh: under (b) a split that is not answered and one that is are compared with the same plain fight, so
the answer's own trade (who they sent, what it left at the front) shows beside the split's. Not counted over the
data yet; I will run both ways on this game and on one answered flag run before anything is built.

**4. The main-team design, question 1 (unchanged): an uneven divide where the smaller part has the flags.**
Two of your rulings can point different ways. R-487 and R-421: the main team is usually the larger group (at five
and three, the five: SKT's five pushing NwAy's front door, NwAy v SKT 14:50). R-335 and your account of Crew v hook
(https://gvg.report/report/fae27012-dd9a-5d52-a821-89a22a89d957#map, 4:40 to 5:07): Crew's four at the back door
are the split and the main team is at the front, though the four were the larger group until Crew's Mesmer capped
and joined the front at 5:07. The engine today counts the runner with the part he comes back to, so Crew v hook is
four and four, an even divide, and the flag side decides; at a real five and three the five are the main team even
if the three are running flags.
- (a) Yes, as the engine has it: size decides an uneven divide, with the runner counted where he returns; the flag
  side decides only an even one. *Recommended (Fable Analysis 28's, and I agree: your rows were marked on it).*
- (b) No: the group with the flag job is the main team at any sizes, so five at their back door with three running
  flags is a split of five.
- (c) It depends on something else (where the five are, whether the base is held, what the build is).

**5. The main-team design, question 2 (unchanged): is the main team rebuilt in round 6 or the next round?**
- (a) The next round, as its first item. Round 6 closes with what is built, all stored and switched off, and no
  play moves. *Recommended.* The rebuild needs your answer to question 2 above and the fights switched on first.
- (b) In round 6, before its trial. The round then waits on your answer and on this build, and its trial moves
  plays.
Round 6's close waits on this answer.

**6. Men v Crew 24:00 (unchanged).** https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map. Men's
Dervish dies at 24:00 and Men fight seven against eight from then. The page you marked "correct" told it from
24:26, because the old reading saw no fight for those seconds. Should it be told from the death, at 24:00?
(a) Yes, from the death (*recommended*: your rule is that a numbers advantage from kills runs from the death that
makes it); (b) no, from 24:26, and say why.

**7. Set 3 (unchanged):** nine situations to mark on the site (1 to 5 and 7 to 10).

Not asked, because he has answered them: One v ohno, "gaining", and item 5's four questions.

## Decided by Claude (his to overrule)

- The no-weapon-sets cost of carrying goes in, as counts on each run: hits taken while carrying against the same
  player not carrying, interrupts on him, his deaths. First a check on a sample of matches that the replay shows a
  carrier's weapon set as he says (R-707).
- The options cost of a run is stored as what happened (a split of theirs begun while our runner was out, and who
  was left to answer it), with no size put on it.
- The cost of a wait is read on R-408's tally. "Safe on the ground by the stand" is read from the flag object: it
  lies within the capture's reach and is not returned.
- Every decision carries kills made and deaths taken as two figures.
- No plan is named for a team ("playing for 28", "avoiding the eight on eight"). What a death and a kill are worth
  to it at that second is the price's to say, after the fit.
- His answer on the other team's choices is read as the three lists in section (a), point 4. Pushing the runner
  stays a play of its own and is on none of them.

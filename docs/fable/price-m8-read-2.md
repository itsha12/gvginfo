# The choice check, the two checks read (Fable Analysis 3, 4 December 2026)

On section 6 of `docs/opus/price-m8-choice.md`. It follows `docs/fable/price-m8-read.md` and replaces that note's sections 1 and
3 where they differ. I ran nothing myself.

**In short: their boost 30 s away names no better call. So today no line in any kind of play names a better call. The teams that
conceded a boost with a run open were in trouble the price could not see, and all of it lies with teams whose flag was already
in a player's hands and was not brought in. My two questions to Denning change: the first is reworded, the second stands and
matters more.**

## 1. What the two checks show

**The build is sound.** With no information the slope is -0.01 (range -0.18 to +0.17). The real 1.47 is not made by the uneven
sides.

**The ruler.** Teams that sent no flag with a run open won 7.9 points less than their chance at the call said (range -10.8 to
-5.1), and still 5.8 less than the price said at the end of the report's window (-8.5 to -3.1). Teams that ran won what they
were priced at (-0.3 and -0.4).

**A correction to my own reasoning.** I wrote that a gap at the call's second shows trouble the price cannot see, "because the
call has cost nothing yet". That is not sound. "Won" is the end of the match, and it holds whatever the call went on to cost.
A gap at the call's second fits a costly call just as well.

**The figure that does decide it is the one at the window's end.** By then the boost has landed and the flag has not gone in, so
the price can see everything the call directly cost. The price fell 2.1 points over the window for these teams. They were still
5.8 points worse off than it said. So about 2 points is what conceding visibly cost, and about 6 is trouble no price sees, there
before and after. This is also R-1008's rule as first written: neither call's ruler gap may be clear at that window. It is clear.

**So: their boost names no better call.** I am about 80% sure of this reading. What would change it is evidence that conceding a
boost has a later cost the price does not see by the window's end, and I know of none.

**Where the slope lives.** Split by where the flag was at the call:

| Flag at the call | Decisions (matches) | Slope against the teams that ran | Won less the chance at the call |
|---|---|---|---|
| At home | 107 (73) | +0.19 (-0.58 to +0.89): nothing | -5.8 (-9.3 to -2.2) |
| In a player's hands | 79 (73) | +1.96 (+1.49 to +2.40) | -10.8 (-14.9 to -6.6) |

- A team with its flag at home and a run that fit, which sent nobody: no sign in the data that running would have been better.
- All of the slope is teams with the flag already in a player's hands, close enough to cap, who did not bring it in. In GvG
  terms I read that as a carrier who could not get to the stand: the other team is standing on it, or he is snared or under
  attack, or he is a monk who cannot leave. The engine has not read which. That is now the question for Denning.

## 2. The lines at their boost

No better call is named. Each line gives what happened, and the guild's result against the usual for its own call (R-1008).

- A team that ran: what happened to the run, and its result against the usual for running.
- A team that sent none and could not have run: the reason is the line. "One sent no flag with 30 s to DMG's boost: it could
  not. Its runner was at the fight and the run was 73 s."
- A team with a run open by distance and time that sent none: the facts, without "could have". "Apes' Monk 5 held the flag 16 s
  from the stand and did not bring it in before Book's boost landed." The line must not read as a fault. The data says these
  teams were in trouble, not that they chose badly.

For the whole report this means: a decision's line names no better call anywhere, as things stand with about 1,000 matches. The
report's weight is on what happened in each play, which play moved the chance (the ledger), and why each kill and death
happened (the execution reading).

## 3. The findings page

Findings 1 and 10 are rewritten in `findings.md`, beside this note:
- Finding 1 holds as a figure (0.95 on all teams) but does not pass to a line: among teams with a run open, the ruler's gap at
  the window is clear.
- Finding 10 now carries the figures above.
The rest is as I marked it earlier today.

## 4. The two questions for Denning, as they now stand

**Question 1, reworded. A player holds the flag near the stand and does not bring it in before their boost. What stopped him?**

The earlier wording asked whether a runner in the fight "could have run", so that a line might name running as the better call.
No better call is named now, so that part is moot. What is left is how the line describes these moments, and whether the engine
should read why.

In GvG terms: their boost lands in 30 s. One of the team's players has the flag in his hands, close enough to cap in time. He
does not. There are 79 such decisions in 73 matches. Those teams won 11 points less than their chance at the call said.

Two moments:
- Book v Apes, Apes at 11:58 (https://gvg.report/report/0408be72-d8e9-570b-a194-6690f709c11a#map). Apes' flag is in Monk 5's
  hands, 16 s from the stand, with 30 s to Book's boost. It is not brought in.
- hdm v One, One at 10:34 (https://gvg.report/report/0121638f-833a-5966-a282-d3a89894da44#map). The other kind, for contrast:
  One's flag is at home, its runner is in the fight, the run is 31 s with 31 s left. One sends none.

Options:
- (a) The line states the facts only: who held the flag, how far from the stand, that it was not brought in. Nothing is built.
- (b) The engine reads why, and the line says it: the other team on the stand, the holder snared or under attack, the holder
  a monk with nobody else healing. This is a new reading, on a round's list.
- Recommended: (a) now. I ask you what you see in the first moment, and what the usual reasons are, so that (b) can be specified
  rightly if a later round takes it. R-1014 stays as it is: it is used only to say why a team could not run.

**Question 2, stands, with one sentence added. When is the call to contest a boost really made?**

The engine asks at 30 s before their boost. At that second there is almost no call left to judge:
- 839 of 1,025 teams that sent no flag could not have run, more than half of them because the run was too long. One v DMG, One at
  15:38 (https://gvg.report/report/00331085-84e0-5a8b-ac23-4077dac58c02#map): the run is 73 s with 30 s left.
- Of the 186 that could, the 107 with the flag at home show no sign that running was better, and the 79 with the flag in hand
  were teams in trouble.

So the call was made, or missed, earlier.
- (a) Leave the kind where it is. Its lines give the facts as in section 2. Nothing is built.
- (b) Later, in a round, add "the last second to set off": for each boost, the second at which the run still fit, where the
  runner was then and what he was doing. The same idea as leaving late for a Lord (R-1010), for a flag.
- Recommended: (a) now, and (b) on the list for a later round, behind the push on the Lord and the even fight. I ask now
  because only you can say whether teams decide this at a moment you could name, or whether a runner simply goes when the fight
  lets him.

## For the direction note

- No line names a better call in any kind. Their boost failed at the ruler among teams with a run open (-5.8 at the window).
- A ruler gap at the call's second does not separate a costly call from trouble the price cannot see. The gap at the window's
  end does. Finding 6's "already at the call" is weak evidence for the same reason.
- Asked of Denning: what stops a flag holder near the stand; when the call to contest a boost is made.

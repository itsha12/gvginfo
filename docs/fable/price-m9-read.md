# The ledger, read (Fable Analysis 3, 4 December 2026)

On `docs/opus/price-m9-ledger.md` (job 2 of the price call; batch 18, all 1,007 counted matches; code on `price-ledger`, not
merged). I ran nothing myself. The choice check is read apart, in `price-m8-read.md`; nothing in this note changes it.

**In short: the ledger works. It gives two thirds of the chance's real movement to a named play and cause, and what it cannot
place is mostly one thing: a quarter of all movement comes from kills in a fight where no play is running. That is the largest
hole in the report, and it is not the opening only: it is there through the first twenty minutes. Question 3 is closed. Jobs 1
and 2 can land after two small changes and the usual checks.**

## 1. What coverage at 66% means for the report

**What is being counted.** Once the flicker is out, an average match has 106 win points of real swings (a swing is a move of 5
points or more that holds) and 19 points of slow drift. The 313 points of the raw price were two thirds flicker and small
change. So the report has about 106 points a match to explain, in about six swings.

**What the 66% is.** Of those swing points, 66.3% are filed under a play that concerns their cause: 48.4% under a play of each
team, 17.9% under one team's play only. The drift is no worry: 94% of it is inside a play, and the longest unfiled stretches move
a few points.

**It is better than I expected (50 to 60%) for one reason: filing by team.** A swing with a play on one side only now counts as
named. That is fair by his definition (R-1003: the report gives it a named play and a named cause).

**Three cautions before the figure is quoted to anyone.**
1. **A push on the Lord is filed under a split.** One v Team, 22:50 to 23:15
   (https://gvg.report/report/9fb1069f-7f28-563b-a567-81ad4186deaf#map): One falls 90.6, of which 51.8 is the Lord. On One's side
   it is under One's split, which is right by R-1001 (the fall is charged to the decision that left the Lord so). On Team's
   side it is under "Team's split (defender)", which is the wrong name for eight players on a Lord. So some of the 66% is filed
   under a play that is not the true one. I need that share (section 3).
2. **A match's last swing.** Where a match ends at a Lord kill, the price's kills part moves with no death behind it. That is
   1.1% of swing points, named "health and death penalty", which it is not. Changed below.
3. **Filed is not yet read.** I have seen the four test moments and the 20 largest unfiled swings. I have not seen ordinary filed
   swings. Before the ledger is shown in a report, I want 20 swings drawn at random, each with its full filing on both sides
   and its link and time, to read against the game.

**What the unfiled third is.**

| Unfiled | Share of swing points | What it is in GvG terms |
|---|---|---|
| The fight with no play | 10.3% | The fight turning (who is winning it) where no play is running |
| Kills with no play | 8.5% | Deaths that no play names, at no main-fight play |
| Health and death penalty | 4.8% | Low health and death penalty with no death or return in the swing (1.1 of it is the last-swing fault) |
| A return, death with no play | 2.3% | A player back at the res whose death was in no play |
| Flag and morale with no play | 5.1% | A flag or morale swing with no flag play on either side |
| The clock and strength | 1.3% | Not a play's doing |
| Where players stand, the Lord, pit NPCs | 1.3% together | Small, because a split holds all three |

**The first four lines are one hole: about 25% of all swing points.** They are kills and the turn of a fight where neither a
numbers play nor a split is running. The plainest case is the kill that opens an even fight. "Numbers after kills" starts after
the kill, as it should (it is the decision made once a team is up), so the kill itself has no play to be filed under.
- Fun v Crew, 2:00 to 3:10 (https://gvg.report/report/075cee4a-ce3f-5ea6-af34-31a500f6cb4e#map): Fun +52.2, of which 47.2 is kills
  with no play.
- hold v cope, 2:10 to 3:00 (https://gvg.report/report/a491d469-6397-5630-ae5f-c781f6a04caa#map): hold +62.4, 47.4 kills with no
  play.
- げえええ v chic, 21:25 to 22:30 (https://gvg.report/report/f42e3d5b-2071-56f5-a0b2-ddfbbaa5d47e#map): +66.6, 42.3 kills with no
  play, late in the match.

**It is not the opening only.** My predecessor expected this in the first five minutes. The fight and kills with no play are
23.0% of swing points in 0:00 to 5:00, 20.0% in 5:00 to 10:00, 18.2% in 10:00 to 15:00 and still 15.7% in 15:00 to 20:00. Only
after 25:00 does it vanish.

**So for the report:** in a typical match, one or two of the six swings are a fight breaking with no play to hang them on.
The engine does read each of those deaths (the execution reading gives every kill its whys). What is missing is the play that
holds them: the even fight itself.

## 2. What to build first, and whether the order changes

**Job 4 (the missing plays).**
- R-1010 stands: the push on the Lord is built first, by one Fable builder. I do not reopen it.
- But the ledger measures what was a guess when he ruled. The Lord with no play is 0.4% of swing points (a split holds the
  rest, under a half-right name). The fight with no play is about 25%. By coverage, the even fight is the larger job by far.
- So I recommend the next round holds both: the push on the Lord first, then the even fight with every death tied to its fight
  (job 4's items 2 and 3). That is question 1 for Denning below, since a new kind of play goes on a round's list to him.
- The even fight is not "the first five minutes". Its definition must cover a fight with no numbers gap and no split at any time.
  I will specify it once he has answered question 2.

**Reading's steps.** The ledger says which causes carry the unexplained movement, so:
1. Step 8 (kill attempts: the setups of a spike's skills). Kills are where the movement is.
2. Step 7 (a play's figures: setups, Spell Breaker, interrupts).
3. Step 10 (the way the flag is run). Flag and morale with no play is 5.1%.
4. Step 9 (the opening's errands), then 6 (NPCs balled on a split) and 11 (healing NPCs). Pit NPCs with no play are 0.3%, and the
   opening play holds little.

This is the order after job 4's plays, not before them: steps 8 and 7 explain kills, and a quarter of the kills have no play to
be explained in.

## 3. Answers to the builder's two questions, and what else I need

**1. A split holds the Lord's share: keep it filed, and count it apart.** It is right on the side of the team that left its Lord
(R-1001). It is right for a split that is itself on the Lord (Book v Fun: Book's four on Fun's Lord are Book's split). It is
misnamed only on the pushing team's side when its main team is on the Lord. Until the push on the Lord is a play:
- the share stays filed under the split;
- the ledger reports, beside coverage, the Lord share filed under split plays, in all and on the side where the team named is
  the split's defender. Coverage is then quoted both ways.

**2. A match's last swing: file it with the Lord.** In the last swing of a match that ends at a Lord kill, a kills share with no
death and no return in it is the Lord's death, not health or death penalty. It joins the Lord's share and is filed as that
share is.

**Also, for the same run:**
- Of "flag and morale with no play" (5.1%), how much is in a match's last swing, and what happened in the ten largest (a boost
  landing, a cap, a flag lost). BcS v Crew, 8:10 to 9:05 (https://gvg.report/report/9058fd45-ae2a-565c-acd9-22836be9d45d#map)
  shows 52 points of it in a swing of -96.7, which looks like a match ending and not a flag.
- Coverage with every match's last swing left out, beside the whole figure.
- The 20 swings drawn at random (section 1, caution 3).

The builder's own decisions (the price at a match's edges, a death up to 5 s before a swing, a return as a base res or a raise,
the other side's split and flagger deaths, only shares that moved with their swing) are sound. I change none.

## 4. Is question 3 closed?

**Yes, as far as it can be measured.** R-1012 stands: the late step at a base res is accepted, and said in a clause where it
happens.
- Condition 1 (the ledger): not met. Returns unfiled are 1.3% of swing points against a line of about 5%. Even with the 1.9%
  that is filed only because the rule reaches back to a play that had ended, it is 3.2%.
- Condition 2 (the ruler): not met (`docs/opus/price-m7-verdicts.md`, the res-window ruler).
- The other three are not measurements and stay as standing triggers: his marking finds the curve not believable there; a new
  fit of record is made for another reason; the push on the Lord is built and moments like Book v Fun are still not named.
- Book v Fun, 1:40 to 2:50 (https://gvg.report/report/3a0261fe-fdf0-5460-af56-05f37c5e3186#map), is now a good example of the
  ledger doing its job: Book +90.2, of which +53.2 is the Lord under Book's split and +26.1 is Book's three returning at 1:59,
  filed under the play in which they died.

## 5. Are jobs 1 and 2 ready to land on main?

**Nearly. Three things first, none of them large.**
1. The two changes of section 3 (the last swing with the Lord; the Lord share under splits counted apart), and the figures run
   again. They change the ledger only.
2. The checks every change to `model.py` and `cases.py` gets, since job 1 touches both: the plays compared with the run before
   (nothing may differ: job 1 moves no play), the development set, and `review.py score` with main's review key (R-453). Job
   1's own test is already met: batch 18's series comes back exactly (0 of 333,178 readings differ) and the parts within 0.02
   points.
3. Main already carries six speed changes that have not run on GitHub. Landing jobs 1 and 2 on top makes the first run a test
   of several things at once. So the first run after landing should be a trial, not a Train batch, and its series must come
   out the same as batch 18's (calibration 970818d5). That run waits for his word, as he said.

Landing is not showing. The ledger appears in no report until I have read the random swings and job 5's lines are written.

## 6. Questions for Denning

**Question 1. Should the next round hold the even fight as well as the push on the Lord?**

You ruled the push on the Lord first (R-1010), knowing the even fight held more of the unexplained movement. The ledger now
puts figures on it. Of the real swings in a match, about a quarter come from kills and the turn of a fight where no play is
running, through the first twenty minutes. The Lord with no play is under half a percent, because a split already holds most
of it.
- (a) As ruled: the push on the Lord alone in the next round; the even fight in the round after.
- (b) Both in the next round: the push on the Lord first, then the even fight with every death tied to its fight.
- (c) The even fight first.
- Recommended: (b). The push on the Lord is where the engine is plainly wrong and where your examples were. The even fight is
  where a quarter of the report's movement has no home. They do not depend on each other, and a round is one bundle with one
  marking by you.

**Question 2. What is the play, when two full teams fight and nothing else is going on?**

Fun v Crew, 2:00 to 3:10 (https://gvg.report/report/075cee4a-ce3f-5ea6-af34-31a500f6cb4e#map): eight against eight, no split
out, nobody dead. Fun kills, and goes up 52 points. The engine has no play for those seconds. "Numbers after kills" begins only
once Fun is up.

My proposal:
- The play is the even fight. It begins when both main teams are in the fight with the same number alive and no split is out.
- It ends when a lasting numbers gap opens (numbers after kills takes over), when a split leaves, or when a team falls back out
  of the fight.
- It has no "call" to judge at its start. Its content is execution: each kill and each saved spike in it, with its whys. Its
  line says what happened and who broke the fight: "Fun and Crew fought even at the stand from 2:00; Fun killed Crew's Monk 7
  at 2:31 (the why) and Crew's Mesmer at 2:44."

What I need from you:
- Is that one play, or do you see different fights in it: at the stand, in a team's base, on the way between?
- Are there decisions inside an even fight that you would want judged as calls, before anyone dies: where the team sets up,
  who it trains, falling back to its footmen?
- Recommended: one play, told by its kills, with no call judged for now. Decisions inside it are added only when you name them.

## For the direction note

- Coverage is 66.3% of 106 swing points a match (batch 18). The hole is the fight with no play: about 25%, through 20:00.
- Question 3 is closed on its two measured conditions; R-1012 stands.
- Job 4: the push on the Lord first (R-1010); the even fight proposed for the same round (his answer waits).
- Reading's steps after job 4: 8, 7, 10, then 9, 6, 11.
- Owed on the ledger: the last swing filed with the Lord; the Lord share under splits counted apart; flag and morale with no
  play looked at; 20 random swings read by Fable Analysis before any report shows the ledger.

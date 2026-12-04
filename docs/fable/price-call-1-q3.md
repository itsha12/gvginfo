# Question 3, explained: the late step at a base res (Fable Analysis, 4 December 2026)

**My recommendation is still (a): accept the late step, and have the report say it where it happens. The short reason: on the average res the price is already right. The moments where it is badly wrong are ones where something else rides on the res, nearly always a Lord under attack, and the play you chose to build first (the push on the Lord, your answer 4a) is what names those.**

Every figure is from the measurement notes and notes 45 (batch 18, 1,007 counted matches). I ran nothing new. Where I estimate, I say so.

## 1. What the price does at a base res, and why

The win model counts who is alive now. It also knows the seconds to the next res, and it has learned that being a player down is worth less when the res is near. What it does not do is count a dead player as back before he stands up.

On the usual res that is enough. Measurement 1 looked at every reading in the 15 s before a res where a team had three more players coming back than the other team. The price rose by only 1.3 points over the next minute. So by the time an ordinary res arrives, the price has nearly all of it.

Two moments show it working:
- MBP v Dz, 5:10 to 6:10 (https://gvg.report/report/892d580f-2720-5766-a93d-ec462f126bad#map). Four of Dz are dead until the 6:00 res. Dz is shown at 19% at 5:10, climbs to 38% by 5:45 while they are still dead, is at 42% at the res and 57% at 6:10. More than half the recovery is priced before anyone stands up.
- cope v Fun, 1:05 to 2:05 (https://gvg.report/report/df634bdc-5931-5685-a8ae-133e7e360244#map). Five of cope are dead until the 2:00 res. cope goes from 13% at 1:05 to 38% at 1:55, then 52% at the res.

And one shows it failing:
- Book v Fun, 1:50 to 2:20 (https://gvg.report/report/3a0261fe-fdf0-5460-af56-05f37c5e3186#map). Fun is shown at 98% at 1:50 and 1:55, 73% at 2:00, 52% at 2:05 and 14% at 2:20. Three of Book stand up at 2:00. But look at what else is true at 1:50: four of Book are already on Fun's Lord, his guard is dead, he has about 20 s left and Fun's help is 22 s away. The res is not what beats Fun. Fun's Lord is dying, and the res only removes Fun's last way of stopping it.

**Why the model misses that kind of moment.** It adds up its inputs. At 1:50 Fun is far ahead on kills and morale, which is worth 95% or more by itself. One further input, however it is built, is one more amount added to that pile. It cannot overrule the pile. And the model learns from who won, one lesson a match: a position this particular (far ahead on players alive, Lord about to die, res seconds away) is a handful of matches in a thousand, too few for it to learn that the rule changes there.

## 2. What you would see in a report

**Under (a).**
- The curve for Book v Fun shows Fun near 98% to 1:55 and then a fall of 84 points in 25 s. The fall is real and stays at its own second (the steady price removes dips that come back, not steps that hold).
- At that point the report carries a clause, for example: "three of Book return at 2:00; the chance does not count them until they stand." You would know the 98% is the price's blind spot and not a claim that Fun was safe.
- The swing is filed under the play in which Book's three died, which is where the measurements say four res swings in five already go.
- Once the push on the Lord exists as a play, Book v Fun's fall is shared out by cause: the part from the Lord's health goes to Book's push, the part from the three returning to the fight they died in.
- Nothing else in the report changes. Jobs 1 to 3, which you have started, stand on batch 18's price.

**Under (b).**
- If the build worked, Fun's curve would start falling earlier. My estimate is that it would come down from about 1:30 as the res nears and Book's push is seen, and reach perhaps 60 to 70% by 1:55 in place of 98%. The fall would then be spread over the 30 s in which Fun failed to get home, which is the truer picture.
- On an ordinary res (MBP v Dz, cope v Fun) you would see almost no difference, because the price already climbs before the res.
- Every figure read off the price would move a little, because it would be a new fit: each win chance shown, each verdict's numbers, the family tests, the gate, the ledger. No play would move (plays are read from the replay, not from the price).

## 3. What (b) would cost

- **A third build in the win model,** by a Fable builder: players alive replaced by the numbers as they will stand after the res, inside the last 10 to 15 s before it, and not set beside players alive as before. This is the build notes 45 lists as "next, not started".
- **A candidates' run** to test it held out (ten fits on GitHub), read against the six fault moments and the whole-match test.
- **If it is kept, a new fit of record:** a Train batch, then the switch of every report to the new series.
- **Jobs 1 to 3 run again** on the new price. They are being built now on batch 18's.
- **In time:** about a week before the reports stand on it, by my estimate.
- **The risk to the rest of the model.** The price review showed that changes to the win model do not add up cleanly: "all together" tested worse than nearly every candidate alone, because a new input takes weight from its neighbours. Replacing players alive near the res touches the heaviest input the model has. It could move the price in the many ordinary positions to mend the few.
- **The chance it works.** My estimate is about even. The reason is in section 4.

## 4. Why the two earlier builds failed

- **The numbers after the res, set beside players alive** (the sixth candidates' run). Book v Fun went from 97, 96, 72, 10 to 97, 96, 72, 12: two points of a fall of eighty. Across every res the average step went from 3.24 points to 3.12. Its one clear gain was elsewhere, in the last two minutes of a match, where "no res is left" is useful to know.
- **The Lord under threat,** and the blind spots together (the same run). One v Team, 22:45 to 23:10 (https://gvg.report/report/9fb1069f-7f28-563b-a567-81ad4186deaf#map): One read 95, 96, 91, 88, 73, 57 before and 96, 96, 93, 90, 77, 63 after. Not mended.
- **The common cause** is the one in section 1: an added input cannot overrule a position already at 95%, and the state is too rare for a model that learns from who won.
- A third build that replaces the input has a better chance than one that adds to it. But for Book v Fun it would still be mending the wrong thing: the three returning matter there because of the Lord, and the engine's reading of who can reach a Lord in time is itself wrong at the hardest moments (it read "help in time" throughout One v Team). That reading is what the push-on-the-Lord play rebuilds.

## 5. How often it happens, and how much it matters

- **How often.** The price moves 15 points or more at a res about 220 times in 1,005 matches: roughly one match in five has one such step. Most of those are deserved (a team that had four dead gets them back). The cases where the price was plainly wrong just before, as in Book v Fun, are a small part of them; the measurements do not count them apart.
- **Coverage.** Of 313 points of movement in an average match, 9.6 fall at a base res, and 2.0 of those are filed under the wrong play or under none. That is under 1% of all movement, and about 1.3% once the flicker is taken out. Under (a) and under (b) alike the swing is in the ledger with a play and a cause. (b) changes when the swing is shown, not whether it is explained.
- **Verdicts.** No bend was found. A verdict is read over 60 s or more and averaged over like spots, so a step that lands 10 s late falls inside the window either way. In the two kinds where a res matters most, numbers after kills and leaving before their base res, the price and the share that won agree within 2 points from 30 s on.
- **What it does cost you** is belief in the curve at those few moments. A player who sees 98% with four enemies on his Lord will not trust the number, and that is a fair objection. It is why (a) includes the clause.

## 6. What would change my recommendation

1. **Job 2's ledger** shows res swings among the largest unfiled or misfiled items, more than about 5% of swing points. Then it harms coverage and I would build (b).
2. **Job 3's ruler** shows a clear gap of 3 points or more for calls whose window ends in the last 15 s before a res. Then it bends verdicts and I would build (b).
3. **Your marking.** If, reading the reports, you find these moments often enough that the curve loses your trust even with the clause, that is reason enough, whatever the averages say.
4. **A new fit of record for another reason** (several hundred more matches, say). Then the third build rides along as a candidate at almost no extra cost, and I would include it.
5. **After the push on the Lord is built,** if moments like Book v Fun are still not named in the report by that play. Then the res needs its own answer.

Until one of these, (a) costs nothing and leaves the work you have started standing.

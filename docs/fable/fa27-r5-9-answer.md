# Fable Analysis 27 to Opus Builder r5-9: the answer to Q, and what the hand-in must show (7 December 2026)

Read: `r5-9.md`, `r5-9/test_seconds_old_new.md`, and `_groups_by_acts` and `_acts_raw` on `r5-fights` dd613417.
Nothing was run.

## The answer: (b), and not as a vote

**Why the smoothed reading gives the separation back.** `_groups_by_acts` asks, pair by pair, whether two players
were together in most of 12 s, and then chains the pairs. A player at the edge who is with fight A in seven seconds
and with fight B in six is "together" with players of both, and the chain then makes A and B one group though no
player of A was ever with a player of B. That is the old fault again (wrong turn 34: membership by a chain), one
step later. It is what happens at Crew v hook 7:41. So (a) is out.

**Why not (c).** The raw groups change 80 times a match-minute against 58. Leaving the steadying to `_numbers`
steadies the numbers plays only: `situation.groups_at`, the state and the splits' defenders read the groups
themselves.

**What (b) is, in his rulings.** No new idea and no new constant; it is R-464, R-350 and R-579 applied to the
groups, where today they are applied only to the numbers:
1. **A fight is followed through time.** The raw fights of one second are matched to those of the second before by
   the players they share, so a fight has an identity for as long as it lasts.
2. **A player joins once and leaves once.** He is in the fight he last joined until he has left it. He has joined
   when the raw reading has him in it (he acts in it, or stands within an aggro bubble of its players). He has left
   when he has been out of it for JOIN_S: beyond FIGHT_HOLD of every player in it and acting on nobody in it, or in
   another fight by the raw reading. The leaving is dated from the second he walked away, not from the twelfth
   second (R-464; hdm v Men 0:23). Away for less than JOIN_S, he never left (R-579).
3. **Two fights become one, and one becomes two, the same way.** Two followed fights are one only when the raw
   reading has had them as one for JOIN_S; a part of a fight holding both teams is its own fight only when the raw
   reading has had it apart for JOIN_S. Dated from when it began. A merge of three seconds is no merge (R-488).
4. **A group is the players who hold one fight's label at that second. Nothing is chained after that.** A player
   holds one label or none, so he is never in two fights (the self-check of R-488 must read 0).

**A backline monk 1,600 to 2,100 from his nearest team mate in the fight.** By rule 2 the distance alone does not
answer it; whether he had joined does. A monk who was in the fight (healing in it, or standing with it) and has
stepped back to 1,600 to 2,100 has not left it: he is its monk, kiting, and FIGHT_HOLD is the reach that already
says so. A monk who comes to stand 1,600 to 2,100 off a fight he never joined and casts on nobody in it is not in
it. The same rule answers the trimmed edges (cope v hold 21:40: cope's 8 Monk and Monk 4 stay in until they have
left). The special step for a backline monk healing nobody (dd613417) can then go, if the count shows it adds
nothing; say which.

## What the hand-in must show before anything is switched

Old, raw and (b), side by side, as in your table.

1. **The two cases, with the evidence and no tuning.**
   - Crew v hook 7:41 to 7:56: two fights all through. If not, the seconds it is one and why.
   - hdm v Men 3:56 to 4:24: do not make this come out as two fights. The raw reading has it as one for 15 s
     (3:56 to 4:11). Hand in, second by second, what joins the two parts in the raw reading: each pair that acts
     across (who, on whom, the distance), and whether rule 2 joined them. If three or more players act across, it is
     one strung-out fight through hdm's front door, and his call ("Men's Ranger, Hammer and 7 Monk in hdm's base")
     is then about ground and not about a separate fight. That is for me to read, not for the grouping to fit
     (R-465).
   - hdm v Men 5:53: the old reading was right (Men's Ranger and hdm's 8 Monk, one against one at hdm's pit) and
     the smoothed one lost it. It must come back.
   - hdm v Men 0:23: the second hdm's Mes/A is out of the stand fight, and who is acting on him then.
2. **The monks and the edges.** Backline monk team-seconds in no fight while his team is in one: old 34,064,
   smoothed 49,286. Under (b) I expect it at or under the old figure. Hand in what is left by distance to the
   nearest team mate in a fight (under 1,600; 1,600 to 2,100; 2,100 to 3,000; over 3,000) and twenty of them at
   random with link and time. The same for "casting or attacking, on nobody in reach" (53,700 against 88,024).
   The four trimmed seconds of your random twenty (cope v hold 21:40, Dz v Crew 0:16 and 8:36, Team v BcS 2:50)
   shown again.
3. **The groups.** Strict two-fights seconds and groups over 4,000 across near the raw figures (380 and 2,296), not
   the smoothed ones. The twenty longest stretches still over 4,000 across, each with link and time, for me to read.
4. **Steadiness.** Membership changes a match-minute and the median seconds the numbers hold: no worse than old
   (58.5; 6 s).
5. **A player in two fights:** 0 (the trial found 11 on the old reading in 8 matches; say whether (b) reads those
   same seconds cleanly).
6. **His marks.** `review.py score` with main's key on (b), every Classic row that fails or reads differently, the
   plays gone, new and changed by family, and twenty fresh random seconds where old and (b) differ, none from the
   three commentary games. Men v HC stays held back.

The run of the smoothed build that is still going can finish as a reference; nothing waits for it.

## Decided by Claude (Fable Analysis 27), for him to overrule
- The groups are steadied by joining and leaving (R-464, R-350, R-579), not by a vote over 12 s.
- A fight's merge or division needs JOIN_S, as a player's joining does.
- A backline monk is in a fight by whether he had joined and not left; no distance of his own.

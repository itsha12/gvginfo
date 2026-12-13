# Fable Analysis 29, read 11: Step 3b, the losses read against the replay, and two mends now due (8 December 2026)

Read whole: `rebuild-step3b.md`, `rebuild-step3b/losses.md`. Read against the replay myself, on the engine of
`r6-rebuild` 99b8f690 copied outside the repository (script `loss.py`: the told fights beside the fights of the
second, every 5 to 16 seconds, with every player told in a fight and in none of the second): **ten of the thirty
lost situations**, the longer ones (hdm v One 11:02, Book v Crew 9:04 and 18:28, One v Men 0:30, Apes v BcS 0:08,
hdm v 옷옷옷옷 26:24, 옷옷옷옷 v RACK 6:28, Men v Crew 22:34, 옷옷옷옷 v Men 3:42, and cope v hold 8:44 from the
builder's trace). Not read: the other twenty, `gains.md`, the two "unsupported" lists, `c3.json`, the patch, the
code.

## (a) The three questions

### 2 first, because it decides the others: T1's seven seconds are inside the line. I drew the line wrongly

In read 9 I said the following is mended only for a fault of twelve seconds or more that moves what a report
tells. T1's carried fight lasts seven seconds, and it gives a told play the wrong reason for the whole of its
twenty seconds and more ("players split elsewhere" for his "from kills") and dates it two seconds early. So the
length of the fault in the fights was the wrong test. **The line is: the following is mended where it changes a
told play: whether it is told, which side is up, its reason, or its start by more than six seconds.** How long the
mis-membership lasts underneath does not matter. T1 is inside it. Situation 6's eight seconds (mend B) stay
outside: no told play changes there.

### 1. The reason read on the difference: not built, parked with its counts

It does not mend the row it was for (the row's fault is T1), and it untells about a hundred numbers plays, eighty
of them by renaming the reason "a runner away". Whether those eighty are rightly untold I cannot say without
reading them, and it is no longer needed for the switch. It is kept as a measured patch. Before it comes back I
read ten of the eighty and ten of the twenty-two that go from "split elsewhere" to "kills" against the replay.

### 3. The losses: section (b)

## (b) The losses, read against the replay

Ten of the thirty situations. They are two different things.

**In six, the told fights have the difference at the seconds I read, the same as the fights of the second.** Book v
Crew 9:04 to 9:56 (8 v 7, then 7 v 6), Book v Crew 18:28 to 20:00 (7 v 4, 8 v 5, 8 v 3), One v Men 0:30 to 1:12
(7 v 8, then 6 v 7), Apes v BcS 0:08 to 2:48 (6 v 8, 4 v 7), hdm v 옷옷옷옷 26:24 to 27:36, 옷옷옷옷 v RACK 6:28 to 7:00,
옷옷옷옷 v Men 3:42 to 4:02. (That is seven; 옷옷옷옷 v Men is plainly inside a longer play from kills.) These are not
losses of the following. Either the play is told with the switch on under another start or as part of a longer
stretch, and the list's matching by start time missed it, or `_numbers` does not tell a difference the told
fights hold, which would be a fault of its own. The list cannot say which.

**In three, the following is at fault, and it is one fault.**

| Game, time | The fights of the second | As told | Who makes the difference |
|---|---|---|---|
| hdm v One 11:02 to 11:44, https://gvg.report/report/2bd43b13-b0d7-5fe4-ab0c-32897209152f#map | 8 v 7 | 8 v 8, level, nothing told | One's Monk 4, 1,300 to 2,300 from everybody in the fight for forty seconds |
| Men v Crew 22:34 to 23:12, https://gvg.report/report/51683de9-4096-5833-ad4a-56a69c4759e4#map | 7 v 8 | 8 v 8, level, nothing told | Men's AoB Derv, 1,800 to 2,600 off for thirty seconds |
| cope v hold 8:44 to 9:08, https://gvg.report/report/0ab1d6cd-09aa-503b-ad34-cdfc570a52b0#map | 5 v 6 | 7 v 7, then 6 v 7 for ten seconds | cope's Warrior and hold's Air Ele, each beyond casting range of everybody |

A player stands out of reach of everyone in his fight for half a minute, the fight goes on without him, and rule
3 of `_followed` goes on counting him because he is within 2,100 of a team mate whom an enemy holds. With him
counted the fight reads level and no play is told.

**Three things agree against the following here, so this needs no question to Denning:**
- his rule (R-1110): that player can influence nobody in the fight;
- R-579: a player away for less than twelve seconds has not left. These are away for thirty and forty;
- the old page told all three as a numbers difference, and rows of exactly this kind are among those he marked
  correct.

**So yes: a mend to rule 3's hold is now due.** It is specified in (c), measured first.

This is not the stand-off of read 8. There, nobody is in any fight of the second and the two teams still face
each other; the hold across it stays. Here the fight of the second is going on and one player is not in it.

## (c) The next step for the builder

Two mends, each measured read only in a scratch worktree before it is built, each scored on its own, in this
order. Floor for both: at the switch, no passing row fails (320 and 2 today).

**Mend C (the losses): a player is away from his fight when the fight goes on without him.** In rule 3, a player
of a followed fight is out of it at a second when the fights of the second hold a fight with most of that
followed fight's living players and he is not in it. Out for twelve seconds running, he has left, dated from the
second he went (R-579, as now). Where the fights of the second hold no fight with most of its players (a
stand-off, a pause), nobody is away from it and the rule reads as it does today: `FIGHT_HOLD` and the rest are
kept for those seconds only. No constant is added or moved.
- Tests: hdm v One 11:02 to 11:44, One down 7 v 8 told; Men v Crew 22:34 to 23:12, Men down 7 v 8 told; cope v
  hold 8:44 to 9:08, cope down told (5 v 6 or 6 v 7).
- Kept: Men v Apes 2:10 (5 v 3); Dz v Team 4:36; Men v RACK 15:10 to 15:24; Men v Crew 24:00 (Men down from the
  death, through the seconds nobody is in range); HC v cope told 7 v 7 to 1:28 and 7 v 8 from 1:30.
- Report: the score; T4's counts and the widths again (I expect both to fall a long way); numbers plays gone and
  new against 99b8f690; and the losses again, **matched by overlap, not by start**: a play told with the switch
  off is lost only if no numbers play of that team with the same side up overlaps most of its span. That list,
  whatever its length, comes to me with links.

**Mend D (T1): a player who has joined another fight has left the one he was in.** Rule 3's own words are "left
for another fight, he is in that one from the same second", and R-488 has a player in one fight at a time. At Dz v
Team the fights of the second have Team's Warrior in the stand fight from 6:22, and he is in it from then on; the
five's fight joins the stand fight at 6:30. So he joined the stand fight at 6:22 and left the five's fight at
6:22. The code has him leave only by being out twelve seconds, and he is out eleven. Mend: a player whom the
fights of the second have in another followed fight, and who stays in that fight for `JOIN_S` from then (dated as
a join is, the fight it merges into counted as the same fight), has left his old fight from that second. Rule 4
is not touched: with the Warrior gone at 6:22, it ends the five's fight at the 7 Monk's death as it stands.
- Tests: Dz v Team, Team's Warrior told at the stand from 6:22; the five in no fight from 6:23 to 6:29; the
  numbers play Dz up 7 v 6 **from kills** from 6:30; f1-15a2-16 passes.
- Kept: the same list as mend C.
- If after mend D the five are still told in a fight with the Warrior, hand in the trace and add nothing.

**The switch** goes on when his Water Ele answer is in **and** mends C and D are built or closed. They change
told plays, and the switch should be set once on the reading that will stand. With (a) from him and mend D, I
expect 322 and 0.

**Step 4, from the count in this hand-in.** The design stands, and the count settles the case I left open in read
10:
- Inside a told fight of six or more a side a team's own players are one chain at casting range 78% of the time.
  The rest of the time the team has not come apart: it is in one fight. So a team that has stayed in one told
  fight is one part, whatever its own chain.
- A part that was in another fight and returns: in both named cases it shares a fight with its team through the
  enemy first (twenty seconds at situation 6, four at HC v cope), then links through its own players, then has a
  monk in range two to four seconds after. Over 679 returns the monk's reach falls at the same second as the
  own-player link in 523 and within eleven seconds in 98 more. **So R-1094 as he ruled it, measured directly, is
  the merge of a returning part, and sharing a fight through the enemy is not.** At situation 6 it gives 7:10, his
  own figure.
- The 22 returns with no monk in range within 90 seconds, and the 36 where the monk is twelve seconds or more
  behind the link, are listed with links when Step 4 is handed in; I read them before saying whether a part with
  no monk to reach needs anything R-1094 does not give.

## (d) For Denning

**Nothing new.** The Water Ele question (hold v RACK 10:54 to 11:06) is still with him.

For him to know: switching the fights to his rule gains 92 numbers situations the old reading missed and seemed to
lose 53. I read ten of the lost ones against the replay. Most are not lost: the engine tells them under another
start. Three are real, and all three are one fault: a player standing out of reach of everybody for half a
minute was still being counted, so a seven against eight read as level. His rule, his twelve seconds and the old
page he marked all say that player is not in the fight. That is being mended.

## Decided by Claude (his to overrule)

- The line for mending the following is whether a told play changes (told or not, side, reason, start by more
  than six seconds), not how long the fault lasts in the fights. T1 is inside it; situation 6's eight seconds are
  not.
- Mend C and mend D are measured, then built if no passing row fails. The switch waits for both.
- The reason read on the difference is parked, not built.
- A returning part is one with its team again by R-1094's direct test; a team that has stayed in one told fight is
  one part.

**For WRONG-TURNS, one line (mine), replacing the rule at the end of the line filed from read 9:** "The rule:
before a mend of what is told is specified, say which told play it changes. A fault in the fights that changes no
told play is a fact of the second; one that changes a told play is mended, however short it is underneath."

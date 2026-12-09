# Fable Analysis 29, read 10: Step 3, the builder's three questions, and Step 4 (8 December 2026)

Read whole: `rebuild-step3.md`, `rebuild-step3/twenty_numbers.md`; f1-572c-37 in main's key. Run myself (his rule
at casting range, on my copy of the engine): Men v hold 10:36 to 10:54; cope v hold 8:40 to 9:04; Men v NwAy 8:40
to 9:30. Not read: `t3.json`, `compare_off_on.txt`, the code of `r6-rebuild`, the other eighteen of the twenty
against the replay, the three T3 traces (still owed), his round 6 tables.

## (a) The builder's three questions

### 1. f1-15a2-16, the reason: the check is not loosened. The reason is read again, measured first

His mark says "from kills", and he is right. At 6:28 Dz are seven because their 8 Monk is away; Team are six
because one player is away and their 7 Monk is dead. One away on each side, and one dead: what makes Dz one up is
the kill. The engine names the first thing it finds missing on the short side ("players split elsewhere").

This is worth getting right and not a matter of wording: the reason is carried into everything that reads a
numbers advantage (a team up from a kill is a team already winning, R-557; the kill terms are cut by it).

**For the builder, read only first.** The reason for a difference is read on the difference: set the two teams'
missing players against each other like for like (one away against one away, one dead against one dead), and name
what is left over. Where what is left is mixed, the rule as it stands. Report, on the development set with the
switch on: how many numbers plays have a short side missing players for more than one reason; in how many the
reason changes under this reading, and which way (to kills, from kills); every Classic row whose play changes; the
score. If no passing row fails and f1-15a2-16 passes, build it. If a passing row fails, stop and hand in.

### 2. f1-45cf-34: a correction to the check's wording. His answer is not changed

His answer was about when: Men are up at RACK's pit only from 17:04, not from 16:50. The two words the check fails
on are mine, taken from the old page:
- **"8 v 6".** The fight reads 8 v 6 for seven seconds (17:03 to 17:09) and the play tells 7 v 6, because Men's
  Mes/A is in it for under twelve seconds. His own row on the old page read "8 v 6; then 7 v 6 from 17:08".
- **"RACK's pit".** The play names the place "RACK's front door"; the fight is 2,600 to 3,400 across and reaches
  both.

**The check should read:** a numbers play for Men starting between 17:04 and 17:10, Men up, from kills, at 8 v 6
or 7 v 6; no place asked. Its companion (no numbers play has Men up at RACK's pit or front door starting between
16:44 and 17:02) stays as filed, with "or RACK's front door" added. In the key's terms: `side` up; `scenario~`
holding "from kills" and one of "8 v 6", "7 v 6"; the words "RACK's pit" out. The `why` keeps his "Go with a)."
and gains one sentence: "the count told is 7 v 6 because Men's Mes/A is in the fight for seven seconds only".

### 3. f1-572c-37, three defending: yes, Step 6's. It stays open with no `live_at`

It is the answer to a split, and my trace shows why the fights cannot give it. From 10:36 to 10:46 hold's 7 Monk,
Prot and Water Ele stand in front of Men's five at the back door, 1,760 closing to 1,310, just outside casting
range, and nobody else of hold is within 2,700. At 10:48 they are in range and it is one fight, 5 v 3. So from
10:40 the three are the defenders "giving ground in front of it" in R-1093's words, before any fight exists by
his rule. The engine with the switch on tells one defending; main tells five; he says three.

It is the first test of Step 6, with its seconds: the answer is hold's 7 Monk, Prot and Water Ele from 10:40. And
one thing for Step 5 or 6 to explain when it gets there: the hand-in has the split told as four of Men, where his
row and the second have five (Men's AoB Derv is the fifth).

## (b) The switch's changes: nothing needs him yet. One trace and one count are needed first

Most of the twenty are a start a few seconds apart or the same play with a count one different. Two I ran by his
rule:
- **Men v NwAy 8:38 to 10:00** (https://gvg.report/report/c19f13e3-7c93-5ea8-ae4c-16f2d75104da#map), new with the
  switch on: "NwAy down 4 v 7 at NwAy's front door". By his rule the main fight is Men's seven (then six) on four
  (then three) of NwAy all through. A play the old reading missed, eighty seconds long. A gain.
- **cope v hold 8:44 to 9:08** (https://gvg.report/report/0ab1d6cd-09aa-503b-ad34-cdfc570a52b0#map), told with the
  switch off as "cope down 5 v 6 from kills" and **not told with it on**. By his rule the main fight is 5 v 6 at
  every second I read from 8:48 to 9:04, cope's Mesmer dead. So here the new reading drops a play of twenty-four
  seconds that his own rule supports. That is a fault of twelve seconds or more that moves what a report tells,
  which is the line I drew in read 9.

**For the builder, read only:**
1. **Trace cope v hold 8:40 to 9:10:** why no numbers play is told for cope with the switch on.
2. **The 118 numbers plays told with the switch off and not on, and the 156 the other way, sorted by `fights_now`:**
   for each, whether the fights of the second have that difference in the play's fight for twelve seconds or more
   running. A play told only with the switch off that `fights_now` supports is a loss; one it does not support is
   the old reading's own. The counts, and the losses listed with links.

I read the losses against the replay. Only what is left after that goes to him, as examples to call.

**T3 is settled for now:** eleven episodes would change a told numbers play and none lies on a Classic row. They
are listed with the losses above and read with them; no rule of `_followed` is changed for them yet.

## (c) The next step

1. **Before the switch, on `r6-rebuild` 99b8f690:** the reason read on the difference (a.1, measured then built);
   the trace and the count of (b); the key's wording corrected for f1-45cf-34 (a.2).
2. **The switch goes on as the default** when he has answered the Water Ele question and the losses of (b) have
   been read. With (a) for the Water Ele and the two corrections I expect 322 and 0.
3. **Step 4, the main team.** Fable Analysis 28's design stands (`docs/fable/round6-main-team-design.md`, section
   3). What has changed under it, in one place so the builder has it:
   - **The fights it rests on are the told fights** (his rule for the second, followed; R-1110, R-1111).
   - **"A team comes apart by going to different fights or places, and comes together by a monk's reach"** is
     kept, and situation 6 shows why the second half matters: from 6:48 Crew's four and Crew's main team are in
     one fight, joined only through hook's players between them, and they are not one team until 7:10 (R-1094).
     Sharing a fight through the enemy does not make two parts one.
   - **Errands** taken out first gain one kind: players on their way to a fight (R-1105).
   - **The order of his rulings:** question 1 is answered. Size decides an uneven divide, the runner counted with
     the part he returns to; the flag side decides only an even one (R-1108).
   - **Step 0's count (0d) is the design's evidence:** the name moves 972 times on 82 matches; 327 of the moves
     are one player crossing the nearness chain, and 105 are the front-lane line turning over with no chain
     changed. Both are what "a change must hold twelve seconds and store the line that made it" is for.
   - **One count before it is built**, because the design's first sentence has a case nobody has measured: when a
     player has been a part of his own (HC's Hammer, had his eleven seconds been thirteen) and comes back into his
     team's fight, he is one part with them again, yet his monks may stand 2,000 behind him and never come within
     casting range. So, read only: for every told fight of six or more a side, how often a team's players in it
     are one chain through their **own** players at casting range, and for a part that returns to its team's
     fight, the seconds until (i) it is linked to them through its own players and (ii) a monk is in casting range
     by R-1094's test. Situation 6 at 6:48 to 7:10 and HC v cope 1:27 to 1:40 are the two named cases. The merge
     rule for a part that returns is written from that count, not before.
   - **Step 5** follows as specified in read 4: `_over` does not take a split's players into a push before the
     direct merge.

## (d) For Denning

**Nothing new.** The Water Ele question (hold v RACK 10:54 to 11:06) is with him and is the last row between the
fights and the switch.

## Decided by Claude (his to overrule)

- The reason for a numbers difference is read on the difference, the two teams' missing players set against each
  other like for like; built only if no passing row fails.
- f1-45cf-34's check asks for Men up from kills from 17:04 to 17:10 at 8 v 6 or 7 v 6, with no place.
- Three defending at Men v hold 10:40 is Step 6's first test and stays open.
- A numbers play lost at the switch that the fights of the second support for twelve seconds or more is a fault
  to trace; one they do not support is not.
- The main-team design stands as Fable Analysis 28 wrote it, with the points above; the merge of a part that
  returns to its team's fight waits for the count.

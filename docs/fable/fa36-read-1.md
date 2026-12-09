# Fable Analysis 36, read 1: Step 7c's hand-in read; Men v hold 10:40 traced to the name (9 December 2026)

**In short.**
1. **Step 7c is accepted as committed** (`r6-rebuild` f7f7a850). T7 reads the flag play's own record and holds.
   Two small corrections to T7's reader are specified, both in `tools/golden` only, neither before the switch:
   the start and the change taken from one reading of the lead, and the opening's flag plays left out.
   Section (a).
2. **The builder's finding is real and is wider than T7.** A play's `state` counts the cap of its own second and
   its `after` does not, so where a decision is anchored on a cap the 90 s change counts that cap as a gain. The
   same pair of keys feeds the flag family's similar cases. I specify a count, not a mend: the mend is in the
   engine's stored records and belongs on a round's list. Section (b).
3. **The pairs: nothing to build for Step 8.** I read the one level pair nobody had read, Book v One 10:08. It is
   the same shape as Men v RACK 12:22: a seven on seven at the stand that the told fights divide for sixteen
   seconds. Two of the three wholly level pairs are that shape and the third is Apes v cope's five and three.
   Section (c).
4. **Men v hold 10:40: no measurement is asked of the builder, and the reason is new.** For the sixteen seconds
   in question Men's main team by name is one player, the Ranger walking up alone, and "the main fight" is
   whatever fight holds him. Everything the branch gets wrong there follows from that one fact: five of the
   eighteen players in all 82 games whom R-519's reading gives to "the main fight" under a name carried by one
   or two players are at this moment. It is the name's fault first, so it joins the name's step (the handover's
   item 4) as a named test, and is not mended in R-519's reading. Section (d).
5. **A second difference at the same row that nobody had listed:** the branch tells Men's split as four
   players. Men's AoB Derv stands 260 to 960 from Men's Hammer from 10:36 to 11:00. He was shown five and
   positions say five. Section (d).

**For Denning: nothing new.** Item 4 still waits on his answer on Apes v cope and hdm v Men (HANDOFF, "Open for
Denning", 2), and that answer now gates Men v hold 10:40 as well.

**Read whole:** `rebuild-step7c.md`; the handovers of Fable Analysis 29 to 34; Fable Analysis 34's three reads
and 32's two; `rebuild-step7a.md`, `rebuild-step7b.md`, `rebuild-handover-4.md`; HANDOFF; WRONG-TURNS 44 to 64;
his words of 4, 7 and 8 December; review key row f1-572c-37; R-512, R-519, R-560, R-1093, R-1094, R-1108;
`truths.py` `_flag_answer` and `_runner_by_30` at f7f7a850; `Moments._numbers`, `_state` (the lead), and
`consequence` (the lead); `jobs.py` 478 to 490; Fable Analysis 34's `mvh_cfg.txt`, `mvh_def.txt`, `mvh_ev.txt`.
**Measured and traced by me** (`fa36-read-1/`; a copy of `r6-rebuild` 0dbe2a5e outside the repository, both
switches on; 7c changes no engine file): Men v hold 10:36 to 11:06, where Men's AoB Derv stands, the names and
the told fights (`pos.py`); Book v One 9:56 to 10:32, the fights and the names (`fts.py`); all 82 development
games for R-519's runs and the numbers plays by how many players carry the name that chose the main fight
(`small.py`, `small.json`, `small_list.txt`; 0 errors; it gives 2,788 s under such a name, Fable Analysis 34's
figure exactly).
**Not read or run:** any score or `compare.py`; the replay's map for any moment (positions and fights only);
`t7_rows_*.md` beyond the entering rows; `pairs.json`; `cases.py` beyond the lines that read the pair; T3; what
Men v hold 10:40 reads with the name mended (nobody can yet: the name's step is not specified).

## (a) T7

Accepted: the reader, the stop on a missing key (R-460), the three blank records skipped as before, ENGINE_NOTES
21 and 12. The verdict holds each of the three ways the builder read it, so nothing goes to Denning.

Two corrections, one small commit in `tools/golden/truths.py`, whenever a builder is free:

1. **The start and the change from one reading of the lead.** The truth's words: "the change in flag lead at
   the fixed 90 s record ... within the same start". As built the start is `state.flag_lead` (the cap of the
   anchor's second landed) and the change is `after.90.lead_change` (counted from before that cap). In 103 of 503
   plays the two are a flag apart, 85 of them decisions that are ours from our own cap, and in those the change
   counts our own cap, which came before the decision, as a gain of it. Specified: start `state.flag_lead`,
   change `after["90"]["lead"][1] - state.flag_lead`. *(Added by me: which of the two readings is kept. The
   state's, because his check on Men v RACK 0:51 is that the lead at a second holds the cap of that second.)*
   This is the builder's third row (+0.46 on plain means).
2. **The opening's flag plays left out** (`p.get("opening")`). Nine of the eleven rows that enter are the
   opening's flag play, told from 0:00. They were never read before (no moment in the window), the sibling
   truth `_runner_by_30` already sets "the opening apart", and his words of 4 December on the flag decisions
   at the opening are "I think these are all covered by the opening". Their "start" is no start: nobody holds
   the stand. The other two entering rows (BcS v hook 25a90723 7:38, Men v Crew 51683de9 12:23) stay.

**Report:** T7's line and the table by start, before and after, both plays files; rows that enter and leave.
If the verdict changes it goes to Denning with both tables; if only figures move it is reported. The thin cell
("a stay, behind", 19 rows) is said with its count.

## (b) The cap at the anchor's second: a count, not a mend

`jobs.py` 484 makes `state` and `after` at one second. `_state` reads `lead_value(tm, t, cap=True)`;
`consequence` reads `lead_value(tm, t)`. So every stored record whose second is the second of a cap carries a
start that holds the cap and a change that counts it again. `cases.py` reads exactly this pair for the flag
family (the start as a matching feature, `lead_change` as what followed; lines 405 to 433 at f7f7a850, and the
same shape at 1632, 2716, 2960, 3233 for the other families).

Where it can bias a comparison: a "run again or not" decision is anchored on our own cap, so both its arms
carry the extra flag and the difference between them is untouched; but a case anchored on a cap matched beside
one that is not gets a flag of change the other does not. Whether that happens often enough to matter is a
count nobody has made.

**For a builder, read only, no file changed:** over the switch-on plays file,
- every play and every moment record with `state.flag_lead` and `after` present: how many have
  `state.flag_lead` and `after[H].lead[0]` apart by more than 0.01, by kind of play and by `from_cap`;
- for the flag family's cases as `cases.py` makes them: how many cases carry the difference, by arm, and in how
  many matched sets cases with and without it sit together.
**I specify no mend.** The mend would be `consequence` reading its first lead as `_state` does, which changes a
stored figure on every such record of every kind: an engine change in the Reading lane's files that moves the
similar cases, so it goes on a round's list with this count beside it (R-898), and `cases.py` is the Sentences
lane's. Named here so that it is not lost.

## (c) The pairs

The count is accepted as made: from the stretches' own `ns`, second by second, no `other_fight` key read. Six
told pairs in five games, about 110 seconds of 93,262.

**Book v One 10:08 to 10:22** (https://gvg.report/report/7761aa5f-0ff1-5724-a537-f257af86b9a5#map, from
10:00; `fts.py`). At 10:02 one fight, seven on seven, in the stand area; each team's eighth, its Ritualist, is
alone elsewhere. At 10:08 the told fights are two: Book's Hammer, Mes/A, 7 Monk and 8 Monk against One's AoB
Derv, Ranger, Mesmer, Prot and 7 Monk; and Book's Dervish, Stand Mes and Prot against One's Hammer and 8 Monk
(One's Ritualist joins them at 10:14). The two fights stand 1,580 apart at 10:08 and 2,300 to 3,600 after. At
10:26 they are one fight again, seven on seven. Through it Book's main team by name is the three, not the
four. The engine tells "Book up 3 v 2" and, since 7a, "Book down 4 v 5".

So of the three pairs level at every reading, **two are a whole-team fight divided for sixteen to eighteen
seconds** (Men v RACK 12:22, Book v One 10:08) and one is Apes v cope's five and three, which waits on his
answer. His words on the shape (8 December, read 6's question): "12s is way too little to do anything so we
don't want the report cluttered with like 100 rows of 10s player advantages".

**What follows for Step 8, decided here:** nothing is specified. The kill table's rows are one side's position
in a fight, and each half of a pair is a true row of its own fight; with six pairs in 82 games no figure of
Step 8 can turn on them. What the two divided seven on sevens do show is a fights question (how long a told
fight must stay divided before its halves are told apart), and it is not opened from two examples
(WRONG-TURNS 53, 63). **Book v One 10:08 to 10:22 is added to the moments kept for his marking**, beside Men
v RACK 12:22, each shown with both plays.

The three pairs with an untold stretch: left as they are.

## (d) Men v hold 10:40

https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map, 10:36 to 11:06. His answer (7 December):
three defend (Water Ele, Prot, 7 Monk), "the base being defended from two doors". The branch tells "4 players
(Ritualist 1, 7 Monk, Mesmer, Hammer) against 2 defending (Water Ele, Mesmer) from 10:40, 4 v 1 from 10:52".
Fable Analysis 34's trace stands in every step. What I add:

**1. The name.** From 10:40 to 10:54 Men's main team by name is one player: the Ranger, alone at the front.
Men's five at the back door are the split (R-560, his words: "a classic split pushing in backdoor"), Men's
Prot and Ritualist 2 are elsewhere. From 10:48 one told fight holds Men's five, the Ranger and hold's five,
and it is read as "the main fight" because it holds "half of Men's main team", which is the Ranger. R-519's
question then arises for everybody in it, and the answer for a monk who heals a team mate at the other door is
"the main fight". At 10:56 the name moves onto six of Men.

Counted on all 82 games (`small_list.txt`): R-519's reading gives a player to one fight or the other 1,072
times. 126 of those begin at a second when the name that chose the main fight is on one or two players with
five or more of that team alive, in 20 games. Of the 126, **18 are given to "the main fight", and five of the
18 are this moment**: hold's 7 Monk, Prot, Earth Ele and Mesmer, and Men's AoB Derv. (The others: push v True
11:14 to 12:12 and 20:54 to 21:58, seven; cope v Team 2:58, two; Apes v cope 4:38, Men v HC 13:30, hdm v Men
11:30, 옷옷옷옷 v Team 4:08, one each.) Both moments Fable Analysis 34 kept for his marking hang on the same
thing: 옷옷옷옷 v Team 17:36 to 17:52 is a numbers play begun under such a name. And 32 numbers plays already
told before 7a, sixteen situations in twelve games, begin under one (the list is in the same file); they
belong beside 7a's eleven.

**2. Men's AoB Derv.** He is 300 to 480 from Men's Mesmer at 10:36 to 10:40 and 260 to 960 from Men's Hammer
at every reading to 11:00, in the told fight of Men's five throughout (`pos.py`). The branch takes him off the
split from 10:40 (the same fold: "the split's fight" for six seconds from 10:48, then "the main fight",
folded back over the whole stretch). The line he was shown said five players and he marked only the defenders
wrong. So the row is wrong in its size too, and no check sees it.

**3. The two monks, by what they do.** In Fable Analysis 34's own trace hold's Prot heals the Earth Ele from
10:46 to 10:52, and the Earth Ele is fighting Men's Ranger at the front door; the Prot heals the Water Ele as
well only from 10:54; the 7 Monk heals nobody until 10:54 and then the Earth Ele. The reading called those
seconds "the split's fight" only because the Earth Ele is himself listed as a defender. So by whom they heal,
the monks lean to the front door, not to the split. His three is where they stand: at 10:36 to 10:44 the
Water Ele, Prot and 7 Monk are at the back door and the Earth Ele and Mesmer at the front door, and from 10:46
all five are in the pit between. That is R-512's and R-1093's reading (in the way of it, giving ground in
front of it), not R-519's by acts.

**What this means for the order of work.**
- With no main fight read from the lone Ranger, R-519's question does not arise before the merge, and the
  split's own reading stands: Men's five against hold's five standing in the way. (Fable Analysis 34's
  candidate A reaches that same line by another route; I did not measure it by the name, because the name's
  step is not specified.) That is five, not three, and it puts the AoB Derv back.
- From five to three is then the lone-enemy clause in `blocks` with "the rest of his team by the second", so
  that the Earth Ele and the Mesmer are seen to face the Ranger at the other door. That is Step 6's ground
  (Fable Analysis 35); measured there it moved 275 and 176 plays and was withdrawn. I name the dependency and
  stop.
- So: **no measurement is asked of the builder now.** A2 scored with `beside.py`, the one Fable Analysis 34
  held ready, would read "five to 10:54, four, then one" here, further from his three in a sixteen-second
  stretch, at 208 gone plays in 30 games. It mends the fold where the fault is the fight the fold is asked in.
- **Men v hold 10:40 to 11:04 becomes a named test of the name's step** (item 4): reported there as it reads,
  size and defenders, beside Apes v cope, ohno v Book, hdm v Men and the sixteen and eleven situations above.
  The open check for three stays open.

**Proposed, not done, the co-ordinator's call:** the open check on f1-572c-37 also asks for a split of five
(the line he was shown, and positions). It would be open like the other.

## (e) The builder's three questions

1. The mismatch: (a) item 1 for T7, (b) for `cases.py`.
2. The nine opening plays: out, (a) item 2.
3. T3 reading NOT CLEAR with the switch on is from Step 6b's push plays: Fable Analysis 35's ground. Not read
   by me.

## Decided by Claude (his to overrule)

- Step 7c is accepted. T7 takes its start and its change from the state's lead, and leaves the opening out.
- The cap counted twice in a stored record is counted before anything is mended; no engine mend is specified.
- The level pairs change nothing in Step 8. Book v One 10:08 is kept for his marking beside Men v RACK 12:22.
- No mend of R-519's reading and no measurement for Men v hold 10:40; it is a named test of the name's step.
- The 32 numbers plays told under a name on one or two players are listed for that step with 7a's eleven.

**For WRONG-TURNS, one line (the project's, found by this read):** "9 Dec 2026. Men v hold 10:40 was traced
through three sessions as a fault of R-519's reading (the twelve-second fold, the lone-enemy clause, a
defender who trades with nobody) and four mends were measured, before anybody asked what 'the main fight' was
at that second: the fight of one player, Men's Ranger, who carried the name alone. The rule: before a reading
that asks 'which fight' is mended, say who carries each main team's name at that second and how many they
are."

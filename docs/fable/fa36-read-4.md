# Fable Analysis 36, read 4: Friday's batch (11 December 2026)

Five items. Item 2 (his commentary) is its own file, `fa36-read-4-commentary.md`. Scripts, lists and the
engine's plays on the commentary match are in `fa36-read-4/`. I hand over after this read: `fa36-handover.md`.

**In short.**
1. **The name's step is one clause, measured, and it gives both of his answers.** In all three games at this
   shape the same line of the judgement hands the name to the part that went round the back. Asking of that
   line what the line beside it already asks ("not round the back") tells Apes v cope as a split of five with
   cope turning on it, hdm v Men as one split that the Mesmer joins, and ohno v Book as one play again. It
   moves plays in 9 of 82 games. An Opus builder can build it. **It does not mend Men v hold 10:40**, and my
   read 1 was wrong about why: section 1 (c).
2. **His commentary is read whole.** It is not the eight on eight DIRECTION asked for; it is twenty minutes
   of four on four at both bases, and he calls every stay of Men's wrong. The test is four counts on his 60
   rows, made after round 7's checkpoint on the checkpoint's plays. Part 2.
3. **R-1028: yes, with one sentence added.** Section 3, to him whole.
4. **Set 3: six marked, read.** Two of his "this leaves out" notes are engine faults, both checked: section 4.
5. **The T7 session's questions:** both were answered in my read 2; restated in section 5.

**For Denning:** section 3 is his answer on R-1028. Nothing else waits on him. Two things he should know,
neither a question: his note on Set 3's situation 2 was right (the engine's page was wrong, section 4), and
the commentary match is a different test from the one planned (part 2).

**Read whole:** the brief; `coord-handover-3.md`, `rebuild-step6f.md`, `fa35-handover.md`; Fable Analysis 31's
reads 1, 3 and 4; his words of 9, 10 and 11 December; R-421, R-487, R-502, R-506, R-513, R-561, R-1028,
R-1108; `Moments.main_team` on `r6-rebuild` 5fa66e27, line by line; the three transcripts; Set 3 and his six
marks; WORKFLOW "Holding these rules" and "Before anything reaches him"; `t7-fix.md`.
**Traced and measured by me** (a copy of 5fa66e27 outside the repository; `scratch_switches.txt` is every
line I added): the name, raw and told, with the line that gave each answer, at Apes v cope 6:10 to 10:00,
hdm v Men 25:50 to 27:50, ohno v Book 14:30 to 18:10 (`nm.py`); `jobs.plays` of all 82 development games
with the switch off, the tip with it on, and each candidate alone (`nrun.py`, `nsum.py`; 0 errors, self-check
0 in every one); Men v hold 10:36 to 11:04 under the last candidate; the caps and carriers at Set 3's
situations 2 and 3 (`cap.py`); the engine's plays on HC v Men (`one_game.py`).
**Not read or run:** any score or `compare.py` (my comparison is by kind, team, side, seconds and words with
names put in one order; it counts a changed line as one gone and one new); the moved plays of the six
smaller games against positions; any replay's map; the other four situations of Set 3; `cases.py`.

## 1. The name's step

**Is the question right?** Yes, and it is smaller than it looked. "Specify the name's step again from his
answers" needs no new rule about who the main team is. It needs one line of the engine to stop doing
something no ruling of his says.

### (a) What his two answers have in common

| Moment | He says | The hold of the name (switch on) says | Today (switch off) says |
|---|---|---|---|
| Apes v cope 6:28 to 9:54: five out by the back, three at home against four | the five are a split; cope's return is a full collapse on it | no split; the five are Apes's main team | his answer |
| hdm v Men 26:10: a fifth player joins a split of eight minutes; three at home | still the split, now of five | the split ends, "Men is held in its base by hdm's main team" | his answer |

So both answers are what the engine tells with the switch off, and the hold is what breaks them. With his
earlier words they make one picture, which I state as what he has said and not as a rule of mine: five by
the **front** door are the main team (NwAy v SKT, R-421); five who go **round the back** while the rest of
the team stays as a group are a split (옷옷옷옷 v RACK, R-506: "clear split of 5"; Men v hold 10:40, R-560:
"a classic split pushing in backdoor"; and now these two); a main team that itself went round the back, with
only its runner left behind, is the main team (HC v Team, R-502). **For the filer:** his answer on Apes v
cope limits R-1108 ("size decides an uneven divide") and the bracket in R-487 ("at 5 and 3 the five"): not
where the larger part has gone round the back and three or more stay at home.

### (b) The trace: one line, three games

The judgement has a line written from his guide of 17 November ("a small group of players in their own base
when their main team is elsewhere is most likely a defence"), read by Claude in two halves. The second half:
when the named part stands at home and a part away is larger than everybody at home, the part away takes
the name after twelve seconds. It is the line that gives the answer at every one of these readings
(`nm.py`; "raw" is the judgement's answer before the hold):

- **Apes v cope:** 6:46, 6:58, 7:10, 8:30, each "his guide of the base: the larger part away". At the next
  reading the front-lane line gives the name back to the three, until at 7:12 the five are over the line and
  "R-487: five or more of it round the back" keeps it (that line only keeps a name the part already has).
- **hdm v Men:** 26:24, the guide gives the name to the **four** who have been a split since 18:42 (four are
  more than the three at home); 26:36 again, to the five.
- **ohno v Book:** 15:50, 16:02, 16:26, 16:38.

With the switch off these answers last one reading and the split record, once made, never asks the name
again, which is why today's telling is his. The hold turns each one-reading answer into a name that stays.
So today's reading was right by a flicker, and the hold exposed the line.

### (c) The candidates, each alone on all 82 games, the hold on

| | Plays gone / new against the tip (switch on) | Games | The three games |
|---|---|---|---|
| N1: the guide's second half taken out | 87 / 81 | 11 | all three as he answered |
| **N2: the second half asks that the part away is not round the back** | **75 / 67** | **9** | **all three as he answered** |

N2 is N1 without two games (OG v cope, Crew v cope) where a larger part away by the front still takes the
name. Self-check 0 in both. **N2 is the one I specify**, because it is the code's own clause: the line
directly above it, R-421's ("the part of five or more, two bigger than any other **and not round the back**,
is the main team"), already asks exactly this and by the same measure. *(Added by me: nothing. The clause is
copied, not worded.)*

What N2 tells (`nshow.py`; each as the engine words it):
- **Apes v cope**, https://gvg.report/report/ce7e957d-b8a2-5c04-a7cf-b0e4f3fa5816#map, from 6:20: "Apes's
  split by the back door: 5 players ... against 4 defending; 5 v 4 from 6:42, 5 v 5 from 9:18", 6:28 to
  9:32; then "4 players ...; cope turns on it from 9:06 with 8", 9:10 to 10:10. "cope is held in its own
  base by Apes's main team" (9:04) is gone. That is his (b).
- **hdm v Men**, https://gvg.report/report/368cb5d2-f517-5137-ae27-0607789747a8#map, from 26:00: one split
  18:42 to 27:44; "Mesmer joins hdm's split by the back door at 26:10: 4 v 4 becomes 5 v 3"; no "Men is held
  in its base by hdm's main team" at 26:24. That is his (a).
- **ohno v Book**, https://gvg.report/report/9eb315c2-bb0f-54aa-ae59-20db911cdbed#map, from 14:30: Book's
  split is one play 14:34 to 18:08 again (the hold cut it at 16:00), and "ohno pushes Book's flagger with its
  main team" (16:02 to 17:22) is gone. That play is one of the two that turned known truth T3 to NOT CLEAR;
  T3 is to be read again, not expected of.

**Moved by N2 and not read by me against positions** (`n_moved.txt` has every line with its link): push v
True 9:22 to 9:58 (a new split of three, then one player collapsed on by five); hdm v HC 22:00 (a join told
5 v 4 where it was 3 v 3); ohno v One 24:42 to 27:20 (three pieces become one play); NwAy v Men 506102ee
9:34 to 11:42 (two numbers plays joined); Men v NwAy 7:04 (a new held-in-base play); Men v hold 9:36 (a
boost play's "retreat to the pit" becomes "push up"); at hdm v Men a new "Men is held in its base" from
27:36 and the split's last two pieces (27:14, 27:44) no longer told; at Apes v cope "cope pushes Apes's
flagger with 4 players" (7:10) gone and a numbers play 9:30 to 11:20 new. None of these is called.

**Specification, for an Opus builder (no Fable builder is needed: it is one condition on one line).**
In `Moments.main_team`, the guide's second clause (`g2`): with `common.MAIN_BUILD`, it also asks
`vote(aw) >= 0` (the part away is not round the back), as `big` asks of its part. With the switch off the
line is as it is.
**Report:** the score at the switch with every failing row; `jobs.selfcheck`; `compare.py` against the tip
with the switch on, every gone, new and changed play listed (I expect my nine games); the switch off byte
for byte; `beside.py`; the truths' lines for T3; and how these read: Apes v cope 6:20 to 10:10; hdm v Men
18:42 to 28:04; ohno v Book 13:52 to 18:20; and the guards, which must read as at the tip: HC v Team 12:32
to 13:22 (the split, then the main team's push), 옷옷옷옷 v RACK 9:52, hold v Men 4:46 to 5:36 (no split of
Men's three), Men v hold's split ending 11:08.
**Stop** on a passing row failing or a guard moving: hand in, tune nothing. **Not accepted** until the moved
plays above are read against positions by the next Fable Analysis.

### (d) Men v hold 10:40: my read 1 corrected, and where it now belongs

Read 1 said that with no main fight read from Men's lone Ranger, R-519's question would not arise. I had
not measured it. Measured now (`s_moved.txt`): not choosing a main fight by a name carried by one or two
players (S1) moves 145 and 117 plays in 29 games and **does not change 10:40 at all**, because hold's own
main team, its five at home, stands in the same told fight, and the fight is chosen by them.

What does change it is the test Step 7a already asks of the second fight, asked of the first as well: a
fight half or more of whose players are the split's (on it or defending it) is the split's fight and is
left to the split (S2). At Men v hold that reads "5 players (Ritualist 1, Hammer, AoB Derv, 7 Monk, Mesmer)
against 5 defending", 10:40 to 11:08: the AoB Derv is back, the false "Men up 2 v 1, from kills" is gone,
the end at 11:08 holds. Five, as main reads it, and from five to his three is Step 6's `blocks`, as before.
**But S2 moves 260 and 244 plays in 30 games** (push v True 86, 옷옷옷옷 v Team 49, NwAy v Men 47, Men v
hold 41, hold v BcS 37; HC v cope 14, a game full of his rows), self-check 0, none read.

So: **S2 is not part of the name's step.** It is a change to `_numbers`, and round 7's next item is "the
`_numbers` count and the two piles". It goes there, as a measured candidate with its list (`t_moved.txt`),
to be read play by play before anybody specifies it. Men v hold 10:40 is a named test of that item, not of
the name. S1 is dropped: it mends nothing I can name.

### (e) What is left before the switch

N2 built and its moved plays read; the split edit g2's moved plays read (Fable Analysis 35's debt, that
session is archived); then `GVG_MAIN_BUILD` is judged at the checkpoint. The `_numbers` item, with S2, is
after the switch or before it as the next Fable Analysis finds from reading S2's plays.

## 2. His commentary

`fa36-read-4-commentary.md`: his 60 calls paraphrased, what the match is and is not, a first look at the
engine's plays on it, and the test (four counts, after the checkpoint, the rows filed by an Opus builder
only once the checkpoint's plays are frozen).

## 3. R-1028, for him, whole

**Is the question right?** Yes. It is the question of where Fable's usage goes.

The question: does "Fable reads the real output itself" mean Fable reads output an Opus session produced and
runs only small read-only checks of its own?

**Yes. That is what it should mean, with one sentence added.**

What the rule is for: on 4 December proposals kept failing when you read them, because they were written
from a summary of what the engine does and not from what it actually prints. "Reads the real output itself"
was the cure: Fable's own eyes on the engine's own lines, at real moments, before it proposes. Nothing in
that needs Fable to be the one who runs the engine. An Opus builder can run it and hand over the files, and
that costs you far less.

What I would add: **Fable may run a check itself when it is one game or one count, takes minutes, and the
next thing it writes depends on the answer.** Two reasons, both from this week. First, a builder's hand-in
often says of its own explanation "not traced"; four times in round 7 the trace overturned the explanation,
and each trace was one game and a few minutes. Sending that back to a builder costs a second Fable wake,
which is dearer than the check. Second, a specification is only as good as the measurement under it, and
you asked for one wake a batch: inside one wake, Fable can only measure by doing it.

Where the line is: anything over all the development games that a builder could run from a script Fable
names goes to an Opus builder, **unless** waiting for it would mean a second Fable wake for the same
question. Today I ran four such measurements myself (about ninety minutes of the computer's time, little of
Fable's, since nothing is read while it runs), because the name's step could not be specified without them
and the brief was one wake. On an ordinary day those would be a builder's.

What burned the week on 9 December was not this. It was Fable builders used for steps an Opus builder could
do, and a Fable read after every hand-in. Both are already mended in "Holding these rules".

## 4. Set 3's marks

**Is the question right?** Yes: read what he marked, ask nothing about the rest.

He marked situations 1, 2, 3, 4, 5 and 8 (6 was settled earlier; 7, 9 and 10 stay unanswered).

| # | Moment | His call | His reason, in short |
|---|---|---|---|
| 1 | RACK v hold 10:41 | The split keeps killing NPCs; the main team fights on while one of it runs the flag | hold can pull back, and then RACK's split is in danger; press on the split for more NPCs. Gives up kills for the flag and NPCs |
| 2 | MBP v One 7:34 | The split keeps on; the main team fights on, and the AoB Derv and 8 Monk join the two on the split | A split of four against three; a Dervish takes knights through a Prot by area damage. One cannot run a flag from its defence without leaving four on two, so it sends one from the main team (four on four, MBP's main team safe) or gives up the boost |
| 3 | DMG v chic 2:16 | No option ticked; written out | The split keeps four of chic busy; the main team joins its two Air Eles (one carrying) for five on four against chic's one monk at the stand: a kill chance, more so as chic's Warrior is carrying and cannot peel. Sending the Air Ele in to the split makes only a four on four |
| 4 | Men v cope 8:08 | The split keeps killing NPCs; the main team falls back to its base | Losing five on six with the stand held and 69 s to the boost: play safe at home and win on the split. If cope sends a damage dealer back to run or to defend, pull the split back and kill five on four, or play four on four and run |
| 5 | hold v Crew 8:12 | The split leaves and rejoins; the main team fights on; a split player is called back to run the flag | A Hammer and a Mes/A with no self-heal against a monk and a damage dealer with two archers up will die and take nothing; two damage dealers given up for one damage and one monk is no better ratio at the main fight. Pull back to eight on eight and stop the boost |
| 8 | Men v Dz 7:26 | The split keeps on; the main team fights on | A plain even split while behind on flags: NPCs valued over kills, two fights rather than one; Men can run again after the cap because Dz runs on a weapon player |

**Two of his "this leaves out" notes are faults of the page he was shown, both checked (`cap.py`):**
- **Situation 2:** "I don't understand how boost can be in 120 s, MBP has stand, and flag can be in derv's
  hand ... I assume derv just capped and the engine is reading this wrong." **He is right.** One held the
  stand from 6:17 until MBP capped at 7:34.1, inside the second the page is written at. The page read the
  stand and the boost clock with that cap landed and the carrier without it. It is the same fault as the cap
  counted twice in a stored record (reads 1 and 2), in a third reader. His answer was given on a picture
  that could not exist; it should not be scored as a call against what MBP did.
- **Situation 3:** "What is 'The main fight right now: even.' I thought ... 3v4 at the flag stand?" The
  numbers at the stand are four of chic on three of DMG, as he read. "Even" on that line is the engine's
  reading of who is winning the fight, not the numbers, and the page does not say so.

**What his reasons add, for the hypotheses' list** (the Opus lead's, count first; none changes the engine
now): a split of two weapon players with no self-heal against a monk and a damage dealer with archers up
(5); two damage dealers defended by a damage dealer and a monk leaves the main fight's ratio no better (5,
and it fits his words of 7 December on ratios); a Dervish on a split takes knights through a Prot (2); a
team losing the main fight a player down, with the stand held and its split winning, falls back to its base
(4); a defence that cannot spare its runner (2).

**For a builder, small, when another set is drawn:** the page reads every fact of a second on one side of
any cap inside it, and "the main fight right now" says the numbers.

## 5. The T7 session's two questions

**Right questions; both answered in `fa36-read-2.md`, unchanged.**
1. The seven later "opening" plays stay out. "The opening" is his definition (R-500, R-541: the flag plays
   before the first cap), the similar cases leave out the same 43 by the same key, and T7 is about the
   answer to a run.
2. Yes, it changes read 1 (b). The double-run arm is anchored about fourteen seconds before our cap, so it
   counts that cap once where the other arms count it twice; every arm's change holds the cap, but the arms
   are a flag apart in the start they are matched on and their clocks start at different seconds. It is a
   clock fault of the "from our cap" scenarios, for a later round's list. The mend named in read 1 is
   withdrawn. Situation 2 of Set 3 is the same fault seen by him.

## Decided by Claude (his to overrule)

- The name's step is N2 alone, built by an Opus builder behind the switch; not accepted until its moved
  plays are read.
- No rule about who the main team is is written from his two answers; R-1108 and R-487's bracket are
  flagged to the filer as limited by them.
- S1 is dropped. S2 goes to the `_numbers` item as a measured candidate, unread; Men v hold 10:40 is that
  item's named test.
- The commentary's test is four counts after the checkpoint; the match stays out of the development set and
  the key; its rows are filed only after the checkpoint's plays are frozen.
- Set 3's situation 2 is not scored against what the team did.

**For WRONG-TURNS, two lines.**
"11 Dec 2026 (mine). Read 1 of Fable Analysis 36 said that with no main fight chosen by Men's lone Ranger,
R-519's question would not arise at Men v hold 10:40, and made the moment a named test of the name's step on
that sentence. Measured two days later it changes nothing there: hold's own main team stands in the same
told fight. The rule: a sentence of the form 'without X, Y would not happen' is measured before it moves a
test from one step to another."
"11 Dec 2026 (the project's). At Apes v cope the recommendation to him was (a), the five as the main team,
argued from the rulings on size (R-487, R-1108), while his three rulings on the same shape (R-506, R-560,
R-502's 'tried and not kept') all called five round the back a split. He answered (b). The rule: before a
recommendation on who a group is, his rulings on that shape are set in a table beside the rulings on size,
and the recommendation follows the shape."

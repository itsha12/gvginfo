# Fable Analysis 32, read 2: 6a's stop, measured item by item (9 December 2026)

**In short.** The stop is right, both failing rows are right as he marked them, and both faults are in my
specification, not in the build. I laid the builder's patch on a scratch copy with a switch for each item and
ran every item alone on all 82 development games. Two of my ten items carry almost all of the 320 and 275
moved plays, and each breaks one row:

- **Item 2 (the rest of his team by the second) breaks HC v cope f1-3d0f-15.** I dropped a clause the code
  states in its own comment: a player still to come to the split is coming with it, he is not "the rest".
- **Item 3 (the chase by its stretch) breaks Men v hold f1-572c-20.** I told the builder that what the
  chasers hit is not asked. The two conditions I removed (in the field, no NPC taken) were his marks.

**Both come out of 6a.** Neither is needed for what 6a is for. What is left is the part his sentence asks
for and nothing else: who is on a record is read from his own spells. Measured alone it moves six split plays
in one game. The other items (4, 5, 6, 7) are each a change of what is told today; they are not laid in until
5a' is on and a named test shows which of them it needs, one at a time. Section (c) is the next measurement.

**For Denning: nothing new.** The one question of read 1 stands (hold v RACK 7:00).

**Read whole:** `rebuild-step6a.md`, `apply6a.py` (the whole change to `jobs.py`), `failing_rows_6a.md`'s two
rows, `trace_nway_v_hook_chase_5ap.txt`. **Measured by me** (`fa32-read-2/`; the builder's patch on a copy of
6349cf58 outside the repository, `item_switches.diff` is what I added to switch each item; the hold on, no
5a'): `split_plays` and `push_plays` of all 82 games with each item alone and in groups, against the same
code with every item off. My comparison is by side, seconds and words with the order of names ignored; it
counts a changed line as one gone and one new, so it reads higher than `compare.py`'s gone and new and lower
than its changed. **Not read or run:** any score or self-check; the numbers, flag and held-in-base plays;
`gone_new_6a.md` against the replay; the 62 chases one by one; the stored facts.

## (a) Each item alone

| Item | Gone | New | Games | |
|---|---|---|---|---|
| 1. On it inside one of his own spells | 6 | 3 | 1 | hold v Dz 15:24, as Fable Analysis 31's scratch |
| 2. The rest of his team by the second (as built, with 1) | 275 | 259 | 35 | breaks f1-3d0f-15 |
| 2, with "still to come is coming with it" put back | 142 | 127 | 19 | the row passes again; still not small |
| 2, the same, asked only of the split player himself | 37 | 33 | 7 | not read |
| 3. The chase by its stretch (as built) | 168 | 124 | 20 | breaks f1-572c-20 |
| 3, with "in the field, no NPC" asked of the stretch | 24 | 103 | 14 | |
| 3, the same, and today's test first | 24 | 9 | 4 | still unmakes a split fight (below) |
| 4. He was defending within 20 s of joining | 11 | 10 | 4 | not read |
| 5. Five went home in this stretch | 31 | 23 | 9 | the ten plays of read 1, each with its other side |
| 6. The push on a flagger by its stretch | 0 | 0 | 0 | |
| 7. The pushers on the record at that second | 12 | 28 | 14 | all push plays; one read (below) |
| 10. The other team's split at that second | 0 | 0 | 0 | a stored key only |
| All ten | 474 | 429 | 44 | |

(3,610 split and push plays with every item off. Lists by item: `moved_item_*.txt`.)

**The HC v cope row** (https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map, 2:00 to 2:30).
HC's Hammer comes to the Ranger at 2:08 and three more of HC are on the same record from 2:20. As built, a
member is "the rest of his team" until his own first second on the record; I did not trace the seconds, but
the play of the two at 2:08 is gone with item 2 alone and with no other item. With item 2 alone the play at 2:08 goes; with the clause
put back it returns line for line. The code's own comment, which I read and did not carry over: "a player who
went home from it is of the rest, though the record lists him (one still to come to it is not: he set out
with it, a step behind)".

**The Men v hold row** is as the builder traced it. Men's AoB Derv stands at hold's front door killing three
NPCs while the split he had answered is at his own back door; that is a split of one, as marked.

**Why item 3 cannot be mended by putting the two conditions back.** With "in the field, no NPC" asked of the
stretch, and today's whole-record test asked first, it still reads NwAy v Men 1:44 to 4:34
(https://gvg.report/report/506102ee-ef94-5ecf-a485-c1c836193322#map) as a chase: Men's four fight NwAy's four
on NwAy's back path for nearly three minutes, told today as a 4 v 4 split fight, and by R-365 a split fight
wherever it stands. So a chase read by its stretch needs every test today's reading of "a defence that turns
into a split" already has (the turn-off passed, a fight of its own for 12 s). That is a rebuild of a reading
that carries his marks, from one ruling's words. I will not specify it.

**Item 7, one play read from its line only:** HC v cope 1:04 to 1:21, new, "HC pushes cope's flagger (Mes/A,
carrying) with one player". His rows f1-3d0f-3 and 7 read that minute as HC's Ranger on a split whose lone
defender carries his flag (R-430), marked correct. So item 7 alone tells a push where he marked a split.

## (b) What I got wrong

Read 1's table was written from reading the code and from one cause argued in Fable Analysis 31's read 3 (the
Hammer at OG v cope "could not be seen to be with his main team"). I measured item 5 before specifying it and
none of the others. With item 1 the Hammer is off the split between his spells whoever "the rest" is, so
item 2 was never needed for that test; and item 3 replaced a test built on his marks with a ruling's words.
Both are wrong turns the handovers name (51, 56, 58), made again.

## (c) The next measurement: 6a as R-439 alone, then 5a' on it

**6a, second measure.** From `step6a_measured.patch`, keep:
- the record's new fields as built (`spans`, the answer's `spells`, `went_back_at`, `npc_at`);
- item 1 (`inspan` in `raw`), items 8 and 9 (`died_main`, the second runner), item 10 (`own_split`,
  `lord_damage`), and the stored facts given the spells.
Take out, back to the code as it is at 6349cf58: item 2 (`mates_at`: `raw`, `at_main` and `blocks` read
`mates` as today), item 3 (`chased` as today, the whole-record test), item 4, item 5, items 6 and 7.

Report as before: the score at the switch with every failing row; `jobs.selfcheck`, and the match if it is
not 0; `compare.py` by kind with every gone and new play; the switch off byte for byte; the marked-correct
rows beside the plays (`beside.py`). I expect the six and three split plays of hold v Dz 15:24 and whatever
items 8 and 9 move in the flag plays, which I did not measure. **Stop** on any passing row failing.

**6b on that**, in the same hand-in if 6a holds: `step5a_prime_measured.patch` unchanged. Report the same, and
each named test of read 1 as it reads: NwAy v hook 3:04, OG v cope 2:58 and its one play to 22:56, OG v
cope's five pushes on cope's flagger, hold v RACK 7:00, the guards. **A named test failing here is not a stop
and not to be mended**: it is what tells which of the items left out is needed. For each that fails, the
builder says which whole-record use it runs through, and I (or my successor) specify that one item from the
trace, measured apart, with its gone and new plays read. What I expect to fail: NwAy v hook 3:04 (the chase)
and the five pushes (item 7); what I expect to hold with item 1 alone: OG v cope 2:58.

**Item 5 apart from all of it**, since it is a fault of today's reading with or without 5a': one measurement
of item 5 alone on the second 6a, its ten plays listed with links. It is not laid in before he has answered
on hold v RACK 7:00, because it changes a row he marked.

**The builder's uses I did not list** (`npc_ev` and the footmen crediting a member back with his main team;
`moments.undefended`; the leave before a base res; "split grows"; `situation` 163): left as they are in 6a.
The first belongs with 6b's reading: under 5a' a member between his spells who stands by a dying NPC would be
credited to the split. Report it there if a play shows it.

## (d) The builder's two questions

1. **What tells a defender who goes on to split from a chase?** Today's test, unchanged: the whole record
   stood in the field and took no NPC, and half its players were of that split's answer. I withdraw item 3
   and my answer on it. "In front of it" is not given a measure by me.
2. **Back to today's two conditions, or measured apart?** Back to today's test whole, in 6a. The chase under
   5a' is taken at 6b from NwAy v hook 3:04 failing there. The direction I would trace first, not a
   specification: 5a' is written to keep "a split a record holds", and a record that is a chase by today's
   test is not a split, so 5a' should have nothing to hold there and the record would end where it ends
   today. Whether that can be asked inside `_over` is the builder's to say from the code.

## Decided by Claude (his to overrule)

- Items 2 and 3 are withdrawn; f1-3d0f-15 and f1-572c-20 are right as he marked them.
- 6a is the record's spells and the readers that ask only "is he on it at this second" (items 1, 8, 9, 10
  and the stored facts). Items 4, 5, 6 and 7 are not part of it.
- Under 5a' a failing named test names the next item; each is specified from its trace and measured apart.
- Item 5 waits for his answer on hold v RACK 7:00.
- No measure is given to R-1092's "in front of it".

**For WRONG-TURNS, one line (mine):** "9 Dec 2026. Step 6a specified as ten items from reading the code
(Fable Analysis 32, read 1), one of them measured. Item 2 dropped a clause the code's own comment states (a
player still to come to a split is coming with it) and item 3, with my answer that what the chasers hit is
not asked, replaced a test built on his marks with R-1092's words. Measured: two passing rows failed and 320
plays went; alone, item 2 moved 275 and item 3 moved 168, and the one item his sentence asked for moved six.
The rule: a list of changes is measured one item at a time before it goes to a builder as one build, and an
item not needed by a named test is left out."

# Fable Analysis 31, read 3: 5a' at 322 and 0, its plays read, and the switch (9 December 2026)

**In short.** 5a' passes every row and **is not to be built.** I read the gone and new plays of the two games
that carry most of them, and in each there is a play that is plainly wrong and of a kind that matters: at OG v
cope a **full collapse that did not happen** (2:58), and at NwAy v hook **a chase told as a split again, on the
very moment he marked wrong and the code names** (3:04). Neither is 5a's own doing. The record 5a' makes is the
right one (OG v cope is one split of 24 minutes, as R-1093 has it). What fails is everything in `split_plays`
that reads a record: it was written for short records and asks "who is on it", "where was it" and "did it take
an NPC" of the whole record, not of the second. **Step 5 closes with the hold alone. 5a goes with Step 6**, which
rebuilds that same reading (who is on a split and who answers it, second by second) and is where it belongs.
**`GVG_MAIN_BUILD`: off, for now**; it is decided for the hold alone once two things are in (section b).
**For Denning: nothing new; read 1's question stands for the morning, and it now gates the switch.**

Read whole: `rebuild-step5b.md`; `gone_new_5ap.md`, all 307 lines, sorted by game (the 114 with no near twin
set out one by one). **Read against the replay by me** (`fa31-read-3/`; 5a' on a copy of 27dfb63b outside the
repository, the hold on): OG v cope 0:08 to 24:22, every split play both ways, and the layout by group and name
from 2:20 to 3:30; NwAy v hook 0:04 to 7:56, every split play both ways; 옷옷옷옷 v Team's split plays both ways,
not against the layout. **Measured by me** (split plays only, all 82 games): a scratch change to how
`split_plays` reads a record's members. **Not read:** the other thirteen games with gone or new plays; the
numbers plays; the rest of Step 4's `gone_new.md`.

## (a) What the hand-in shows, and the plays read

The measurement is clean: 322 and 0, self-check 0, switch off byte for byte, no record made or lost, 98
records changed. The builder's one open point, why HC v cope's record still ends 5:38: it is the Ranger, who is
on the enemy's ground and never named until 5:40, kept on the split at 5:38 (my trace of read 2). The plays do
not move because he is walking in to the push from 5:24 and counts on neither.

Where the 114 plays with no near twin are: OG v cope 26, 옷옷옷옷 v Team 26, hold v Dz 9, NwAy v hook 8, hold
v BcS 8, Team v hook 7, xxx v ohno 7, NwAy v Men 6, and seven games with two to four.

**1. OG v cope** (https://gvg.report/report/84586253-61c8-5848-ad75-1bfda24302ba#map).
- *The gain.* Today tells OG's split at cope's back door as four plays end to end (0:32 to 7:16, 7:14 to 9:42,
  9:40 to 13:42, 13:40 to 22:56), cut where OG's Ranger happened to cross the line. 5a' tells one from 3:18 to
  22:56. That is the game as it was.
- *The fault* (look from 2:20 to 3:30). At 2:24 OG's Hammer and 8 Monk leave the back door and by 2:40 stand
  with OG's main team at the stand, named, in the stand fight. Only the Ritualist is left at cope's back door.
  Today: "Hammer, 8 Monk leave OG's split at 2:26: 3 v 2 becomes 1 v 1", and they join it again at 4:32.
  Right. 5a': "OG's split by the back door: two players (Ritualist, Hammer) against 6 defending", then **"cope
  turns on it from 2:58 with 8: full collapse"**. The six and the eight are cope's main team fighting OG's main
  team at the stand, with the Hammer among them. Nobody turned on anything.
- *Why.* The one long record lists five players over its 24 minutes (the Ranger and the AoB Derv are on it
  late). `split_plays` takes "the rest of his team" as the players the record never lists, so the rest are now
  three, and its test "he stands with three of the rest" can no longer see that the Hammer is with his main
  team. With today's short first record the rest are five and the test works.
- *Also lost:* five pairs of "OG pushes cope's flagger with one player" (2:44, 3:34, 4:30, 8:48, 10:00). A push
  on a flagger is not told when its player is listed on a split record open at that second
  (`_split_on_carrier`), and the long record is open for the whole match and lists the pushers. I did not read
  whether each of the five was a push worth telling; the reason they went is not a GvG reason.

**2. NwAy v hook 3:04** (https://gvg.report/report/dae60f33-00a0-5b98-ae10-69a8b5424269#map, from 2:30; the
history row s1-20, his mark on the old page: wrong). NwAy's Dervish, 8 Monk, Mes/A and Prot defend hook's split
at home to about 3:04 and follow it out. His words, kept in the code beside the test: "the split is hook's,
chased out, and its Air Ele dies at 3:48". Today no split of NwAy's is told there. With 5a': **"NwAy's split by
the back door: 4 players (Dervish, 8 Monk, Mes/A, Prot) against 3 defending", 3:04 to 4:20**, then three more
plays of it to 5:10. The chase test asks of the whole record that it stayed in the field and took no NPC; the
record now runs to 4:28 instead of 3:46, and no longer reads as a chase. This is the one history row that
turned, and it turned the wrong way.

**3. 옷옷옷옷 v Team** (plays only). Two records where today has six. Most plays are the same pieces under new
starts. One differs in kind: at 18:04 today tells "one player (Air Ele); Team turns on it with 8" and 5a' "5
players (Air Ele, Prot, Dervish, Mesmer, Fire Ele); Team turns on it with 8". I did not lay it out; after OG v
cope I would not trust the five.

**What the three say.** Two of two games read against the replay hold a false play, both from one cause, and
the third shows the same shape. The other thirteen games are long joined records of the same kind (xxx v ohno
18:08 to 26:08, Team v hook 12:22 to 20:18, Dz v Crew 16:42 to 25:26). I stopped reading there: the verdict
does not need them.

**One scratch test, so that the cause is measured and not only argued** (`fa31-read-3/spans_scratch.txt`,
`an8.txt`; split plays only). I let the record keep each player's own spells on the split and let `split_plays`
count a player only inside one of them. With the hold alone, 7 split plays of 3,192 differ from today's, all in
one game (hold v Dz 15:24). With 5a', OG v cope's false collapse is gone and the Hammer and the 8 Monk leave at
2:24 and come back at 4:32, inside one play 0:32 to 22:56. So that part of the cause is real and cheap. It does
not touch the chase test or the flagger pushes, and 255 split plays in 26 games still differ from the hold's,
unread. It is evidence for Step 6, not a specification.

## (b) What is decided

**1. 5a' is not built.** Its patch stays in the notes (`rebuild-step5b/step5a_prime_measured.patch`).
`r6-rebuild` stays at 27dfb63b.

**2. Step 5 closes with the hold alone.** What Step 5 found, for the documents:
- A split record ends early by `_over`'s nobody-left test: 79 of the 153 records that end "main team joined"
  end there (the builder's table), and a whole-match split is cut into pieces (OG v cope). R-1093 says
  otherwise. Measured and not built.
- How a record is made is sound (hold v Men, the count); nothing was changed.
- The name at five round the back and three at home: two small faults of the judgement (six and seven readings
  in 82 games), counted, not mended, waiting on his answer.

**3. 5a moves to Step 6.** Step 6 is the answer to a split by R-1093, in `split_plays`. It has to read, second
by second, who is on the split and who is turned to it, and that is the reading 5a breaks. So Step 6's
specification will carry, as its first part and before any answer is counted:
- a record keeps each member's own spells, and a play asks "who is on it at this second" of those (R-439: "who
  is on a split is who is there at that moment, not everyone it ever had"); my scratch test is the starting
  measure (7 plays, one game, with the hold alone);
- the tests that ask something of a whole record are asked of the stretch they are about: the chase
  (`chased`: in the field, no NPC), the push on a flagger (`_push_not_split`, `_split_on_carrier`), and the
  others the builder finds by reading every use of a record's `members`, `where`, `npcs`, `t_in` and `t1` in
  `jobs.py` (I counted about ten);
- then 5a' as measured, on top, with NwAy v hook 3:04 (no split of NwAy's), OG v cope 2:58 (no collapse; one
  play to 22:56) and the five flagger pushes as named tests beside the 322.
That is one build with one measurement, not three more variants of this one. I write it when the co-ordinator
calls for Step 6, with the 34 marked split rows where the answer differs read first, as both handovers ask.

**4. `GVG_MAIN_BUILD`: off, for now.** The switch now means the hold of the name and nothing else. Fable
Analysis 30 held it back because its two largest re-tellings (Apes v cope, ohno v Book) "sit on Step 5's
fault". Step 5 has shown they do not: they sit on the name's own lines and on his open question. So the hold
can be judged by itself, and two things decide it:
- **His answer on Apes v cope** (read 1, section c). With the switch on, that play is told as Apes's main team
  five against four; with it off, as a split of five and a full collapse on it. If he says the five are the
  main team, the hold is right there. If he says a split, the hold loses a play he wants, and the name's line
  is mended before the switch.
- **The rest of Step 4's `gone_new.md`** (about fourteen situations, and the three Fable Analysis 30 could not
  call). That is my next read, and it needs no builder.
My expectation, said as one: on, once he has answered (a) and if the fourteen read like the first eleven.

**Next for the builder:** nothing from this read. Step 5 needs no commit. If the co-ordinator wants the builder
busy before Step 6's specification: 0e's and 5a's figures and this read's finding into ENGINE_NOTES 11 or its
own section (documents only), and the recount of the piles with "after a wipe" as a side up
(`rebuild-step4b.md`, section 3; Fable Analysis 29's debt), which gates nothing.

## (c) For Denning

**Nothing new.** Read 1's question stands for the morning as written there (Apes v cope from 6:28,
https://gvg.report/report/ce7e957d-b8a2-5c04-a7cf-b0e4f3fa5816#map: the five as Apes's main team pushing the
back door, recommended, or as a split with cope's collapse told). It gated no build yesterday; it now decides
the switch.

## Decided by Claude (his to overrule)

- 5a' is not built, though it passes 322 and 0: two false plays in the two games read (a full collapse at OG
  v cope 2:58; the chase of NwAy v hook 3:04 told as a split against his mark).
- The record 5a makes is right; the fault is in how `split_plays` reads a record. No further variant of 5a now.
- Step 5 closes with the hold alone. 5a is taken with Step 6, behind a reading of a record's members by the
  second, with three named tests.
- `GVG_MAIN_BUILD` stays off until his answer on Apes v cope and my reading of the rest of `gone_new.md`.
- The other thirteen games of `gone_new_5ap.md` are not read.

**For WRONG-TURNS, one line (mine):** "9 Dec 2026. Step 5a was specified and measured on split records alone
(Fable Analysis 31, reads 1 and 2), with 'which told plays it changes: not known' written into the
specification. It passed every row and told a full collapse that did not happen (OG v cope 2:58) and a chase
as a split against his mark (NwAy v hook 3:04): the plays read a record as a whole, and a record five times
longer broke them. The rule: before a change to a record is specified, read every use of that record in the
plays and say what each asks of it; 322 and 0 on his rows is the floor, and the gone and new plays are read
before the word 'built', as they were here."

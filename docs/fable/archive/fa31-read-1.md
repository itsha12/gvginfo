# Fable Analysis 31, read 1: Step 5 specified from the traces (9 December 2026)

**In short.** I read the three traces against `_over`, `attempts` and `main_team` line by line, and then measured
before writing. They do not show one fault in how a split record is made. They show three different things:
1. **The end of a record is wrong, and widely** (Fable Analysis 29's piece, now measured by me on all 82
   development games, records only). When two or fewer of a team are left off the enemy's ground, `_over` reads
   everybody over there as one main-team push, so a split at the back door stops being a split the second its
   main team steps up to the front door. That goes against R-1093 in his own words. **This is Step 5, and it is
   specified below (5a).** It changes 105 of 500 split records and makes none.
2. **How a record is made is not changed.** hold v Men passes for a sound reason, by one reading. The count's 42%
   is how every real split begins, not a fault. No clause is added (R-465).
3. **The two big re-tellings (Apes v cope, ohno v Book) are the name's, not `_over`'s**: two lines of the
   judgement take the name from each other at "five round the back, three at home". One part of that is a plain
   fault I can name; the other is the question he left open in R-506. **A count is asked for (5b), no mend.**

**For Denning: one short question, for the morning, not tonight** (section c).

Read whole: `rebuild-step4e.md`, the three trace files, `c5_off.txt`, `c5_rows_off.md`; `Moments._over`,
`attempts`, `_attempt`'s end, `main_team` and the head of `jobs.split_plays` on `r6-rebuild` 27dfb63b; the
rulings named in `fa30-handover.md`. **Traced and measured by me** (scripts, lists and the scratch patch in
`fa31-read-1/`, run on a copy of 27dfb63b outside the repository, the hold on): the split and push records of six
games with 5a off and on; Apes v cope 6:10 to 10:00 and ohno v Book 15:28 to 16:32 by group, name and line; OG v
cope 5:30 to 14:00 by group; the records of all 82 development games with 5a off and on. **Not read or run:**
any plays file (my measurement is of records only: no play, no score, no self-check); `gone_new.md`'s unread
situations; the rest of `split_plays`.

## (a) What the hand-in shows, and what my own reading adds

The build is as specified and the checks are good. The GitHub Development check failing on the three known rows
is the co-ordinator's, decided.

**How a record is made and ended, as the code has it.** At each reading a player is on a split when he is on
the enemy's ground and not named (with a few clauses for his back line, a held base and walking in). Readings
are joined across 20 s; 15 s on it makes a spell; overlapping spells are one record. **A made record's telling
never asks the name again**: `split_plays` follows its players "for as long as they stay on the enemy's ground,
past the record's own end", until three of the rest of their team stand with them (its own comment: "The
engine's own main team label is not asked"). So the name decides a split only at its first seconds, which is
exactly where the name is least settled. That is why ten seconds of the name can make or unmake a three-minute
play.

**(i) hold v Men 4:46 to 5:36** (https://gvg.report/report/b870f84e-b838-5f2a-ae83-b1e25499d9ee#map, from
4:46). No record, off or on, and the same plays. Men's three at the door are read as the push to 4:58 (their
team mates are still over there), on a split for 14 s (5:00 to 5:12), and named from 5:14. The builder asks
whether this hangs on the 15 s floor. It does, by one reading, and the floor is doing its own job: "a player is
on a split after this long on the enemy's ground away from his team". Fourteen seconds between two stretches as
the main team is not a split, and R-1111 says the same of anything that short. **Nothing is mended; it becomes a
guard on every later change** (no split record of Men's three, his row's numbers plays as they are).

**(ii) Apes v cope and (iii) ohno v Book: one mechanism, in the name.** Both traces show the name going from
the three at home to the larger part away for one reading, every twelve seconds (Apes v cope 6:46, 6:58, 7:10;
ohno v Book 15:50, 16:02, 16:26). From the code:
- "His guide of the base: the larger part away" gives the name to the part away once it has been larger than
  all the players at home for 12 s.
- At the very next reading the front-lane line takes it back for the part at home, **unless** five of the part
  away were named at the reading before and each of them last passed a back door and stands on the enemy's
  ground ("R-487: five or more of it round the back"). That exception can keep a name; it can never give one.
- So with five walking out, the name flips every 12 s until all five are over the line (Apes v cope: 7:10, the
  layout shows the Ritualist the last across). With four away it never settles (ohno v Book to 16:02).
- And it is lost again on a detail. **ohno v Book 16:16**
  (https://gvg.report/report/9eb315c2-bb0f-54aa-ae59-20db911cdbed#map, from 16:00): Book's five stand together
  in ohno's base, named by R-487 since 16:04; Book's Mesmer walks past a front door inside that base; his "last
  door" turns to front, the count of five "round the back" is four, and the name goes back to the three at
  home. The same five, in the same place. At Apes v cope 8:20 the five step back off cope's ground for ten
  seconds and lose it the same way.
The hold cannot steady this, as Fable Analysis 30 saw: losing the name takes one reading and getting it back
takes the guide's twelve seconds, so each wander is just over twelve. With the hold on, Apes v cope makes no
record (the five are named from 6:58, their spells 10 to 14 s) and ohno v Book's record is cut where the name
sat 26 s.

Two things are mixed here and must be kept apart:
- **A fault of the engine's own line** (the count of "five round the back" by each player's last door, not by
  the group; a name the guide gives taken back at the next reading). No ruling of his says either.
- **His open question**: when five go out by the back and three stay home held in by four, are the five the
  main team (R-487: "at 5 and 3 the five"; R-1108: size decides an uneven divide) or a split to be dealt with
  at once (R-506, whose own words he said "we may need to revisit")? The engine's lines say the main team
  unless the enemy has five or more in the base. Section (c).

**The count.** 42% of records are made by players off the name for under twelve seconds, and 17 of the 42
records that carry his Classic split rows are among them. The list (`c5_rows_off.md`) is HC's Ranger, RACK's
Ranger, hold's two Eles, RACK's five out of the held base: real splits, off the name for 2 to 8 s because a
player who walks away from his team is dropped by the name at once. **The count does not tell a flip from a
split, and a twelve-second clause on the making would only repeat the hold.** None is specified.

**What the three have in common is therefore not the making. It is that a split is read by the name and by
which ground a player stands on, where R-1093 reads it by whether the groups have merged.** That shows most in
the one place the traces only brush (hold v Men 4:50 to 4:58, "fewer than three left off the enemy's ground,
all over there read as the push"), and it is Fable Analysis 29's Step 5. I measured it.

**The nobody-left test, measured** (`fa31-read-1/an5min.txt`; the hold on; records only; my scratch patch, not
the builder's). The line in `_over`: when fewer than three of the living team are off the enemy's ground,
everyone over there is the push. It was written for "nobody left to be a main team". What it also does: OG v
cope (https://gvg.report/report/84586253-61c8-5848-ad75-1bfda24302ba#map, any minute from 0:16 to 24:16): OG's
8 Monk, Hammer and Ritualist stand at cope's back door and OG's four at cope's front door, in two separate told
fights, the Ranger running flags (by the record for the whole match; I read the layout from 5:30 to 14:00). That is R-1093 to the letter ("4 at the backdoor and 3
at the front, that really is 2 different teams until they properly merge"). Today it is four records (0:16 to
5:36, 7:14 to 7:56, 9:40 to 11:58, 13:40 to 24:16), three of them ending "main team joined", cut whenever the
Ranger is also over the line.

| Development set, 82 games, hold on | Today | With 5a |
|---|---|---|
| Split records | 500 | 466 |
| Unchanged | | 395 |
| End later | | 85 (middle 42 s; 20 within 12 s, 17 at 14 to 30 s, 10 at 32 to 60 s, 38 over 60 s) |
| Joined with the record after it (start earlier) | | 34; 27 records now hold two or more of today's |
| New records / records gone | | 0 / 0 |
| Of today's ends "main team joined" among the changed | | 37 stay so, 32 become "left", 12 "routed", 4 "match ended", 1 "killed" |
| Games with a changed record | | 40 |
| Records with one of his Classic split rows (42) | | 4 change, each at its end by 4 to 16 s (HC v cope 4:28, Men v hold 9:18, 옷옷옷옷 v RACK 9:28, hold v RACK 7:00) |

It agrees with the builder's 0e (105 of 151 "main team joined" records ended by this test; R-1094's merge a
middle of 23.5 s after the record's end, 44 over a minute). On the named moments: Crew v hook fae27012 (run
alone) the split of four ends 7:06 where today ends 6:38 (his merge about 7:10), and its first split is one
record 0:20 to 4:08 where today has two with all eight "the push" between; Men v hold 9:18 ends 10:54 (today
10:40; his 11:08); HC v Team 9:52 to 13:14 unchanged; hold v Men, Apes v cope, ohno v Book unchanged.

Two earlier trials of mine failed and shaped the wording, so they are said: applied to every un-named player on
the enemy's ground, it made a false split of Men's three at hold v Men from 4:32 (a Prot standing off his
group); applied to any player on a split in the last 20 s, it made 15 new records out of stragglers (Men's
Ranger at Men v RACK 12:08, R-579's own example). **It must only keep a split a record already holds.**

## (b) Step 5

**5a. A split a record holds does not end by its main team stepping onto the enemy's ground; it ends at the
merge.** One measurement, uncommitted, in a scratch worktree, behind `GVG_MAIN_BUILD` with the hold.

His sentences: "If a team has 4 at the backdoor and 3 at the front, that really is 2 different teams until they
properly merge" (R-1093). "Two groups of a team are properly merged from the second a monk of either group is
in casting range of one of the other group's players, held for the usual 12 seconds" (R-1094). "A split stays a
split until the rest of its team comes to the same fight, by whichever door" (R-560; "standing at the other door
is not it").

The line as it is: `if len(live) + self.main_lost(tm, t) - len(deep) < 3 and len(deep) > len(push): push = deep`.

As specified. Every word the rulings do not have is marked *added*:
- Where that test holds and a named player is on the enemy's ground, a player there who is not named **and
  has been on the split for `SPLIT_MIN_S` or more in his running spell** (*added: counted as `attempts` counts
  a spell, readings joined across `SPLIT_GAP_S`; it is what makes it "a split a record holds"*) stays on the
  split, until the merge.
- The merge is R-1094's, measured directly, as 0e measured it: a monk (`_healers`) of either within `CAST_R` of
  a player of the other, held `JOIN_S` and dated from when that began, as `held` in `_followed` has it; *(added)*
  the two groups are the un-named players on the enemy's ground and the named living players, and once merged
  they stay so until the test has failed for `JOIN_S` running (R-579, copied from `held`, not worded afresh).
  From the merge everyone over there is the push, as today.
- *(Added:)* where no named player is on the enemy's ground the test stays exactly as it is.
- Everything else in `_over`, `attempts` and `split_plays` untouched. The switch off is byte for byte.
My scratch patch (`fa31-read-1/scratch_5a.patch`) is one way to do it and is not the specification: its `held`
is my own loop and it recurses a reading back. The builder writes it properly.

Checked in words against the rulings it could touch. R-364 (a main team pushing in is not a split): a player
not on a held split is the push as today. R-392 (a dead main team): `main_lost` is still in the test. R-560's
two confirmed ends are told ends, set by `split_plays`' own test, which is not touched: HC v Team 13:22, Men v
hold 11:08 must stay. R-506: its clause sits above this line, untouched. R-579, R-1111: nothing under twelve
seconds is made, because nothing is made.

Which told plays it changes (WRONG-TURNS 52): **not known, and that is what the measurement is for.** I
measured records only. I expect split plays that today stop early "because the next reading does not hold 12 s"
(31 of 0e's 151, the merge a middle of 66 s later) to run on; push and held-in-base plays of the same seconds
to lose the split's players; and the stored facts of a record (its end, its kills and NPCs, `split_space`) to
move in 105 records. I make no forecast of the score.

**Report:** the score at the switch with every failing row, link and time; `jobs.selfcheck`; `compare.py`
against the hold-on plays by kind, every gone and new play listed as in `gone_new.md`; the 151 "main team
joined" records again as 0e's two tables (which rule ended the record; seconds from the record's end to the
merge); and how these read: Crew v hook fae27012 0:15 to 7:10 (run alone); OG v cope 0:16 to 24:16; Men v hold
9:18 to 11:08; HC v Team 12:32 to 13:22; hold v Men 4:46 to 5:36 (the guard); 옷옷옷옷 v RACK 9:28 to 10:52;
hold v RACK 7:00 to 12:18; Apes v cope 6:20 to 9:54; ohno v Book 14:44 to 20:56.
**Stop** on any passing row failing: hand in the rows, tune nothing. I trace the first failing row of each game
before anything else is written.

**5b. A count, read only, beside it; no mend.** On the development set, the hold on: how often the name leaves
a part of five or more that the R-487 line named at the reading before, while those same players still stand in
one chain group; split by why (one player's last door turned; a player stepped off the enemy's ground; a death;
other); how long until the name is back; and which told plays start or end within 12 s of each. And how often
"his guide of the base: the larger part away" is followed at the next reading by another line taking the name
back. With the ten longest, links and times. This sizes the fault of (ii) and (iii) before anyone words a mend
for it; a mend there is a change to the judgement and waits for the count and for his answer below.

**Nothing else.** The making of a record, `SPLIT_MIN_S` and `SPLIT_GAP_S` are not touched.

**The switch.** Still set once, after Step 5, hold and 5a together. If 5a holds 322 and 0, I read its gone and
new plays (ten of each, the longest first) and the rest of `gone_new.md` before I say on or off.

**Owed by me, after 5a's measurement:** the main-team design's section 3 replaced in place (not written now: a
design text ahead of its measurement is how four of the last six wrong turns began).

## (c) For Denning: one question, for the morning

Not tonight. It gates no part of 5a. It gates the mend of the name at this shape, and it decides which of two
tellings of a three-minute play is his, so I would not leave it to the round's marking.

**Apes v cope, from 6:28** (https://gvg.report/report/ce7e957d-b8a2-5c04-a7cf-b0e4f3fa5816#map; look from 6:20
to 7:20, then 9:20 to 9:54).
- cope's 7 Monk, Mesmer, Necromancer and AoB Derv stand in Apes's base by the front. Apes's 7 Monk, Prot and
  Mesmer stay at home against them: three against four.
- From 6:30 Apes's other five (8 Monk, AoB Derv, Necromancer, Ritualist, Warrior) go out by the back. They
  reach cope's back door at about 7:10, where cope's other four (8 Monk, Prot, Ranger, Hammer) defend at home:
  five against four. It stays so for two minutes.
- From about 9:20 cope's players come home; by 9:40 cope has six there, and Apes's five are routed by 9:56
  (the 8 Monk and the AoB Derv die at 9:50 and 9:52).

The engine can tell it two ways:
- **(a) The five are Apes's main team pushing cope's back door, five against four; the three at home are a
  defence.** cope coming home at 9:30 is cope's main team returning onto that push. This is what his rulings on
  size say (R-487: "at 5 and 3 the five"; R-1108) and what the rebuilt name gives.
- **(b) The five are a split, as at 옷옷옷옷 v RACK ("clear split of 5"), because the players they left are
  held in their base; and cope's move at 9:30 is a full collapse on a split.** This is what the engine tells
  today. At 옷옷옷옷 v RACK the enemy's whole main team stood in the base; here it is four of cope.

My recommendation is (a), with one thing said plainly: his own words on this shape were that the name "doesn't
really matter", and that what matters is that it is "a decision point that the enemy will have to deal with".
Under (a) that decision of cope's is still read, as the numbers at each base and as cope's choice to come home;
it is not called a collapse. If he sees it as (b), the line between the two is his to give: is it that the
players left at home are held in, whatever number holds them?

## Decided by Claude (his to overrule)

- Step 5 is 5a (the end of a held split at R-1094's merge, in `_over`'s nobody-left test) and the count 5b.
  Nothing in how a record is made is changed; `SPLIT_MIN_S` stays.
- hold v Men 4:50 to 5:22 is right as read, for a sound reason; it is a guard, not a mend.
- 5a keeps only a split a record already holds (15 s on it); it makes no record.
- The count's "off the name under twelve seconds" is not a test of a fault; no twelve-second clause on the making.
- The name's wander at five against three is two things: an engine fault (counted first, 5b) and his open
  question on R-506 (asked in the morning).
- The design's section 3 is replaced after 5a is measured, not before.

**For WRONG-TURNS:** none this read. (My two failed trials were scratch measurements, caught before any
specification; they are in section (a).)

# Fable Analysis 33, read 1: Step 6's second measure read (9 December 2026)

**In short.**
1. **6a (a split record read by each member's own spells) is sound and can be built**, with one change: the
   stored key "the other team has a split out" asks the bare spells. Measured: with the bare spells it differs
   from today on none of 3,037 plays; with the widened helper on 393.
2. **6b (5a' on it) is not to be built yet.** It passes all 322 rows, and it tells one full collapse that did
   not happen (Crew v hdm 6:36, read against the replay data below), the same kind of false play that stopped
   5a' the first time. The cause is one clause, "five or more went home for it", and 5a' changes what that
   clause counts in both directions: of the hold's 17 plays it alone tells as a full collapse, 8 go and 1 comes.
3. **The two failing named tests each have a small mend, measured alone by me on all 82 games:**
   - *The chase (NwAy v hook 3:04):* R-1092's own second sentence. Moves plays in two games.
   - *The five pushes on cope's flagger:* a push is a split's part-run only if one of the pushers is on the
     split at that second. It brings back all six pushes 5a' lost, and tells ten more that today hides, every
     one a lone player at the flag stand 1,700 to 12,600 from the split he is listed on.
4. **hold v RACK 7:00 loses its "full collapse" under 6b by accident**, not by the clause being right (traced).
   His answer to the question already with him still decides that row.

**For Denning: nothing new tonight.** Three moments are kept for the round's marking (section f).

**Read whole:** `rebuild-step6b.md`, `named_6b.md`, `named_records_6b.txt`, `gone_new_d.md`; the five handovers
and reads named in `fa32-handover.md`; his words of 4, 7 and 8 December; WRONG-TURNS 32 to 59; `split_plays`,
`_split_on_carrier`, `_push_not_split`, `_over`, `_merged` and `_attempt` on the builder's 6b patch; R-365,
R-430, R-439, R-530, R-1092 to R-1094 in the register.
**Measured and traced by me** (`fa33-read-1/`; three copies of `r6-rebuild` 6349cf58 outside the repository:
the hold alone, the builder's `step6a2_measured.patch`, his `step6b_measured.patch`; `edit1.py` and `edit2.py`
are the switches I added): `split_plays` and `push_plays` of all 82 development games, each candidate alone;
the records and positions at Crew v hdm 6:28 to 8:20, hold v RACK 7:00, hold v Dz 1:20 to 4:28 and 15:16 to
15:48, push v True 11:36 to 12:24; every flagger push that moves, with where the pusher stood.
**Not read or run:** any score, self-check or `compare.py` (the builder's; none of my candidates is scored);
the numbers, flag and base-res plays; 6b's 118 new and 150 gone plays one by one (I read the 16 new lines that
tell a collapse, and the plays named here); the stored facts. My comparison counts a changed line as one gone
and one new, as Fable Analysis 32's did.

## (a) 6a alone: build it, with the stored key on the bare spells

Its moved plays, read:
- **push v True 11:46** (https://gvg.report/report/597fe160-569e-5180-ae19-0f1b1ce79e10#map, 11:36 to 12:10).
  The hold told "Hammer joins True's split at 11:46: 4 v 3 becomes 5 v 5". True's Hammer left that split at
  11:36 and from 11:44 to 11:52 stands at True's own front door, 83 to 430 from push's Ritualist and Dervish.
  He is not on a split in push's base. 6a tells instead "push down 1 v 5 at True's front door, from kills",
  which is the fight he is in. 6a is right.
- **hold v Dz 15:22 to 15:44** (https://gvg.report/report/efb56ec6-4ef7-57bd-a53b-cc0ba78e84a6#map): "hold's
  split, three against 4 defending" goes. The three stand on the half-way line among four of Dz, hold's 8 Monk
  between two spells. I do not call it either way; it is one 22-second play.

**The builder's question 1: the bare spells.** Today the key asks whether the other team's record is open at
that second. Asked through the helper it is open from 20 s before to 20 s after, which nobody asked for.
Measured against the hold alone, on the plays both hold: widened, 393 plays go from no to yes; bare, none
differ (under 6b: 421 and 27, the 27 being records 5a' made longer). **`own_split` asks `_on_rec(..., pad=0)`.**

## (b) 6b: one false collapse, and what makes it

**Crew v hdm 6:36 to 8:12** (https://gvg.report/report/26ba6a2d-768d-504d-ace8-19241884f21c#map, from 6:28;
`crew_v_hdm_636.txt`, `records_two_ways.txt`). 6b tells "hdm's split by the back door: one player (Ranger)
against 0 defending; ... the whole team turns on it". What happened: hdm's Ranger walks alone to Crew's back
door (there from 6:52). From 6:44 Crew's seven fall back from the stand to their own front door with hdm's
other seven following them in (7:08 to 7:32: seven of each at Crew's front door). Nobody of Crew is within
3,000 of the Ranger until Crew's 8 Monk comes to him at 8:12. Nobody turned on him. The hold alone tells no
collapse there.

Why: the hold has two records of the Ranger (6:46 to 7:02, ended "main team joined", two went home; 7:36 to
8:40). Under 5a' it is one record 6:46 to 8:40, and **seven of Crew are filed as "went home for it" between
6:46 and 7:02**. The clause has a guard ("his whole main team going home counts too, unless the split's main
team pushed it there"), and the guard reads hdm's main team as pushing only from 7:08, after Crew had gone.
Asking the clause of its stretch (Fable Analysis 32's item 5) would not mend this one: all seven fall inside
the stretch.

**The same clause, counted** (plays told "the whole team turns on it" with fewer than six defenders, which is
the went-home clause alone): the hold 17, 6b 10. Eight of the hold's go and this one comes. One that goes is
**hold v RACK 7:00**, traced: under 5a' RACK's Air Ele 3, Mesmer and Air Ele 1, who came home at 9:24 to 9:26,
are filed as defenders (on the split from 9:42 to 9:46) and so no longer as "went home"; two are left, the
clause needs five. So the row reads as Fable Analysis 32 recommended, for a reason that has nothing to do with
whether RACK collapsed. Three of the eight that go are among the seven Fable Analysis 32 counted as holding
within their stretch (Dz v Crew 3:56, xxx v ohno 24:54, 옷옷옷옷 v Team 6:16); I did not read them.

**So the went-home clause is the one thing between 6b and "built", and I do not specify its mend in this
read.** It is counted in the record (`_attempt`: who is a defender, who went home, the guard), not in
`split_plays`, and I have traced two records of it. What I ask of the builder is the table in section (e),
item 3; the mend is specified from that, and from his answer on hold v RACK 7:00.

**The other 15 new lines that tell a collapse** each sit on a play the hold told the same way a few seconds
apart, but two, not read: NwAy v Men d6ef0b00 22:16 to 22:32 ("5 players against 7 defending; the whole team
turns on it", where the hold told 5 v 5 inside one play to 22:38) and hold v BcS 14:12 to 14:26 (3 v 4, a
record that now starts at 13:02).

## (c) The chase under 5a': R-1092's second sentence

NwAy v hook 2:28 to 4:36 (https://gvg.report/report/dae60f33-00a0-5b98-ae10-69a8b5424269#map; the builder's
`rebuild-step6a/trace_nway_v_hook_chase_5ap.txt`): NwAy's four follow hook's three out over the field from
3:04; hook's Air Ele dies at 3:48; hook's two are back with their team from 3:58; **from 4:00 to 4:16 NwAy's
four stand at hook's back footmen and hit them** (the Dervish lands twelve hits on NPCs in the four seconds to
4:16; a footman dies at 4:19); they turn for home at 4:20. Under the hold the record ends at 3:46 and today's
test (in the field, no NPC taken, the whole record) calls it a chase. Under 5a' the record runs to 4:28, holds
the footman, and the whole of it is told a split from 3:04, against his mark.

His ruling, R-1092: the answer "stays the answer while the group it is chasing is in front of it, until that
group is dead or back with its team; **if it then stays on their ground and hits their NPCs or their base, it
is a split from that second**".

**The mend, as measured** (`edit1.py`, switch `c1`): today's test stays, word for word, and decides first. Where
it fails only because the record took an NPC, and no NPC was taken before the chased group was dead or back
with its team, nobody is on the split until that second, and the record is read from there as any other.
*(Added by me: "the chased group" is the players on that split at the chasers' crossing; "dead or back with
its team" is all dead, or all named, or merged by R-1094, whichever is first, exactly as the builder built it
for the first 6a's item 3. The record's place, "mostly in the field", stays asked of the whole record, as
today. Nothing is asked of what the chasers hit before that second beyond "no NPC".)*

Measured alone on 6b: 13 lines gone, 6 new, **two games**.
- **NwAy v hook:** nothing told from 3:04 to 3:58 (the named test holds); then "NwAy's split by the back door:
  4 players against 3 defending; it crosses at 3:04 and reaches their base, their footmen or a defender at
  4:00", 4:00 to 4:14, and three against four to 4:38. That is R-1092's split from that second.
- **hold v Dz 1:28 to 3:48** (https://gvg.report/report/efb56ec6-4ef7-57bd-a53b-cc0ba78e84a6#map, from 1:00;
  `hold_v_dz_128.txt`). hold's Ritualist walks out alone at 1:02; Dz's Dervish answers him at 1:16 and the two
  fight alone on hold's side of the field, 80 to 2,000 apart and 8,000 to 12,000 from everyone else, until the
  Ritualist is dead at about 3:50; the Dervish then goes on to hold's back footmen, kills one at 4:26 and an
  archer at 4:57. Today tells three plays "Dz's split: one player (Dervish) against 1 defending (Ritualist)"
  from 1:28, one of them "the whole team turns on it" (2:20, among the false collapses of Fable Analysis 32's
  item 5). With the mend: nothing until the Ritualist is dead, then "one player (Dervish) against 0 defending;
  it crosses at 1:28 and reaches their base ... at 4:12", 3:58 to 4:58. This moves with or without 5a' (8 and
  2 lines on 6a alone). Today's reading is a split from 1:28 only because the same record took NPCs three
  minutes later; had the Dervish gone home at 3:50 today's own test would call all of it a chase. No row of
  his is on it. It is R-1092's shape and I let it move; it is kept for him (section f).

Not moved by it: Men v hold 4:08 (the row that stopped the first item 3: NPCs die while the chased split is
still out, so no chase), NwAy v Men 506102ee 1:44 (Fable Analysis 32's worry). A second variant that tried to
limit the mend to records 5a' lengthened (`c2`) moved more, not less, and is dropped.

**The builder's question 2:** neither place as he put them. It is asked in `split_plays`, beside today's
`chased`, of the chased group's end, not of "today's end" (which a record under 5a' does not know) and not in
`_over`.

## (d) The pushes on a flagger: one of the pushers is on the split at that second

`_split_on_carrier` hides a push whenever a split record of that team is open and **lists** the pushers. I
traced every push that moves (`pushers_and_spells.txt`, `ten_pushes_where.txt`). Under 5a' OG's one record is
open for 24 minutes and lists the Ranger, who joins it at 14:52; his five pushes on cope's flagger from 2:44
to 10:00 are hidden, 292 to 728 seconds before he was ever on the split.

The same fault is in today's reading, smaller. NwAy v Men d6ef0b00: NwAy's Dervish was on the split for 22
seconds at 3:22; his pushes on Men's flagger at the stand at 8:14, 9:04 and 10:08, 8,900 to 11,000 from the
split, are hidden as "a split with a part-run". HC v cope 1:04: HC's **Hammer** pushes cope's flagger at the
stand, 2,456 from HC's Ranger (the split), a minute before he joins it. Fable Analysis 32's read 2 took this
line for the Ranger's split that he marked (f1-3d0f-3, 7); it is another player, and of 1:20 in that game he
said on 8 December: "the hammer's fight is a push team (of 1) vs 2".

Asking that **every** pusher be on the record at that second (the first 6a's item 7) goes too far the other
way: it also turns into pushes four plays where three of four pushers are on the split and the fourth is 26
to 100 seconds off it (Book v Crew 12:08, hdm v Men 0f1fd794 10:04, hdm v Men 368cb5d2 13:24 and 15:58).

**The mend, as measured** (`edit2.py`, switch `7c`): today's test, and one of the pushers is on that record at
the push's second (`_on_rec`, the helper as it is). R-430 and R-530 speak of "a split player on a defender who
carries his flag"; a player not on the split is not one. *(Added by me: "one of", so that a split which a
team mate joins for the flagger stays a split.)*

Measured alone on 6b, against the hold's pushes: **none gone; all six that 5a' lost are back** (OG v cope's
five, and NwAy v Men d6ef0b00 21:10, which the builder's count of five did not name); **ten new**, the same
ten on 6a alone:

| Push | Pusher, and the split he is listed on |
|---|---|
| Apes v BcS 1:46 | Necromancer at the stand; joins the split 442 s later; 10,900 from it |
| HC v cope 1:04 | Hammer at the stand; joins 64 s later; 2,456 from the Ranger |
| NwAy v Men d6ef0b00 8:14, 9:04, 10:08 | Dervish at the stand; left the split 270 to 384 s before; 8,900 to 11,000 |
| NwAy v hook 0:32 | Hammer at the stand; joins 40 s later; 1,740 from its nearest player |
| OG v cope 13:42 | Ranger at the stand, named in his main team; joins 70 s later; 8,500 |
| hdm v HC 4:56, 7:38 | Hammer B at the stand; left it 48 and 210 s before; 5,800 and 7,000 |
| push v True 16:40 | Monk 4 at the stand; joins 94 s later; 9,400 |

Every one is a player at the flag stand, off the split. I read positions, not the replay.

## (e) The next measurement, for builder 3

On 6349cf58, behind `GVG_MAIN_BUILD`, as before; each item with its own scratch switch so that it is scored
alone and then together. Nothing is committed but item 1.

1. **6a: build and commit it** (`step6a2_measured.patch`) with `own_split` on the bare spells (`pad=0`). The
   switch stays off. State in the hand-in that `own_split` is then unchanged on every play.
2. **On 6a with 5a', measure two items**, each alone and both together, laid in from `fa33-read-1/edit1.py`
   and `edit2.py` (the blocks behind `c1` and `7c`; the `c2`, `7a`, `7b` and `_kept5` lines are not wanted):
   the chase of section (c) and the push of section (d). Report as before: the score at the switch with every
   failing row; `jobs.selfcheck`; `compare.py` by kind with every gone and new play, against the hold and
   against 6b; the switch off byte for byte; `beside.py`; and the named tests: NwAy v hook, no split of NwAy's
   in 3:04 to 3:54 and a split from 4:00; OG v cope's five pushes and NwAy v Men d6ef0b00 21:10 told; the ten
   new pushes listed; hold v Dz 1:28 as it reads; f1-572c-20 (Men v hold 4:16) and f1-3d0f-3, 7, 8, 15 line
   for line as the hold's. **Stop** on any passing row failing; tune nothing.
3. **The went-home clause, a table and no change.** With Fable Analysis 32's instrument
   (`fa32-read-1/jobs_instrumented.diff`, `full.py`): every play told a full collapse by the went-home clause
   alone, under the hold and under 6b side by side, each with its link, the record's defenders with their
   arrivals, who went home and each one's own second (`went_back_at`), whether the split's main team was on
   the defenders' side of the field in those seconds, and any row of his on it with its mark. Crew v hdm 6:36
   and hold v RACK 7:00 first.
4. **Not wanted now:** items 2, 4, 5, 6 of the first 6a; a count of NPCs credited to a member between spells
   (`npc_ev`), unless a play in the lists shows one.

6b is called built only when item 3's clause is settled and I have read the gone and new plays against the
replay. Still unread by anybody: the thirteen games of `gone_new_5ap.md`, and the ten longest of each list.

## (f) For Denning

**No question tonight.** The three with him stand (Apes v cope and hdm v Men; hold v RACK 7:00). Note for the
co-ordinator on hold v RACK 7:00: under 6b the row he marked already reads "two players against 0 defending"
without "full collapse"; his answer (a) would confirm it, (b) would make it a named test of the clause's mend.

**Kept for the round's marking, each shown once the build tells it:**
- **hold v Dz 1:02 to 4:58** (link in c): a lone defender who follows a lone split player home and fights him
  alone in the field for two and a half minutes. By R-1092 he is the answer until the split player is dead,
  and a split from when he goes on to their footmen (3:58); today he is told a split from 1:28.
- **The ten pushes of section (d)**, as pushes on a flagger where today tells a split with a part-run.
- **Crew v hdm 6:36** (link in b): hdm's lone Ranger at Crew's back door while both teams' other seven are at
  Crew's front door; whether Crew "went home for it" at all.
- From the earlier handovers, still owed: Crew v hook 4:58, the far-player moments, the kill table both ways.

## Decided by Claude (his to overrule)

- 6a is built; its stored key "the other team has a split out" asks the bare spells.
- 6b is not built while the went-home clause can tell a collapse nobody made; its mend waits for the table
  and for his answer on hold v RACK 7:00.
- The chase is mended by R-1092's second sentence beside today's test, which stays and decides first. hold v
  Dz 1:28 moves with it and is kept for him.
- A push on a flagger is a split's part-run only if one of the pushers is on that split at that second. The
  ten pushes this tells are today's fault, the same root as R-439.
- No variant tied to "where today's record would have ended" is built: a record under 5a' does not know it.

**For WRONG-TURNS, one line (mine to report, Fable Analysis 32's):** "9 Dec 2026. A changed play judged from
its line alone (read 2: item 7's new push at HC v cope 1:04 taken for the Ranger's split he had marked).
Traced, the pusher is the Hammer, at the stand 2,456 from that split and a minute before he joins it, and his
own words of 8 December call him 'a push team (of 1)'. The rule: a gone or new play is read with who is in it
and where he stands before it is called for or against a mark." Also: read 2's own line (the ten-item
specification measured one item at a time) is not yet filed; it would be 60.

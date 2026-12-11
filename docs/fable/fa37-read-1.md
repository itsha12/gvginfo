# Fable Analysis 37, read 1: N2's moved plays and g2's, against positions (11 December 2026)

**The two answers.**
1. **The name's step N2 (r6-rebuild 226f463d): accepted.** In seven of the nine games it moves, what it now
   tells is what stands on the map, and his two answers (R-1112, R-1113) are met. In one game, push v True
   9:10 to 9:58, it tells a false play that the tip did not. That play is not N2's line at work: it is the
   name sitting on two players and then on one. It is carried as a named test, not mended here.
2. **g2's moved plays in the 17 unread games: accepted.** Five gains, four small faults of 12 to 20 s, one
   earlier finding against g2 withdrawn: the numbers play at BcS v hook 20:40 is right. Fable Analysis 35
   read the other game of the same name.

**Is the question right?** Yes for both reads. One thing it does not ask and should: what the two steps
leave behind is one fault, not several. Every play I could not call, and the one false play, sits at seconds
where a team is scattered and its main team's name is on one, two or three players. That is where the next
item should look first (section 3).

**For Denning: nothing.** No question. Nothing here is advice; these are readings of who stood where.

**Read whole:** the brief; `fa36-handover.md`; `fa36-read-4.md`, `fa36-read-3.md`; `fa35-handover.md`;
`fa35-read-3.md` sections a, b and its lists; `rebuild-step-n2.md` and `moved_n2_tip.md` (every gone and new
play; every changed play where a key a reader takes differs); `rebuild-step6f.md`; `moved_g2_tip.md` (every
gone and new play and every changed play whose words or call differ, in the 17 games); `docs/HANDOFF.md`;
WRONG-TURNS 62 to 71; WORKFLOW "Holding these rules"; his words of 4 to 11 December, whole.
**Run by me** (small, one game each; a copy of 226f463d outside the repository; outputs in `fa37-read-1/`):
Fable Analysis 35's `snap.py` (who stands with whom, by the reading, a star on those named in the main
team, the dead counted) at each window below; Fable Analysis 36's `nm.py` (the name, and the line of the
judgement that gave it) for five teams.
**Not read or run:** any replay's map by eye; any score or `compare.py`; the 130 changed plays of N2 and the
changed plays of g2 that differ only in records stored beside them or in `stretches`; hdm v 옷옷옷옷 c71fdca0
(records beside only); who carried Book's flag at ohno v Book 14:17 to 17:17 against the carry record;
g2 in 옷옷옷옷 v Team and push v True (Fable Analysis 35's, read); the `_numbers` item's own notes
(`fa29-read-12`), so section 3 says what to prepare, not how that item is built.
**A limit of `snap.py`:** its place label is taken from one player of a group and flickers; I used it only
for who is with whom and who is dead.

## 1. N2, game by game

| Game, link, from | What N2 tells | Positions | |
|---|---|---|---|
| Apes v cope, https://gvg.report/report/ce7e957d-b8a2-5c04-a7cf-b0e4f3fa5816#map, 6:20 | Apes's split of five by the back door, 5 v 4 from 6:42, 5 v 5 from 9:18; cope turns on it with eight from 9:06 | five of Apes on four of cope at cope's back door from 6:42 to 9:12; cope's Necromancer there at 9:20; six of cope on four of Apes at 9:36 | right, his (b) |
| same, 6:04 to 7:28 | "Apes is held in its own base or pit by cope's main team" (ended 7:00 at the tip) | cope's four are on Apes's three at Apes's front door and pit from 6:24 past 7:36 | right; it ends at 7:28 because cope's name then goes to its four at home, and the same four are told on as cope's push team to 9:28 |
| same, 5:44 | Apes's call, a player down: "retreat to the pit" (was "go out by the back door") | six of Apes in their pit at 6:06 to 6:12; the five leave by the back from 6:18, told as the split | right |
| same, 9:30 to 11:20 | cope up 6 v 4, then 6 v 3, 7 v 3, 5 v 3, 5 v 2 | 6 v 4 at 9:36; three of Apes chased home by seven at 10:08 to 10:40; 5 v 2 at 10:56 | the counts are right. Apes's call "push in" is **not called**: the three in that fight ran home; the name is on Apes's Warrior alone from 10:08 |
| hdm v Men, https://gvg.report/report/368cb5d2-f517-5137-ae27-0607789747a8#map, 12:08 | the split crosses at 12:16 and reaches the base at 12:28; hdm's call with 7 v 5 is "stay", not "split" | all seven of hdm together at 12:12; the four apart at 12:16, at Men's back door at 12:28 | right |
| same, 26:00 | one split to 27:44; "Mesmer joins at 26:10: 4 v 4 becomes 5 v 3" | the Mesmer sets off at 26:14 and stands with the four at 26:38; Men defend with three from 26:20, four from 26:50 | right, his (a). The join is told from when he sets off, 28 s before he is there |
| same, 27:36 to 28:00 | new: "Men is held in its own base or pit by hdm's main team" | hdm's last five are in Men's pit with four of Men; two of hdm die by 27:50 and all by 28:02 | **wrong, 24 s, and not N2's.** The line is "together: all but two of the living in one part" (`nm_hm.txt`); the same play is in N1. It is the game's last half minute |
| ohno v Book, https://gvg.report/report/9eb315c2-bb0f-54aa-ae59-20db911cdbed#map, 14:30 | Book's split one play 14:34 to 18:08; no "ohno pushes Book's flagger with its main team"; ohno's four told as a split by the front door 16:10 to 16:46; Book's boost play "the rest fall to footmen" | Book's four or five at ohno's back door throughout; ohno's four on Book's three at Book's front footmen 15:56 to 16:28: a fight of four on three, not a push on a lone flagger | right. Lost: ohno's Monk 4 joining the defence at 15:44 (there 15:48 to 15:56, 16 s) |
| hdm v HC, https://gvg.report/report/28447c4a-7cc6-5db5-ac7c-aa2bcc23c62c#map, 21:52 | "8 Monk, Hammer A, Stand Mes join hdm's split at 22:00: 2 v 1 becomes 5 v 4"; the Mes/A leaves at 22:16: 4 v 4 | 3 v 2 at 21:56, 5 v 2 at 22:04, 5 v 4 at 22:08 to 22:12, 4 v 4 at 22:16; hdm's other three in their own pit under three of HC | right, and the shape of his answer (five round the back, three at home). The tip told 3 v 3 and 1 v 1 |
| ohno v One, https://gvg.report/report/c553716d-a00b-5bff-ac49-6bfc480c5ca9#map, 24:40 | One's split one play 24:42 to 27:20 | One's four in ohno's pit from 25:26 to 27:16 without a break; the Monk 4 with them 26:40 to 27:00 | right. The tip cut it at 27:02 |
| NwAy v Men, https://gvg.report/report/506102ee-ef94-5ecf-a485-c1c836193322#map, 9:34 | one numbers play 9:34 to 11:42 | three of NwAy under four of Men at NwAy's front door from 10:14 to 11:26 | right. The tip cut it in two at 10:34 |
| Men v NwAy, https://gvg.report/report/b5760ac4-e21a-54d0-a6ea-d6b5bb0d0e5d#map, 6:50 | new: "NwAy is held in its own base or pit by Men's main team", 7:04 to 7:40 | NwAy's three in their pit under four of Men from 6:50 to 7:50; NwAy's other five went out by the back (`nm_mn.txt`) | right, and again his shape |
| Men v hold, https://gvg.report/report/572c2f95-b108-5dea-a98d-e7f39ae64514#map, 9:36 | hold's boost play: "the rest push up" (was "retreat to the pit") | hold's Mesmer and Water Ele: front door, the pit at 9:56, the stand by 10:08 | **not called**: hold's name is on two players, then three |
| push v True, https://gvg.report/report/597fe160-569e-5180-ae19-0f1b1ce79e10#map, 9:08 | new: "push's split by the back door: three players (Air Ele, Mesmer, 8 Monk) against 1 defending", 9:22 to 9:46; then "one player (Air Ele) against 5 defending; Mesmer, Fire Ele, 7 Monk collapse from the main fight", 9:44 to 9:58 | five of push chase True's split out of their own back door to True's back door (9:08 to 9:24); four come back, the Mesmer stays there alone to 9:40; at 9:48 to 9:52 push's 7 Monk, Air Ele and Prot stand at True's front door against five | **the first has the wrong size (five went, then one stayed); the second is false**: three of push, not one, and at the front door |

**Why push v True goes wrong** (`nm_pt.txt`). At 9:10 the line "the front lane: one part on it, the others
round the back" gives push's name to its 7 Monk and Ritualist. At the tip the guide's second half handed
it back to the five every few readings; N2 stops that, as it should for a split of five. But these five
are not a split: they were the main team at home (named so from 8:38, "a larger part at home"), stepped out
of their back door after True's split and were back inside forty seconds. With them refused, the name goes
to two players, at 9:34 to the Ritualist alone, at 9:48 to three. So N2 is right about the shape his
answers describe and exposes, in one game, the older fault under it.

**The guards and the score:** as the builder reports; I did not run them again.

## 2. g2's moved plays in the 17 games

| Game, link, from | The tip | With g2 | Positions | |
|---|---|---|---|---|
| BcS v hook, https://gvg.report/report/9d84b1e6-6aef-5d0c-a417-fb87875add27#map, 20:36 | not told | numbers: "BcS down 3 v 4, the greater stand area; then 7 v 8 from 20:56" | nobody dead on either side; three of BcS on four of hook at the stand to 20:48; seven on eight there from 20:52, BcS's Mesmer away | **right.** Fable Analysis 35's "three dead throughout" was read from the other BcS v hook (25a90723: its `snap_bh*.txt` are all that game). The named test "no numbers play counts more of BcS than are alive" is withdrawn |
| Men v hold, https://gvg.report/report/febccb6c-2397-5d46-abe2-e1c3bcfbeaef#map, 5:36 | numbers "then 6 v 3 from 5:44" | "then 7 v 6 from 5:54" | 8 v 6 at 5:40, 7 v 6 from 5:48 | gain |
| ohno v Book, https://gvg.report/report/9eb315c2-bb0f-54aa-ae59-20db911cdbed#map, 20:44 | "ohno's split by the front door: 4 against 5", 20:56 to 21:10; a full collapse on one player lasting 4 s | both gone; "Air Ele joins the defence at 20:52: 4 v 4" | all sixteen together from 20:56 | gain; the join line is 4 s early and runs on into the eight on eight |
| Crew v cope, https://gvg.report/report/cd870ad3-52e8-5de9-a73a-897015fab0dc#map, 17:16 | numbers "cope up 4 v 1, Crew's pit; then 7 v 4" | numbers "7 v 4 from 17:38; then 7 v 5"; new "cope's split: three players (AoB Derv, Stand Mes, 7 Monk) against 4 defending", 17:22 to 17:42 | cope's three, the ones named as its main team, in Crew's pit on three of Crew; cope's other four join by 17:24 to 17:28; 7 v 4 at 17:48 | the numbers play is a gain; **the split of three is wrong, 20 s** |
| hold v RACK, https://gvg.report/report/d492aa6c-a12b-5bce-a5ec-9ada965676f0#map, 9:26 | split told from 10:04 | new "three players against 2 defending", 9:34 to 9:56; "three against 4 defending; Air Ele 1, Prot collapse", 9:54 to 10:08; the long play from 10:06 | three of hold on two of RACK at RACK's back door 9:30 to 9:38; six of hold and all eight of RACK there 9:42 to 9:58; hold's three alone again at 10:02 | the first play is a gain for its first eight seconds and runs 14 s into the six on eight; the second counts four where eight stand. **Small fault.** His three rows there hold |
| xxx v Men, https://gvg.report/report/b31ffe18-07a9-589f-a516-8862f80ab668#map, 0:48 | "4 v 2 from 0:56, 4 v 4 from 1:08" | "4 players (… AoB Derv) … 4 v 1 from 0:38, 4 v 3 from 1:06" | 4 v 2 from 0:56 to 1:04; all eight of xxx on Men's four from 1:08 | the fourth player is right; **xxx's Monk 4 at 0:56 is lost, 10 s** |
| Team v hook, https://gvg.report/report/90810e04-6855-5045-a7f4-d32f47815ade#map, 25:54 | not told | numbers "Team up 4 v 2, hook's base, from a runner away", 25:58 to 26:10 | hook's eight are all dead to 25:58 and all stand at their base from then; Team has four there, five at 26:02, seven at 26:08 | **wrong, 12 s**: Team is not a player up on a team that has just resed whole |
| BcS v hook, https://gvg.report/report/25a90723-16b6-533d-a15d-570d9901c8a7#map, 4:32 | "against 5 defending; four collapse from the main fight" | "4 v 4 from 4:32", hook's four "join" | Fable Analysis 35: four against five, 4:32 to 4:40 | the known loss, 12 s; carried |
| hold v BcS 480337e8, 13:26; QenK v Fun 7ff01864, 9:40; HC v cope 3d0f3fc5, 5:40 | | a start moved 2 s; "4 v 3" for "5 v 3"; a step moved 2 s | QenK v Fun: four on three at Fun's back door at 9:36, seven on four in the pit from 9:40 | no matter either way |
| Men v hold 572c2f95, 10:40 to 12:05 | | | | **held back**: hold's and Men's names are on two or three players. It is the `_numbers` item's named test |
| hdm v Men 0f1fd794, RACK v chic, NwAy v Men 862d6629, True v One, hdm v 옷옷옷옷 | | no word, call or count differs | | not read |

Not g2's, seen on the way: hold v BcS 13:44 to 14:14 is told "two players against 1 defending" with and
without g2 while all eight of hold stand together at BcS's front door (Fable Analysis 35's positions); and
at BcS v hook 9d84b1e6 the split play "5 players against 4 defending" runs to 21:14 with and without g2,
twenty seconds after those players are back at the stand.

## 3. What comes next of round 7

1. **Documents, an Opus builder, now.** ENGINE_NOTES 11 and 13: N2 and g2 accepted, with the tests carried
   (below). ENGINE_NOTES 13: BcS v hook 9d84b1e6 20:40 is closed, the play is right, and the entry says
   which game. ENGINE_NOTES 21's T7 entry brought up to 92f9c7b8 (already on HANDOFF's list).
2. **The `_numbers` item with candidate S2: one measured hand-in from an Opus builder, then one Fable
   wake.** S2 was measured on 5fa66e27; it is laid again as a scratch switch on 226f463d
   (`fa36-read-4/scratch_switches.txt`), not committed. The hand-in holds: the score at the switch and the
   self-check; every gone, new and changed play against 226f463d with the switch on; and, so that the read
   is one wake, `snap.py` printed over each moved play's window in push v True, 옷옷옷옷 v Team, NwAy v Men,
   Men v hold and HC v cope, with `nm.py` for both teams wherever a name is on three players or fewer.
   HC v cope first: it is full of his rows. Stop on a passing row failing.
   **Beside it, a count, same builder:** in all 82 games with 226f463d and the switch on, the seconds in
   which a team with six or more alive has its name on one, two or three players, by the line that gave
   the name, with the plays told in those seconds. push v True 9:10 to 9:58 is its first named test. No
   mend is named before that count is read (R-465).
3. **The trial** after that read, with S2 in or left out as the read finds. If S2 is not clearly right it
   is left for a later round and the checkpoint goes without it; Men v hold 10:40's open check stays open.
4. **No Fable builder is needed** for any part of this.
5. The HC v Men commentary: untouched by me; nothing above comes from that match.

**Tests carried, none mended:** push v True 9:22 to 9:58 (no split of three, no lone Air Ele collapsed on);
hdm v Men 27:36 (Men is not held in its base by a team that is being wiped); Apes v cope 9:30, Apes's call;
Men v hold 9:36, hold's boost play; ohno v Book 15:44, the Monk 4's join; Crew v cope 17:22 (no split of
cope's three); Team v hook 25:58 (no numbers play on a team just resed); hold v RACK 9:42 to 9:58 (six on
eight at RACK's back door); xxx v Men 0:56; BcS v hook 25a90723 4:32; the stale split plays at hold v BcS
13:44 and BcS v hook 9d84b1e6 20:56. With Fable Analysis 35's list, less the one withdrawn.

## Decided by Claude (his to overrule)

- N2 is accepted with push v True carried, not held for it: the false play there comes from the name on two
  players, which N2 did not make and the tip only hid.
- g2's moved plays are accepted; its four small faults are carried as tests.
- The named test at BcS v hook 20:40 is withdrawn.
- S2 is measured again on the base with N2 before anybody reads it, and is read once.

**For WRONG-TURNS, one line (the project's, found by this read):** "11 Dec 2026. A numbers play at BcS v hook
20:40 was called wrong in a read, a handover and ENGINE_NOTES 13 ('three of BcS dead throughout') from
positions printed for the other game of the same name (25a90723; the play is in 9d84b1e6, where nobody is
dead). Builder 5 could not confirm it and it stayed 'open'. The rule: a moment is checked by its report id,
never by the teams' names, and the id is printed on the same line as the finding."

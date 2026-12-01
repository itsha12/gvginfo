# Engine notes, section 44 (Execution, the build): The words of the readability tests of 2026-11-29, the Execution view's rows, and the usual rank with the digest, round 1 (R-860 to R-906)

- **His two reading changes (2026-11-29; R-860 to R-862; `bundle-4` 54c56b5; the development set only, his next trial is its full run).**
  **Deep Wound left, listed only where it saves** (R-860, amending R-823; `death_rulings`): on a death a monk's missed removal is kept only where
  `removal_saves` says that removal, with what its skill heals, would have saved him; each removal alone, as the prots and heals are (R-812); one
  whose result is not told (the sum does not balance, or its prot is not read) stays and says so; what goes is kept in the death's `short`. The
  kill attempts' own records and checks (`missed`, section H) and the line on a spike he survived are untouched.
  **A removal that is a prot** (his words: "the heal/prot/divine favour that would have come with the particular removal skill"): Life Sheath has a
  rule in `forensics.PROT_RULES` and was read by its average heal alone. `prot_would(dw_off=True)` walks the sum with the prot on and the Deep
  Wound off as it lands (his health and maximum rise by what it took; its caster's Divine Favor counted with the cast, whether or not the prot
  heals); `removal_saves` uses it for any removal with a prot rule and keeps `stopped` beside `healed`. Life Sheath is 48 of the set's 213 removals.
  **The spike thrown at 300** (R-861, amending R-837; `THROWN_DMG`; a kill attempt stays `SPIKE_DMG` landed). Taken in the order of time, as it
  was, the lower line made a spike's lead-in its start: 368 of the set's 1,196 spikes began a middle 1.3 s early and lost the skills past their 3 s
  (360 then read under 400). So a spike thrown is read at its heaviest 3 s: of every skill or attack from which 300 or more is aimed at him inside
  3 s the heaviest is taken first, and no other inside `THROWN_GAP_S` of one taken. All 1,196 are still found (317 at the heavier start, a middle
  1.2 s later and 48 heavier).
  **Run** (82 matches, against 42400c7): 6,933 plays and the moments identical (`compare.py`: no play changed, so the plays digest does not move);
  323 Classic rows pass; beside the plays only `thrown`, the plays' `thrown` places in `execution`, and `deaths` (24 matches) differ. Thrown:
  1,196 to 2,825 (1,633 of them under 400: 13.8% killed, 43% landed as a kill attempt); killed 27.3% to 19.7%; landed as a kill attempt 73% to
  56%; into Aegis 64 to 168, spells stopped on it 54 to 105. Section J on the set: Aegis coming during a spike 155 at 3.2% killed against 22.2%
  with neither (-19.1, 10/10; against targets still alive -14.8, 10/10); a block at its start 480, -6.5, 9/10: all pass as at 400. Deaths: of 213
  removals on 160 deaths 149 save, 60 are not told and stay, 5 go, and 2 deaths lose their line: the removals gone
  are Draw Conditions 3, Purge Conditions 1, Purge Signet 1; one Life Sheath moves from not enough to saves (BcS v hook 25:03, hook's 7 Monk:
  "stopped 95 damage and healed for 130"). Main's three marked games: one row's words change (RACK v hdm 6:15, the Mesmer: Life Sheath "stopped 51
  damage and healed for 89" where it said "healed for 50"); no line goes.
- The death's words after the third trial's readability test (2026-11-29, afternoon; no record moves). **One count of faults** (R-883): the head is made
  from the death's own lines once they are written (`execution.FAULT_LINES`, `fault_lines`, `_head_faults`: the same table as the exporter's `MISSED_WORDS`,
  a new kind of fault line goes into both), in the order the lines stand, and `review.py execution` counts the same lines (`faults`, `with_faults`). Men v
  Crew: the 7 Monk at 0:42 4 to 6 ("Missed: shield set, trigger fault, prots, heals, interrupts."), the AoB Derv at 24:00 "Nothing missed." to "Missed: shield
  set.", deaths with a fault 10 to 11, as the report has them; Men v NwAy 11 to 15; RACK v hdm 8. The record's own `faults` list and every report on it
  (`cases.py execution`, `attempts`) are untouched. **Whose player**: on a death's row a trigger is said with the other team's name (`say_trigger(foe=)`:
  "into Crew's Mesmer's Shame"), the dying team's own by role alone as before; the dying player's own interrupt is "himself". **Energy**: "sufficient energy
  (56)" where the model's least and most are one, "(between 30 and 51)" where not. **The sum**: the second it starts at ("265 health of 540 at 0:40": the last
  reading before the first hit, which lies before the time the head gives on a death with no spike), and what is left over is "taken in the order they
  landed" (the walk caps a heal at his maximum and floors his health at nought, so it is not start + healed - landed: Men v Crew 27:20, 12 against "49 less").
  NOT done, a reading and not words: a line saying why Deep Wound left on him is no fault where no removal was a chance (Men v Crew 2:04): the death's record
  does not hold the reason (`deep_wound` has `on`, `at`, `carried`, `missing`), so the row cannot say it (R-460); it wants `F.chances`' reason kept.
  (Built in round 1: this section's last item.)

- **The Execution view's rows after the second trial** (2026-11-29, the readability test again; `bundle-4` b20a65c; `tools/golden/review.py execution` and
  the words of `execution.py`; no record moves). (a) A situation's `context` took its damage from the first play's record, which holds what the players of
  that play did: a flag play's are its runners (Men v Crew's opening, 0:00 to 3:13: "Men 82, Crew 17" was two of Men and one of Crew; over the whole field
  Crew did 10,697 on Men and Men 8,543 on Crew in hits). It is now read from the replay over the situation's own seconds, every player of a team on every
  player of the other (`Exec.side`; "did 95 damage a living player of its own every 10 s": Men's is the higher a living player, with degen and three of
  them dead part of the time). (b) Its kills are counted by the death: two spikes on one player who then dies were both `killed` ("4 of its 15 spikes" over
  three deaths; 7 of the 948 attempts `killed` on the development set are such a second spike, in 7 of 82 matches: the attempts record and the reports are
  left as they are, a fix would move no play and under 1% of the kills). (c) A death's `faults` is the number of its lines that are missed chances
  ("Missed ...", "Late ..."), not the record's count, which holds one for every interrupt skill of every player. (d) A burst on a hurt player says "more
  than the N health he had" where it was more (`_of_health`; nine of the 44 rows). None of his 37 marked rows reads differently for it (34 already did).
- The words of the readability test of 2026-11-29, evening (`bundle-4` fd84362; no reading moved): (a) "Enemy good play" names the other team's player
  with his team, as the trigger line does (1,258 of 8,913 deaths carry the line). (b) The sum's leftover is said as what the replay did not record, so
  that the line adds up by plain arithmetic (`execution._unseen`): where the walk ends above his health at the end, that much of the damage he took;
  where damage landed on health the record did not give him and he lived through it, that much of the health he got back; a death whose walk ends at
  nought says nothing (the last hit's excess is overkill). Men v Crew 27:20: "the replay did not record 37 of the health he got back ... and 49 of the
  damage he took" (209 + 518 + 37 - 715 - 49 = 0). What Deep Wound gave back inside the sum is now said ("63 given back as Deep Wound ended"): it was in
  the walk and not on the line. 2,900 of the 8,913 sums say something not recorded; every one adds up within 2. (c) "too fast" on a monk's own line gives
  its seconds ("the damage landed over 0.5 s; his fastest save needed 0.95 s to see the hit and cast"); "over 0.0 s" is "at once". (d) The rows'
  context reads "per living player of its own, per 10 s". (e) The rows' `about` says: Deep Wound in the sum (R-885, his word: it gives back up to 100
  as it ends), the role labels, the order of the sum, that situations overlap, that a resurrection is not said, what "blocking nothing" under Success is.
  Not built, because the record does not hold it (a record change, for a bundled change): who began a cast under "Attempted, failed"; a line for a
  player brought back by a resurrection skill. Left as it is, his wording: a prot that "blocked nothing" under "Success". Checked as the cards (section
  22, its last item); the three games' rows on main: 44 rows, the same deaths and fault counts, 23 with new words.
- The words of the readability test of 2026-11-29, night (`bundle-4` 6de1048; no reading moved). (a) **Overkill is said.** The last damage of a death is
  counted whole in what landed, so a Sum whose parts are all in the record came to less than nought and said nothing of it (Men v Crew 0:42: 265 + 132
  - 412 = -15; twelve of that game's fourteen): "; the last damage went 15 past nought (overkill)" (`execution._overkill`, only where the walk ends at
  nought). (b) **Why a save is not told, in the line's own terms.** "The sum does not balance" stood beside a Sum that does (27:20). `saves` leaves
  `lives` untold for one of two reasons and the line now says which (`death_lines`, `why_not`): the walk ends more than WOULD_BALANCE above nought ("the
  replay did not record 89 of the damage he took", the Sum's own figure), or it reaches nought well before the death ("by the replay's record he was
  at nought before the second he died"), and the Sum beside the second then says "these parts come to 35 under nought and reach it before the second
  he died: the replay missed health he still had" in place of overkill. The record holds no flag for the second: it is told from the first being
  absent, which agrees with the record on the development set (every death with more than 60 unrecorded damage is untold but 2 of 59). (c) A burst on
  a hurt player is set "against the 186 health he had as it began", with no "more than" (2:04: 131 was healed inside it). (d) "Crew's Mesmer's Shadow
  Shroud was on him". (e) "Attempted, failed: a Blessed Light begun 0.5 s after ..." (no caster in the record: the `about` says so). (f) On a death with
  no spike "its start" is "the start of the damage", and the head's damage is "in those 3.9 s" (the Sum starts earlier and can hold more: the `about`).
  (g) The `about` and the guide: a death is put under a situation by its second, whether or not the player took part in its play (26:48, the Prot under
  the split). Checked, no fault: "keeps 4" at 27:11 counts the Prot, dead at 26:48 and alive again from 26:54. His word: "blocking nothing" stays under
  Success (R-888). Checked on the development set: the plays file the same byte for byte; 323 Classic rows; all 1,511 deaths through the new words,
  every one of 1,431 sums adding up within 2 (804 say overkill, 167 that the parts reach nought early, 450 something not recorded); the three games'
  rows on main: 44 rows, the same deaths, situations and fault counts, 39 with new words. Then the full read (section 22, its last item but one): all
  8,913 deaths through the new words, every head agreeing with its lines, every one of 8,294 sums adding up within 2 (4,622 say overkill, 1,083 that
  the parts reach nought early, 2,526 something not recorded); the three games' rows from it the same as from the development set. The report files
  were not made again: no play differs and no report's code changed.
- The words of Opus's late readability test of 2026-11-29, the sixth pass, at his word (R-891; `bundle-4` 13e7c21; no reading moved). (a) **Where the
  parts in the record leave him.** A Sum with parts the replay did not record carries no overkill, so its "saved" and "not enough" had no figure to be
  checked against (RACK v hdm 5:20, 6:15, 7:07). `saves`, `prot_would` and `interrupt_saves` walk the sum without stopping at nought and count a save
  against where that walk ends: under nought, a save had to make up more than that; at or above it (as far as WOULD_BALANCE: what killed him is not
  all in the record), it has to leave him with more at the end; and either way keep him above nought from the second it lands. The Sum says which,
  only on a death with a verdict told (`death_lines`, its last step): "On the parts it did record he ends 17 under nought: a save had to make up
  more than 17, and keep him above nought from the second it lands." (6:15, where Shielding Hands' 17 is not enough and 34 saves), "... ends 20
  above nought, so what killed him is not all in the record: a save is counted where it leaves him with more than that at the end, and above nought
  from the second it lands." (5:20), and within UNSEEN_SLACK of nought "at nought with nothing to spare". The first wording tried ("whatever is
  stopped, or healed while he had health missing, is counted as a save") was wrong on five deaths of the full set: a walk can go under nought in
  its last third of a second and come back (hook's Warrior, d93289f2 9:43: 17 stopped is not enough beside "9 above nought"), and a prot's gain
  can be lost to a later heal that no longer fits (Apes's 8 Monk, ce2082b0 16:36). (b) **A line's reason
  names what its Sum names** (Men v Crew 27:20): where the Sum names health the replay did not record and no overkill, "the replay did not record 37
  of the health he got back, so by the replay's record he was at nought before the second he died". (c) **The damage not recorded is said so that the
  line adds up** (`_unseen_parts`): from the parts as they are said, where the walk's own figure lies within UNSEEN_SLACK of them (Men v NwAy 12:06:
  42, not 41); where that is nought nothing is said. What is set against WOULD_BALANCE stays the walk's own figure (`raw`), and a walk that ends at 60
  when rounded is given the damage reason: BcS's 7 Monk (2c764dac, 11:16) said "at nought before the second he died" beside a Sum of 60 not
  recorded, a fault of the words found here. And a Sum whose walk stood at nought, not under it, before the death said nothing of it beside the
  lines' "at nought before the second he died" (Fun's 8 Monk, 94d74d87 7:28): it says "By these parts he is at nought before the second he died:
  the replay missed health he still had." (4 Sums of the full set). The rows' `about` and the Game review's guide say (a). Development set against 6de1048: the plays file
  byte for byte, 323 Classic rows; of its 1,511 deaths 281 change in words: 212 Sums say where the parts leave him (181 above nought, 15 at it, 16
  under), 83 say the damage not recorded a point or two differently, 34 lines follow their Sum's figure, 30 name the health not recorded, 2 are the
  line above; every one of the 711 "not told" reasons agrees with its Sum. The plays and the Classic rows were checked again on the last wording.
  Every death of all 524 matches read, through the new words in the chat (no plays file made): 8,913 deaths, no error; 1,303 Sums say where the
  parts leave him (1,127 above nought, 92 at it, 84 under); every one of the 4,939 "not told" reasons agrees with its Sum; 8,276 Sums add up
  exactly and 8 are a point out with nothing said (rounding). The exporter's table of line kinds is untouched: no new kind of line.
  **Found, a reading, not changed (for family 4's bundled change, R-889):** a missed heal is judged at the monk's first chance only (`saves`: later
  starts are tried only where the first one saves). Where the player had no health missing at that second the heal takes nothing and the line reads
  "not enough on its own", though a later cast would have saved him: hook's Ranger (9d84b1e6, 21:07), Signet of Rejuvenation's 63 beside a Patient
  Spirit that saves "if cast within 10.7 s". How many such lines there are is not counted.

- **The usual rank moves when the list of matches is brought up to date (found 2026-11-30, at the merge of the faster runs; not fixed: a reading change,
  on round 1's list at his word, R-906, with the digest's third hash; fixed on `round1-reading`: the next item).** `execution.usual_rank` (R-785: the rank read for a prot where gvg.report has none for its caster, a third of the monks) is the
  middle rank among the players who carry the skill in every match LISTED from September on (`data/matches/`), not in the matches counted. "Update
  matches" added 208 results that day and three prots moved by one: Guardian 12 to 13, Shield Guardian 13 to 14, Reversal of Fortune 12 to 13. On the
  development set, main as merged against the run before: plays and moments the same in all 82 matches; in 56 of them the records of attempts, pressure
  and deaths differ in 1,797 values, the rank itself 1,375 times and what the prot would have healed, stopped or left him with 422 times, none by 10
  health or more, no word and no verdict. So a death's line that says "at the usual rank" will read one rank higher at the next full run, with no
  Train batch between (against R-901's sense: nothing moves between checkpoints). The fix to put on round 1's list: the usual rank over the matches
  taken in (`common.taken_in`), so that it moves only when a batch is added. With it: `tools/golden/digest.py` hashes a match's plays and moments only,
  so this movement passes the digest gate unseen; the digest is to hold a third hash, of the match's attempt, pressure and death records, made at
  round 1's "new readings" trial, which makes the digest again anyway.
- **Round 1's Reading list on a death's record, the usual rank and the digest (2026-11-30, afternoon; `round1-reading`; R-903, R-906; the development set
  only, its full read is round 1's "new readings" trial).** Each item was a fault found and held; none is a new rule.
  **The usual rank over the matches that count** (R-906a; `execution.usual_rank`): the middle rank among those who carry the skill in
  `common.replay_ids()` (taken in by a Train batch, from the line on, no henchman game), where it was every match listed from September on. It now moves
  only when a batch is added. Against the listed matches of today: Guardian 13 to 12, Reversal of Fortune 13 to 12, Protective Spirit and Shield Guardian
  as they were (13, 14). A thin skill rests on few players and reads oddly (Pensive Guardian: five carriers counted, three of them a Mo/A at rank 2, so
  2 where the listed matches gave 12; Weapon of Shadow: nobody, so not read and said, R-460): left as measured, no floor added (R-465).
  **Who began a cast under "Attempted, failed"**: a kill attempt keeps `prots_by` and `heals_by` beside `prots_cast` and `heals_cast` (their three items
  are read elsewhere and are left), `Forensics.begun` a fifth item, and a death's `begun` holds the caster: "7 Monk began a Signet of Rejuvenation 0.7 s
  after the first big hit (cancelled)", the dying player's own "himself". 561 casts on 437 of the set's 1,511 deaths, 369 lines.
  **Brought back by a resurrection skill** (`execution.raised`, a death's `raised`: by, skill, at, after): the replays record no resurrection, so it is
  the first sample that finds him alive after one that finds him dead, with a team mate's finished cast on him of a skill tagged as one that resurrects
  ending up to RAISED_LAG_S (2 s; 0 to 1.2 s on the set) before it. 402 of the set's deaths (Death Pact Signet 177, Flesh of My Flesh 150, Resurrection
  Signet 52, Resurrect 15, Signet of Return 8; the middle one 9 s after the death). Said as "Context: he was brought back 11.3 s later, at 2:36, by
  Mesmer's Death Pact Signet." (not on a pact kill's one line, nor where nothing landed).
  **The walk of the sum on the record** (a death's `walk`: `ends`, `early`, `over`): what `saves`, `prot_would` and `interrupt_saves` walk, kept, so that
  "whether that would have saved him is not told" gives its reason from the record and not from the other reason being absent. 1,484 deaths hold it: 261
  reach nought well before the death, 152 end more than WOULD_BALANCE above it, none both. Nine deaths change their reason, on 17 lines: on 14, where the floored
  walk of the Sum ends over 60 and the walk that is judged does not, the line now says he was at nought before he died (cope v hold, cope's 8 Monk,
  13:35); on 3, where his health is not in the replay, it says that (they said "at nought before the second he died"). `NOT_TOLD` is the wording for a save not told
  on a walk that balances: none on the set, counted at every check.
  **Deep Wound left on him and no removal missed** (`Forensics.chances(why=True)`, an attempt's `dw_why`, a death's `dw_left`): `chances` gives a row to
  every monk it gave none, with why (`none`: not carried, cast, dead, out of reach, not ready), asked for here alone; the `missed` rows are what they
  were. Deep Wound was still on him at 625 of the set's deaths; 158 list a missed removal; the other 467 now say why none was: "No fault: Deep Wound
  stayed on him until death: 8 Monk had no moment to cast Blessed Light (on recharge, or his hands full); Prot and 7 Monk carry no condition removal."
  The reasons, a monk each: out of reach 451, too fast 287, dead 166, nothing carried 140, a removal he did cast 115, not ready 96, his hands full 40,
  out of energy 6, barred 4, disabled 4, busy 1, under pressure 1; a removal that was a chance and would not have saved him 3 (`short`, R-860).
  **A missed heal at later starts** (`saves`): where a heal at the monk's first chance does not save him, the later starts on the grid are tried and
  the first that does is kept (`first`), with the latest (`by`) as before: "saved him if cast between 1.0 s and 10.0 s after the start of the damage (at
  0.2 s, his first chance, it was not enough)" (hook's Ranger, 9d84b1e6 21:07, the example it was found on). A prot is not tried later: begun later it
  only stops less. Seven skills on seven of the set's 436 missed heals; six go from "not enough" to saves, and one death gains a fault line (Crew's 7
  Monk, 26ba6a2d 8:13: his own Healing Burst; its head now names heals).
  **The digest's third hash** (R-906b; `tools/golden/digest.py`): `execution_hash`, of a match's kill attempts, pressure attempts and deaths, beside
  the plays' and the moments'. Against a digest made before it the matches are counted as not compared and fail nothing; main's digest is made again
  at round 1's trial. Checked: the "before" read of the set agrees with main's digest on every play (the chat's reading is the Train batch's).
  **Run** (82 matches, against main 4af4af9): 6,933 plays, none gone or new; 323 Classic rows; of the approved truths 13 hold, none fails, 1 is not
  clear and 1 has too few (the set is small); every gate and report of `families.sh` ran, and a second read of the set gave the same death lines.
  Against main's digest the plays differ in all 82 matches, as they must: `followed` is on every play that holds an `after`. Beside the flag tally's figures (section 22, last item
  but one) and `followed` (section 22, last item) no play differs. `attempts` differ in `prots_by`, `heals_by`, `dw_why` and the rank of Guardian and
  Reversal of Fortune with what they would have stopped, healed and left; `pressure` in `dw_why` and the same ranks; `deaths` in `walk`, `dw_left`,
  `begun`, `raised`, the same ranks and the seven heals; `thrown`, `fails`, `even`, `triggers`, `caught` and the plays' execution records not at all.
  Of 2,764 save verdicts read in both, 6 differ, all of them the later starts: the rank moves no verdict. 926 of the 1,511 deaths read differently in
  some line; one head changes. Every line is of a kind the exporter knows (`tools/report/export.py` KINDS: "Context:", "No fault"), so the report
  lane changes nothing for them. The Execution view's rows on main and their `about` ("a resurrection is not said") are written again at the
  checkpoint, not before (his marks are on them). The plays file grows from 122 to 144 MB on the set (`followed`, 21 of them).
- **A batch taken in moves the usual rank, so the digest's third hash is said and not failed on such a run (2026-11-30, at round 1's Train batch; his
  word in the chat: fix the gate, then start).** Found before the batch was started, by counting it: the 1,207 stored replays leave 1,012 counted
  matches once the batch is in (521 now; 491 new, the rest before the line or henchman games), and over them `execution.usual_rank` moves, or is read for the first time, for 191 of 532
  skills with a rank, Guardian among them (12 to 14, 1,568 carriers to 2,901). R-906a rules that it moves when a batch is added; R-906b's hash of a
  match's kill attempts, pressure attempts and deaths then differs in most of the 524 matches read before (the rank is in the record), and the Train
  batch's gate, strict when no trial, would have failed `families` and committed nothing, the batch with it. Rebuilt at the gate, no reading touched:
  `digest.py check ... --batch` holds the plays and the moments as always and says the execution records that differ without failing;
  `families.sh` runs it under `FAMILIES_BATCH_ADDED=1` and makes the digest again from the run (the new matches are in it, and the record's `plays` is
  the made digest's count, not that of the matches compared); the workflow's `plays` job sets it when the fetch job's patch changed
  `data/model/counted.json`; the record keeps `records_moved` and the learning report's sentence says it. A call `digest.py` cannot read now ends with
  an error (it printed its help and passed). Tried on made-up runs: the same plays pass; a moved rank fails without `--batch` and passes with it;
  moved plays fail with it. Not tried: the workflow's own step (only a run that adds a batch reaches it). What it gives up: on a run that adds a
  batch a move in those records from any other cause is not told from the rank's (when Guardian's rank moved by one on 2026-11-30 no play and no moment moved, notes above).

# Direction: archive (state, plans and run notes of 5 to 9 December 2026)

Moved word for word from `docs/fable/DIRECTION.md` on 13 December 2026 (R-1146; `docs/fable/fa48-read-1.md`,
section 1). History: read only when a question needs it. Filed results are not here: `docs/fable/RESULTS.md`.

## The state of 8 December

State: 8 December 2026, late night. Rounds 4 and 5 are on main: the state of the game by the second, each side's
terms in every fight (`kill_terms`) and every decision with its own window (`decisions`), read by nothing yet. Round
6 (`docs/fable/round6-list.md`) is built on four branches, all stored and switched off, and has moved no play: the
fights by who is fighting whom (314 of his 322 Classic rows pass with the switch on, so it does not switch); the
groups by R-1094 and their names; the kill expected at a team's own strength and its monks' death penalty; the flag
each second, the chains and gaining; the space of a split. It closes with one trial once he has said whether the
main team is rebuilt in this round or the next. The paragraphs below stand where this does not replace them.

**What round 6 found, and what the next round starts from.** By the rule for merging (R-1094, a monk in casting
range) a team in an ordinary eight against eight is several groups: its front line stands 1,600 to 3,400 from its
own monks. R-1094 says when two groups that were apart are one again. It does not say when a team comes apart. A
team comes apart by going to different fights or different places. So one question is the root of both the fights
and the main team, and comes before anything is built on either: when a few players fight a little apart from the
rest, is that the same fight or a second one (put to him in plain words, `fa29-read-1.md`, section c). The main
team is then rebuilt from a design he has (`docs/fable/round6-main-team-design.md`), never by another short rule.

## The state of 5 December

State of 5 December 2026: The price is settled (`docs/fable/price-call-1.md`). The way to the better call has changed
(R-1038): his hypotheses are tested on their direct results and then priced, and new hypotheses come from blind
situations he judges. The first five are read (`docs/opus/hypotheses-1.md`). The even fight is no play of its own
(R-1034). The push on the Lord waits for his answers (R-1030). His marks on the first ten situations gave H6 to H17;
his tactics lines and the past tests gave H18 to H34 (R-1048). H6 to H12 are read (`docs/opus/hypotheses-2.md`), H18
to H34 are read and being re-cut. The usual-deaths yardstick is built (`docs/opus/usual-deaths-1.md`); missed saves
are sized and closed as the reason for a gap (`docs/opus/h35-1.md`). How a level game is lost is counted
(`docs/opus/h38-1.md`). Set 2 of the situations (numbers down from deaths, R-1047) is marked: seven answers, read as H49 to H59 (below).

## How he wants the work run (5 December)
- Readings go to a file; a chat carries one or two lines. The co-ordinator hears from Fable Analysis only when
  a batch is read (a digest in plain GvG terms, with the file) or a question for him is ready and checked.
- The co-ordinator runs the builders. A builder messages Fable Analysis once a finished batch, or for a GvG
  word or a definition.
- Questions on how a report line reads, or which figure it shows, are not put to him until the report's final
  form (R-1046). They are kept in "What waits".
- This round ends at the three tests running on 5 December (the very-low energy check with H43's re-cuts; the
  spare flag at a stand loss; H47b with H48), read as one batch. After that digest nothing new is started (no test,
  no set 3, no specification, no run) until he has marked set 2 (`#/situations/set-2`; his word, 5 December: "After
  this round, I think I should mark set 2 before we carry on"). Then: his marks read, their hypotheses tested, and
  the next engine round's whole list put to him once.

## The plan
1. **Jobs 1 and 2 (the price's parts; the steady price and the ledger): built**, on `price-ledger`, not merged. Before they
   land: the plays compared with the run before (nothing may differ), the development set, `review.py score` with main's key.
   The first GitHub run after landing is a trial at his word, and its series must equal batch 18's (calibration 970818d5).
   The ledger is shown in no report until Fable Analysis has read the twenty random swings (in `price-m9-ledger.md`).
2. **Job 4, the next round (R-1016), at his word for its list:**
   - the push on the Lord before 28:00: held until he answers Fable Analysis's proposal (R-1030); its builder does
     not start;
   - the even fight is off the list as a play (R-1034): a decision sets the terms of a fight and the fight is where it
     is carried out. What a fight on given terms usually costs is the usual-deaths yardstick (R-1043): specified as a
     measurement on stored data, terms only (numbers, death penalty, monks alive, place and NPCs, res, the minute; a
     second version with monk energy), nothing that is itself execution. The yardstick is built and sound as a count; its
     test of a guild's gap in half its matches against the other half is in `docs/opus/usual-deaths-1.md`. No report line is fixed from it (R-1046);
   - beside these, the hypotheses: each new one read by an Opus builder on stored data, results to Fable Analysis.
     None changes the engine until Fable Analysis specifies a reading from the ones that hold.
3. **Reading's steps after those plays:** 8 (the setups of a kill attempt's skills), 7 (a play's figures: setups, Spell
   Breaker, interrupts), 10 (the way the flag is run), then 9, 6 and 11.
4. **Job 5:** the lines by the rule above; the shown curve is the steady price. No lines for the three flag questions:
   what the boost would give and the numbers at the main fight are facts on each flag decision.
5. **Beside these:** the faster Train batch and trial (Opus, under the standing yes).

## From "What waits": items read, answered or built

- **Named by him for the next engine round (5 December: "make sure Fable has these in the engine somewhere"),** each a
  stored fact with its tested size, no play, card or wording, each tested by giving back its builder's pool row by row:
  1. **Spike builds that actually spike** (H45, `hypotheses-9.md`; H40, `h40-1.md`). On every kill attempt: the big
     hits inside 0.5 s, the share of health gone by then, the attackers free and in range at the first hit, the
     attacking build's label. For each team in each match: its attempts, and those with two and with three hits
     together, as counts beside the label (a guild's share is read across matches, never from one match). Sizes: three
     together kills 32% against 12%; a spike label lands three together on 15.3% of attempts against 1.7% (+13.3 held;
     Word of Censure spike 25%, Invoke Lightning spike 17%, paragon spike 8%, balance 1.7%); guilds inside the spike
     builds spread 12.7 points against 3.4 to 5.7 by chance (22 to 29% for one guild, 0 to 1% for others); four or more
     attackers free and in range against two or fewer +12, with the build held +5 (leans, level) to +10 (holds, wide).
     Pools: 1,625 level attempts, 4,821 wide.
  2. **The 8 monk's run and the flag made ready** (H1, `hypotheses-1.md`; `h1-flag-by-stand.md`; the spare-flag test
     of 5 December when filed). At H1's spot (two or more of their damage dealers dead, R-1036, R-1037): who took the
     flag, who held the stand at the pickup, every direct result in 90 s. A run counts only with the stand not the
     running team's; a pickup with the stand ours is a flag made ready, stored with who and where it was put down or
     carried, by the stand (his back-up flag) kept apart from at home (base, backside, own pit). At every stand loss:
     where the losing team's spare flag was (by the stand, in hand, at home, none) and the seconds to its flag in
     again. Sizes: the stand not ours, the 8 monk's flag in 91% against a damage dealer's 92% (57 and 145 runs), with
     about 1.1 more kills in 90 s (2.77 against 1.63); 36% of the 8 monk's runs begin with the stand ours against 25%;
     by the stand 5 runs of 283, at home 23; at a stand loss (7,599; `hypotheses-11.md`), against no flag taken up (4, 30 and 74% in again within 30, 60 and 120 s): in hands
     at home +42 within 30 s and +14 within 120 s, 0.12 fewer own deaths; lying at home +19 and +8; lying by the stand
     +61 within 30 s (28, too few; 7 never in again); taken up 30 s or more before the loss, held at home 46% within
     30 s and lying at home 21%. Stored with the seconds since the pickup; a flag in hands by the stand is the stand
     fight and kept apart. Not the engine's "a flag held at home" (ENGINE_NOTES 19): no run in common.
  3. **Monk energy in his bands, both teams, every second** (H43, `hypotheses-8.md`; H47, `hypotheses-10.md`; H6;
     H44). Each backline monk's figure (R-1044), its band (12 or under very low; 13 to 28 low; 29 to 38; 39 and over),
     whether the reading is reliable (just after his own cast), the lower monk's band and the monks alive; the
     defending team's bands on every kill attempt and death; for each team in each match the seconds in each band,
     apart while level with eight alive. Sizes: minutes with an own death 22, 28, 35, 45% by the lower monk's band
     (holds at every step, all of it deaths with no fast spike); by the second inside one team and match 1.6, 2.4 and
     4.3 times the deaths; as a habit while level +0.08 deaths a minute at 28 or under; one monk very low beside a
     full one a third of two low together; a second death inside 60 s after a kill on eight in 58 to 66%, more at 28
     or under; their monks low, +0.31 kills in 60 s on a numbers edge. With strength and their denial held +15.2, +8.1, +3.3. The 12-or-under band is confirmed
     on readings with one set held and, by his answer, just after a swap up (gvg.report's figure stands). Read by
     the pool (R-1050): what he shows plus the difference where he shows more than 0; at 0 on a lower set, carried
     from his last reading above 0 (20 s at most, his set's regeneration), never more than the difference, else a
     range marked not reliable. A denial landing takes at most what is shown; a landing on a monk showing 0 on a
     lower set is stored as energy hidden. `energy.py`'s scale (R-667) is mended the same way, the excuse with it.
    The same round gives every pair the win model can pick a part of the price by rule (below), proven in its trial.
  The round's whole list was put to him on 5 December after his set 2 marks (nine heads: these three, the kill
  attempt's target and saves, the res, the flag run, the ratio, their base at their base res, and the resign mark,
  death times and the price's parts). His yes, 5 December, on one condition: the kind of build is stored on every team in his own kinds, with no label standing in, and the round neither lands nor goes to its trial until that field is in. Reading builds the other heads meanwhile (specification: Fable Analysis 19, 5 December; notes ENGINE_NOTES 47). Nothing of H49 to H59 is in it.
- **Coverage (R-1041) is owed a count** after `hypotheses-3.md` and `hypotheses-4.md` are on main: the stored
  decisions that sit in the spot of a hypothesis read as holds, leans or trade, by kind of moment.
- **Round 4's acceptance read, 7 December (Fable Analysis 26; fa26-round4.md).** engine-round-4 0861bc35 against his 79 calls: moments 59 his, 7 the other team, 5 none; fields 57 same, 48 shown, 79 differing or absent of which 19 real. The state by group inherits Moments.fights: players a walk apart are one fight, so C17, C23, C24, C25 still differ; the next round's first item. Mended before the trial in the state only: main_team for the largest group, going back from the set-off, a split from left, the backup flag from standing; piece 8's late next flag re-sized. His flag words agree with the tally at eight of eleven; M28 and C15 differ, cause not found. Next round also: who splits (attempts), damage on a target, a flag held at home and no runner while the main fight cannot kill as kinds of moment.
- **Round 5, as it stands (Fable Analysis 27, 7 December).** Item 9: the groups steadied by joining and leaving
  (R-464, R-350, R-579), not by a vote; hand-in before the switch (`fa27-r5-9-answer.md`). Item 10: the name of the
  splitting team does not hold up items 11 and 12; its three tells are stored on every group away from its main
  team; the question to him comes when the pairs are read. Item 11: `brief-r5-11.md`. Item 12: `brief-r5-12.md`.
  Read-only counts beside them: `brief-r5-counts.md` (the flag run's cost in the fight; the stay; the rate by the
  cause of the numbers; R-1086's and R-1088's tests). Item 13 ("gaining", R-1081) holds two things in his sentence
  (further along the run now; the lead shrinking over time) and is specified after item 12's count. The round-4
  moment kinds that hang on the groups (a job taken, a job lost, the job held and no attempt, outnumbered and not
  leaving) are read against the replay after item 9's switch, not before; their counts are told to nobody until
  then.
- **The fourth engine round (Fable Analysis 25, fa25-round-list.md), at his word.** Layers 1 and 2 of the build list: state (one record by side of the map, from Moments.fights, not Moments.MAIN: at Crew v hook 7:24 the engine names hook's split the main team), R-1064 in can_kill's callers (none takes a carrier out today; common.line calls a Paragon midline), state_moments in four kinds, job_stretch, the carried list; flag_chain on his yes. Its pass is his 79 calls, row by row. Found on his games: at Crew v hook 7:24 both sides meet two on one, so R-457 as built gives nobody the job where he gives it to hook (three on one): T2 decides whether that comes back to him. After it: T3 to T12 as queries of the state record; the flag decisions on decisions A and B; the fit.
- **Which tests wait for the state record (Fable Analysis 25).** A test runs before round 4 lands only if every input is a field the engine stores, read as stored; one that needs who stands on which side of the map waits. Now: T6, T10. After: T3, T4, T5, T7, T9, T11, T12. T8 after set 3's marks.

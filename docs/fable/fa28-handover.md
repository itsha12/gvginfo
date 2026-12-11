# Fable Analysis 28: handover (8 December 2026, night)

For the next Fable Analysis. Co-ordinator's notes folder: `side-session-notes/local_697282a1-de2e-4610-9bf7-5aa7c9970196/`
(called NOTES below). The older folder, with Fable Analysis 27's handover and round 5's hand-ins, is
`side-session-notes/local_ff49063f-5259-4e32-9104-6d09307c1b6c/`.

Your limits are mine: read and write only; no engine change, no commit, no full run; scratch scripts outside the
repository; never open a sealed file; no question to Denning about report wording; no win-chance figure to him
while the price is under review; "resed", never "raised"; one read a batch, written to NOTES, which the co-ordinator
relays to him whole.

## 1. Read first, in this order

1. `docs/fable/DIRECTION.md` (what the engine is for, in his words) and `docs/fable/WRONG-TURNS.md` from 44 on.
2. `docs/fable/round6-list.md` and `docs/fable/round6-item1-brief.md`.
3. My reads, in order, all in NOTES: `r6-fights/fa28-read.md`, `fa28-read-2.md`, `fa28-read-3.md`, `fa28-read-4.md`,
   `fa28-read-5.md`; `r6-flags/fa28-read.md`; `r6-killrate/fa28-read.md`; `r6-walk-cover/fa28-read.md`.
4. The two designs with him: `docs/fable/round6-item5-design.md` and `docs/fable/round6-main-team-design.md` (NOTES
   holds the newer copy of the second, with section 3a).
5. R-1091 to R-1095 in `docs/RULINGS.md`, and his words in the older folder's `his-words-2026-12-08.md`.
6. The builder's hand-ins in NOTES `r6-fights/`: `r6-fights.md`, `steps-1-3.md`, `item2-a.md` to `item2-d.md`.

## 2. Round 6, item by item

| Item | Where it stands | Branch |
|---|---|---|
| 1. Fights by who is fighting whom | Built behind `GVG_FIGHT_BUILD`, off. Switch off equals main in plays and records. Switch on: 314 of his 322 Classic rows pass, 8 fail. It does not switch (R-494). Waits on his answer to the knot question | `r6-fights` f99d718b |
| 2. Which groups are which | Ended for this round as a stored record (`group_names`), with the switch only, not ready (R-496). Reads well where players stand together (situation 6, Men v hold 10:40's answer of three, the merges); badly on the main team's name and on players who travel apart. The plays read `main_team` as it always was | the same |
| 2b. The space of a split | The walk-cover count is done and good (99.9999% of pairs). The storing has just started on an Opus builder from f99d718b: walked seconds, judged by nothing | new, from f99d718b |
| 3. The kill expected at a team's own state | Two fields stored (`strength_gap`, `monks_dp`), read by nothing. The table exists on the development set only and is not ready to show him | `r6-killrate` 7dae97a0 |
| 3b. Numbers from kills and held in base as events | Not started. After item 3 is read at the trial | |
| 4. Gaining on flags, chains, the flag each second | Built and mended; passes. Ready to join at the round's end | `r6-flags` d0b1bb42 |
| 5. The first reading from decisions | Design written, with him. Nothing built | |
| The main team rebuilt | Design written, with him. Nothing built. My recommendation: the next round's first item | |

No play has moved in round 6. Nothing is merged. Items 3 and 4's figures are made again once the fights switch is
settled, because the state, the kill terms and the decisions all read the fights.

**The self-check (the co-ordinator's question).** Step 4 of item 2 (numbers read in every fight a main team stands
in) made `jobs.selfcheck` read 3 in 2 matches. That is a stop under R-488, a player in one fight at a time, whether
or not a marked row catches it. The condition is taken out: 314 pass, 8 fail, self-check 0. Step 4 goes into the
main-team design, where which fight a player is given to (R-519) is asked of every fight.

## 3. Every question with Denning (ten), and what waits on each

All are with him in full, in the files named. None is answered.

| # | Question | File | What waits on it |
|---|---|---|---|
| 1 | Is a decision told as a trade the right form? | item 5 design, Q1 | the whole of item 5's build |
| 2 | Is "the same fight with those players back" the way to say what a decision did? | item 5 design, Q2 | the same |
| 3 | Does a wait after a cap start to cost at the last second a run would still have got there? | item 5 design, Q3 | keeping eight and the stay |
| 4 | Are the listed choices the ones a flag run, a split and a stay put to the other team? | item 5 design, Q4 | the same |
| 5 | One v ohno with the true facts (my correction): One should have capped in the 20 s at the stand, both keep eight after; and is a flag left by the back door before the doors open a usual thing? | `r6-flags/fa28-read.md`, section 5 | R-1095's example, marked "his confirmation asked" |
| 6 | "Behind but gaining" at hdm v Men 3:53: said across exchanges of caps? | the same | whether the trend of the holds is called "gaining"; `held_s` is stored either way |
| 7 | **The knot question:** when is a small group inside a fight a fight of its own? (rewritten; it has three examples with distances and no recommendation) | `r6-fights/fa28-read-2.md`, section 1 | **the fights switch, five of the eight failing rows, and what a team's part is in the main-team design** |
| 8 | Men v Crew 24:00: the 7 v 8 from kills told from the death, not 24:26? | `r6-fights/fa28-read-2.md`, section 4 | that row's check in the key |
| 9 | An uneven divide where the smaller part has the flags: which is the main team? | main-team design, Q1 | the order of the rulings in the rebuild; "whichever is larger" in R-1093 was my wording, not his |
| 10 | Is the main team rebuilt in round 6 or the next round? | main-team design, Q2 | when round 6's trial runs and what it holds |

Also his, not questions of mine: set 3's nine situations to mark on the site; his commentaries of HC v Men and Men
v yM.

**Owed to him after his knot answer, one short list** (not yet written): the rows that differ only in a start
(hold v Men 5:42 at 5:50; hold v RACK 0:16 at 0:24, the first act); hold's Water Ele at hold v RACK 10:04, who stands
7,100 to 8,700 from the split from 10:18 where his row has him leave it at 11:06; and, if he answers "one team",
the twelve seconds at Men v RACK 15:00 to 15:12.

## 4. What each builder does next

- **Fable builder, r6-fights:** nothing until his knot answer. Then: his answer built as the default; the score; every
  row that differs to you with its link.
- **Opus, item 2b's storing:** as `r6-walk-cover/fa28-read.md` sets out, with one change from my read 5: "a split on
  the enemy's ground" is read from the split record's own players and seconds; the names give only the groups it
  travels in. Check: Crew v hook fae27012 at 5:06, 6:40 and 7:05.
- **Opus, r6-killrate:** before the checkpoint, the script only: the counted pool; a range on every edge; within
  200 of level strength, their monks' death penalty against ours in nine cells; each row beside the terms it
  faces; his rows in his words with the old figures beside (`r6-killrate/fa28-read.md`).
- **Opus, r6-flags:** done. Left for "What waits": two readings of "at the stand" now live in the engine (reach here,
  the labelled area in `jobs.flag_plays` and `flagchain.py`).
- **The review key on main** (the co-ordinator's Reading builder): done for f1-45cf-32 and f1-5317-13.

## 5. Checks I planned and did not run

- The 34 of his 82 marked split rows where the stored names give a different answer from the split record: read
  one by one against the replay before the answer's count is moved (main-team design, section 3a).
- The twenty longest stretches over 4,000 across: nobody has read them.
- hold v RACK 16:18 (f1-d492-41): not read against the replay.
- The item 3 table's suggestion that a damage surplus at eight on eight reads even while their monks have no death
  penalty: development set only, no ranges. It is to be tested at the trial and is not a finding. Do not quote it.
- Item 5's design: his older marks on flag cards and split rows were not set against the trade form one by one.
- The code of `r6-fights`, `r6-flags` and `r6-killrate`: I read hand-ins, not code, except `main_team` and
  `_followed` on the earlier branch.

## 6. What I got wrong, and the lesson in each (WRONG-TURNS 48 to 50 as filed; check the numbers in the file)

1. **Two flag facts put to him and into R-1095 unverified** (One v ohno "lying at the stand from 0:52"; SKT v Team
   "2,800 out of its base"). I read carriers' positions and guessed what a put-down means. *A fact about a flag is
   read from the flag objects before it goes to him.* I also "corrected" a right figure into a wrong one in batch 1
   without looking again.
2. **A rule recommended to him whose own two examples had not been measured against it** (the knot is part of the
   big fight while within casting range of its monks). Measured, it gave the opposite in both. *A recommendation
   that names examples is run on those examples first.*
3. **A specification written against a ruling it listed as its own test** (the main team's name held for the whole
   time a team is divided, against R-561). Twelve of his rows failed. *A specification is checked in words against
   each ruling it cites, and a reading that carries his marks is measured before it is replaced.*

Two smaller ones of the same kind: mend (ii) in the first brief put "the answer, giving ground" into fight
membership, where it glued fights across the map; and "a split dated from its parting" runs a middle 26 s ahead of
the split record and ahead of his own call.

**The pattern.** Each time I reasoned from his words to a rule and sent it to be built, and the builder's
measurement showed the rule did not do what his examples do. The builder (local_b009512d) stopped rightly every
time and tuned nothing. What worked: a count or a trace first, then the rule (step A of the fights; the trace of Dz
v Team; the walk-cover count; CAP_REACH from 1,020 captures).

## 7. The one finding worth carrying

By R-1094's merge rule a team in an ordinary eight against eight is several groups: its front line stands 1,600 to
3,400 from its own monks. R-1094 says when two groups that were apart are one again. It does not say when a team
comes apart. A team comes apart by going to different fights or places. That is why the knot question is the root
of both the fights and the main team, and why his answer to it comes before anything else is built on either.

## 8. Traps

- Two games are "Crew v hook": fae27012 (Isle of Solitude, situation 6) and 07b6b99a (Weeping Stone, R-1092's
  example and his 0:15 call).
- His "correct" marks were made on the old page. Twice he has said the new reading was right where it differed. A
  failing row is not proof the new reading is wrong; it is a row to read against the replay and, where the new
  reading looks right, to put to him.
- The main-team design in NOTES is newer than the copy first filed on main (section 3a).
- `Match.snap(a, t)` takes the agent and tenths of a second; `Match.extras().flag_objects` gives every flag put-down.

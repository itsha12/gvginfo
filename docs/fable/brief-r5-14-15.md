# Briefs: items 15 and 14's parts (round 5 list, R-1084; built beside the round by R-1070; Fable Analysis 27, 7 December 2026)

Each lands at the next checkpoint, not with round 5's trial. Each builder gets Part A of
`docs/fable/day-review-2026-12-07-answers.md` whole and DIRECTION's "What the engine is for". Results to the notes
folder and to the co-ordinator. A judgement a brief does not settle: stop and ask.

## Item 15: the acceptance test made strict (one Opus builder; `tools/golden/accept_calls.py` only; no engine file)

**For:** the guard on every round (not its pass: the pass is item 12's record read decision by decision). Today "60
of his 71 moments found" reads 85% at his seconds and 74% at seconds he did not call.

1. A stored moment or decision counts for a call of his only when it is **the same kind, the same team, and the same
   players or fight**, and starts within 10 s of his second (his calls are of something he is watching, so a state
   that began 30 s earlier and still holds also counts: say which of the two each match is).
2. The kind map is one to one: each kind of call accepts one stored kind, written down before the run. A call with
   no stored kind is "no reading", counted apart, never "found".
3. **Every figure is printed with the same test at shifted seconds** (each call moved 45, 60, 90, 120 and 150 s both
   ways in its game). A kind whose rate at his seconds is not clearly above its rate at shifted seconds is reported
   as "cannot tell".
4. **The other direction:** in the minutes he commentated, the stored moments and decisions he did not call, by
   kind, a match-minute, beside his own calls a minute.
5. It reads round 4's records now and item 12's decision record when that exists (the record's name as a
   parameter).
6. Hand-in: the table by kind (his seconds, shifted, cannot tell), the list of calls with no reading, and the
   unmatched stored records. Run on `engine-round-4` c43cd227's development output.
Said on its page each time: every session has read these 79 calls, so this is a guard against breaking what is
read, not a test of what is new.

## Item 14a: damage on one player (one Opus builder; read-only first)

**For:** his calls "three damage on the 7 Monk" (Men v HC 9:09, Crew v hook 8:37, hdm v Men 3:33); grid row "Who
has the job to kill". Whom a side's attackers are on decides which monk is being killed and which is free.

1. **Check the field first (R-707):** on ten matches, do the replay's attack and skill records name the target for
   every damaging act, weapon attacks included? What share of damage has a named target?
2. Count, read-only: for each second of each fight, each side's damage dealers by the enemy they acted on last
   within 6 s; how often two or more are on one player for 6 s or more; how long such a stretch lasts; how many a
   match. His three calls as rows: what the count shows at each second, with link.
3. Hand that in. No reading is built and no length is chosen until I have read it; the three calls are not to be
   fitted (R-465).

## Item 14c: the facts that read the largest group moved to the main team of R-335 (one Opus builder; Reading lane; a branch from `engine-round-4`)

**For:** `c42b.md` (in the notes folder): the largest group is another group than the main team in 7.2% of
team-seconds, and `facts.main_counts`, `level_seconds`' counts, `facts3.monk_move`, reading 3 and the legs read it.
At Men v HC 9:29 it puts HC's dead 8 Monk "with" four players 9,000 away.

1. Swap `Moments.MAIN` for `main_team`'s living players in those readers, one at a time.
2. For each: the records that change on the development set, counted, with ten at random read by hand against the
   positions (link and time), as c42b's hand check did.
3. Checks: development set; `review.py score` with main's key (323 Classic); `compare.py` with every moved key
   named; every marked row that moves listed with link, time, old and new, shown once (R-903). A play may move
   here: say which, and stop if a Classic row fails.
4. It will meet item 9's branch in `moments.py` only by reading `main_team`; it changes no grouping. Note in the
   hand-in that `main_team` forms its own chain at FIGHT_LINK (r5-9's trace): that is item 9's to cure, not this
   item's.

## Item 14d: fault B of the "free" moments

Not briefed apart. The split record ends "main team joined" where the main team of R-335 is still elsewhere (QenK
v Fun 8:55). That is the split record's own ending, and it is built with item 10 (who a split is and when it ends)
on item 9's branch.

## Item 14b: the missing kinds of moment

Not briefed now, and not as moments. A flag held at home while their boost clock runs (hdm v Men 4:52, 5:53) and no
runner sent while the main fight cannot kill (Crew v hook 2:57) are decisions to pass: the second is the mirror of
the stay (staying with no kill to make). They go into item 12's kinds after its count, and are put to him first as
new kinds, with the cases the count finds.

## Item 13: "gaining on flags" (R-1081)

After item 12's count. It will store two things his sentence holds: how far along each team's next run is at that
second, and whether the lead has shrunk over the last exchange. His eleven flag words are a check only.

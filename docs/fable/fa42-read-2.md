# Fable Analysis 42, read 2: the name test read in GvG terms; step 4's design (12 Dec)

Nothing built, nothing run, nothing to GitHub. This read rests on the builders' prints and on the code of `r8-monks` 4aa25dca.

## The answers
1. **Y2 (his order) stands as the name to put on last.** Of its seven failing rows, **one is a true question for him** (Men v RACK 12:48), **three are mine to mend in the label** (옷옷옷옷 v RACK 8:11 and 8:16; Men v hold 10:40), and **three should go away with step 4** (HC v cope 0:20, 0:46, 2:08). The three test-table misses were earlier reads' tests, not his marks; R-1131 replaces them.
2. **Step 4 is designed for one Fable builder step**, with two runs in it so that what the cut moves and what the name moves are seen apart (section 3).
3. **The standing check found three things** (section 4): "together" as built outranks his monk guide where a player is dead; one half of the held-base rule is a fact of place and must stay in the cut; a main team push is now told by the label.
4. **Two questions for Denning** (section 5), both checked against the prints.

## Read and not read
- **Read whole:** the brief, `r8-name-monks.md`, `r8-name-readers.md`, `r8-monks.md`, R-1129 to R-1134, R-1094, R-1110, R-1123, R-1124, R-502, R-364, R-392, R-519; the seven failing key rows on main; `_over`, `_merged`, `held_out`, `attempts` on `r8-monks`.
- **Prints read** (`r8-name-monks/posO_*`): HC v cope 1:44 to 2:16 (both teams), Men v hold 10:30 to 10:50, RACK 8:10 to 8:30, Men v RACK 12:20 to 13:08 (both teams); `names_O_Y.txt` for the three test misses.
- **Not read:** `_attempt`, `split_fights`, `split_plays` line by line (the three large readers); `readers.md`'s full table; any replay by eye.

## 1. How this fits a report (his words: "I am sort of lost")
- A match report is a list of plays. A split play says: who went, where, from when to when, who answered, what it gained and lost.
- Today the engine first decides which part of a team is the main team, and calls everybody else on the other team's ground "the split". So when the name is wrong for ten seconds, a split's play starts late, ends early or breaks in two. Most of round 8's trouble was that.
- After step 4 the play is found from where the players stand: a part of a team is at the other team's base while the rest is elsewhere, from the second it arrives until it comes together with the rest or goes home. That needs no name.
- The name is then only the word on the play: "RACK's split of three" or "RACK's main team of three". A wrong name gives a wrong word. It no longer moves when the play starts or ends, or who is in it.
- The monks stored in step 1 are what the report says beside it: "with the 8 Monk", "no monk with them".

## 2. The name test, row by row

| Row | What the print shows | What it is |
|---|---|---|
| HC v cope 0:20, 0:46, 2:08 (his marks: the Ranger's split, each "correct") | The Ranger is in cope's pit throughout. From 1:48 HC's AoB Derv, Hammer and Prot stand on cope's side of the front door; the 7 Monk, 8 Monk and two Mesmers at the stand. Y2 names the four at the stand, so the three at the door become "split" and are joined onto the Ranger's record, which is then cut differently | **Goes away with step 4.** His marks are on the Ranger's split, not on who HC's main team is at 2:30. Cut by place, the Ranger's play starts when he arrives, whatever the name. The builder checks it. Who the three at the door are is question 2 |
| Men v hold 10:40 (his mark: "a split through the backdoor not front", five players) | Men's five (7 Monk, AoB Derv, Hammer, Mesmer, Ritualist 1) go round to hold's back door. The other three stand alone: the Prot in the field, the Ranger at the stand, Ritualist 2 at Men's front door | **A gap in the label, mine to mend.** By R-1130 the five round the back are the split, as he marked. Nothing of two or more is left to name, so the build names the five. The mend: when every part of two or more is round the back, the players who are not round the back hold the name, scattered or not. Not a new rule: it is R-1130 said for the case of singles |
| 옷옷옷옷 v RACK 8:11 and 8:16 (his marks: "5 man split for RACK out backdoor"; 옷옷옷옷's full collapse on it) | At 8:14 RACK's five (8 Monk, AoB Derv, Hammer, Mesmer, Ritualist) are out of their base on their own side of the field. The 7 Monk and Prot are in the pit, five of 옷옷옷옷 in the base. The Dervish has just died, so the five are five of seven living | **Mine to mend; no question.** His mark and R-1132 agree: the 7 Monk stayed home, so those who left are the split. "Together" as built (all but two of the living) is Claude's reading of R-502 and it outranks his guide only because a player died. The mend: "together" is all but two of the team, the dead counted as apart |
| Men v RACK 12:48 (his mark: "rack's simultaneous split join (7 monk, hammer)") | RACK's 7 Monk and Hammer leave their base at 12:32 and reach Men's front door at 12:48 to 12:56, joining RACK's Ranger. RACK's other five (8 Monk, Prot, AoB Derv, two Mesmers) are at home against five of Men | **A true question: question 1.** R-1131 and R-1132 say the 7 Monk's part is RACK's main team; his November mark calls it a split |

**The three test-table misses** (push v True 9:10, RACK v chic 13:24, OG v cope 11:40): each test was written by an earlier read before R-1131. Under R-1131 the 7 Monk's part of two is the name. They are retired as tests, not put to him. OG v cope 11:40 is his card 17 ("too messy, not really a fight"), which is about the fight, not the name.

**What the print also shows, not a ruling:** the name changes often within a minute (push v True 9:00 to 10:00: eleven changes). After step 4 that moves no split, but it still moves the readers that measure the main fight. The builder reports the count of name changes per game for both runs.

## 3. Step 4's design (one Fable builder step)

**Coverage-grid row (PLAN 12):** "Splits and their answer". The label is read by "The main fight while a split is out" and "What a decision did to the numbers in each fight".

**Branch:** `r8-cut` from `r8-monks` 4aa25dca, behind a switch in `common.py`. With the switch off it is r8-monks exactly (7,040 plays the same, 322/0).

### A. Who is away, read every 2 s for each team, with no call to the name
1. **On the other team's ground** as `_deep` reads it now.
2. **Not away:** a player there who stands linked (`FIGHT_LINK`) with a living team mate who is not there. He is the front of a fight that straddles the line. Out in the field counts only well away (`MEET_R`) from the centre of the team mates who are not on that ground. Both lines exist today with "the main team" in them; "the main team" becomes "team mates not on that ground".
3. **A split's own back line** stays with it (the monk or Mesmer just short of the line behind the players he came with: RJT v RACK 3:10, 5:00, 8:00), as today, without the name.
4. **Leaving a base the enemy is in.** While the enemy stands in the team's base in the strength today's clause asks, and team mates are at home, the players who have left the base are away from when they leave, when they are as many as those who stay or more. One or two slipping out are away once they reach the other team's ground. This is today's R-506 clause with "the main team at home" replaced by "the team mates at home". It is a fact of place and stays (section 4).
5. **Groups:** the away players are grouped by base and by door or lane as r8-join groups them (R-1124: two doors two attacks, strung out on one lane one attack, a player counts from when he arrives).

### B. The record
- **Spells and records** as `attempts` builds them now (15 s to count, 20 s back on the own side ends it, a death ends a spell).
- **It ends** when its players are home, dead, or **merged** with the rest: R-1094's test (a monk of either within casting range of a player of the other, held 12 s), taken between the record's players and every living team mate who is not in it.
  - If after the merge the body holds all but two of the team, the record ends "merged". If that body is still on the other team's ground, a new record starts there: the whole team's push (R-364).
  - If it does not, the newcomers are members from when they arrive (R-1124, 3) and the record goes on. Two records of one team that merge in one base become one: the later one ends "joined the other".
- **`main_lost`** (R-392) is not needed by the cut: a split whose main team died is still away by place. It stays in the label.
- **Fields kept for the 29 label readers:** `spans`, `from`/`to`, `left`, `end` ("main team joined" becomes "merged"), `answer.ids`, `went_back_ids`, `solo`, `left_behind`, `t_in`/`t0`/`t1`.

### C. The name, put on last
- **One function with `main_team`'s signature**, on the parts `fight_monks` reads, in his order: together; round the back (R-1130); the 7 Monk's part, the Prot's where there is no 7 Monk or he is dead (R-1131); the flags; size (R-1133). No held-in rule (R-1132). R-392 and the 12 s hold as today.
- **The three mends of section 2**, each at its root: the dead count as apart in "together"; the players not round the back hold the name when nothing of two or more is left; nothing else.
- **On each record:** `label_spans` (from, to, main team or split), by whether more than half of its players on the ground are in the name; and `kind`: "push" when it is the main team for most of its seconds, else "split". **A change of name inside a record is stored and cuts nothing.** The name can change what a play is called; it cannot change its start, its end or its players.

### D. The 75 readers
- **8 go:** `_over`, `attempts`' reading of it, `_merged`, `main_lost` in the cut, `held_out`, `_held_out`, `_named`'s split naming, `split_space`'s read-on. Replaced by A and B.
- **29 port as they are** to the record's fields.
- **8 need no name:** the four beside a split (`_attempt`, `_numbers_in`, `split_plays`, `flag_pushes`) read "the team's other parts"; `monk_move` reads "his own part"; `_res_stand`, `res_facts`, `base_res_stay` read "not away".
- **29 still need the name:** they call the new function where they call `main_team` today. One swap, no reader rewritten. `away_at` takes split, defending and running from the record and "other" from the name.
- **The three large ones** (`_attempt`, `split_fights`, `split_plays`) are the builder's real work. `fm = self.main_team(foe, t_in)` in `_attempt` is unused and goes.

### E. Two runs, so the two changes are seen apart
- **Run 1: the new cut, the old name as the label** (r8-join's `main_team`, unchanged). It shows what cutting by place alone moves.
- **Run 2: the new cut, Y2 with the three mends as the label.**
- Each: the 82-game development set, `review.py score` with main's key, `compare.py` against r8-monks' run.

### F. What must hold
- **Classic rows, run 1: 322 and 0.** A row that fails in run 1 is a fault of the cut and is reported with its print.
- **Classic rows, run 2: 322 less the rows his answers moved, each named:**
  - Men v hold 13:08 (f1-572c-44): R-1129 puts it back as he first marked it; the key's checks still ask for the numbers plays, so the co-ordinator rewrites the row first.
  - Men v RACK 12:48 (f1-45cf-missed-2): by question 1.
  - No other row may fail. HC v cope 0:20, 0:46, 2:08, Men v hold 10:40 and 옷옷옷옷 v RACK 8:11, 8:16 must pass.
- **Set p5:** at least Y2's five of 13, each named; p5-8 met with Men's 10:40 play told, not gone.
- **Read 1's test table**, less the three retired tests.
- **The plays that differ:** every changed, gone and new play counted by kind for each run. In run 2 against run 1, a split play may differ only in `kind` and `label_spans`: a difference in start, end or players is a fault.
- **No rule or cut-off added to answer a row** (R-465). One mend after the first print at most, and it is named.

### G. What the builder hands in
- The branch and its commit, confirmed on GitHub.
- Both runs' scores, the failing rows with a positions print each, `compare.py` for each run, the counts by kind.
- Twenty split plays that are new or gone in run 1, drawn at random, each with its replay link, time and a positions print: these are what Fable reads next.
- The count of name changes per game, old name and new.
- The 7 Monk check on run 2.
- ENGINE_NOTES section and DEFINITIONS lines for the cut and the name.

## 4. The standing check of earlier rulings (R-1128)
- **R-502's "all but two" as built (Claude's reading)** set against R-1132 and his mark at 옷옷옷옷 v RACK 8:11. Mended in the label (the dead count as apart). No question: his mark and his ruling agree.
- **R-506 has two halves.** R-1132 took away the half that names (a base held in decides who is the main team). The other half is where a play starts: five who walk out of their own back door while the enemy is in their base are told from when they leave, though they never reach the other base (his marks at 옷옷옷옷 v RACK 4:30, 8:11, 9:52). R-1134's words ("on the other team's ground") would lose those plays. Kept in the cut as a fact of place (A, 4). Decided by Claude, his to overrule.
- **R-364 and R-1093 (a main team push):** today a push is "the main team on their ground". After step 4 it is a record whose name is the main team for most of its seconds, or the whole team there. A main team of three with the 7 Monk at the other base (R-1131) will read as a push of three. That is what R-1131 says; question 1 is the first such play.
- **R-1128 itself:** his later rulings outrank his earlier marks. Where a ruling of today overturns an explicit mark, I still put the play to him once (question 1), because the ruling was given on other plays.
- **Nothing else found.** R-392, R-1094, R-1110, R-1123, R-1124 and R-1129 to R-1133 fit together as designed.

## 5. Questions for Denning

**Question 1. Men v RACK, 12:32 to 12:56: RACK's 7 Monk and Hammer walk out to join their Ranger at Men's base.**
https://gvg.report/report/45cf6756-afc8-51fa-ade0-162d7450be1c#map at 12:32, 12:48 and 12:56.
- What happens: five of Men (7 Monk, Prot, Hammer A, Ranger, Stand Mes) are in RACK's base by the front. RACK's 8 Monk, Prot, AoB Derv and two Mesmers defend at home. RACK's Ranger has been at Men's base alone. At 12:32 RACK's 7 Monk and Hammer leave their base, cross the stand by 12:40 and are at Men's front door with the Ranger by 12:56. Men's 8 Monk and Hammer B go home for them.
- In November you marked it: "rack's simultaneous split join (7 monk, hammer)", a split. Today's R-1131 and R-1132 say the part with the 7 Monk is the main team, and that those who leave a base the enemy is in are the main team when the 7 Monk goes with them.
- **a)** RACK's main team is the three at Men's base (7 Monk, Hammer, Ranger); the five at home are a defence. R-1131 and R-1132 hold with no exception, and the November row is reworded.
- **b)** It is a split of three with the 7 Monk on it, one of the rare cases; RACK's main team is the five at home. Then tell me what makes it so, in a line (for example: two players leaving are never the main team).
- **Recommendation: a**, with less confidence than usual. One rule with no exception is worth more than this row, and after step 4 the play itself is the same either way: only the word changes.

**Question 2. HC v cope, 1:48 to 2:04: three of HC on cope's side of the front door, four at the stand.**
https://gvg.report/report/3d0f3fc5-d078-50f8-adfa-ba7becc95a8a#map at 1:52 and 2:04.
- What happens: HC's Ranger is in cope's pit, as he has been since 0:20. At 1:52 HC's AoB Derv, Hammer and Prot stand on cope's side of the front door against cope's 8 Monk, Hammer A and Mes/A. HC's 7 Monk, 8 Monk, Mes/A and Stand Mes are at the stand against cope's 7 Monk, Prot, Hammer B and Stand Mes. The two groups of HC are out of casting range of each other. At 2:04 HC's 7 Monk walks up to the three at the door.
- **a)** From 1:48 the three at the door are part of HC's split with the Ranger (four on it, strung out on one lane, as you called 2:18); HC's main team is the four at the stand with both monks. At 2:04, when the 7 Monk joins the door, the main team is at cope's front door.
- **b)** The three at the door are HC's main team throughout (the front of the main fight, which has moved to cope's door); the four at the stand are behind it.
- **Recommendation: a.** It is your guide as it stands: both monks are at the stand, and the groups cannot reach each other. The engine named the three at the door until today.

## Decided by Claude (his to overrule)
- "Together" counts the dead as apart.
- Players not round the back hold the name when no part of two or more is left.
- Leaving a base the enemy is in stays a start of a play, by place.
- A record's `kind` is by the name over most of its seconds; a change of name inside it cuts nothing.
- Two runs in the one builder step.
- The three earlier tests set against R-1131 are retired.

## Not done
- No run of mine: every "should pass" above is from prints and code, and the builder's run 1 and run 2 are the test.
- The three large readers were not read line by line; the builder may find the swap is not one line there.
- I did not check how often a fight straddling the front door makes a short "attack" under A, 2; the twenty sampled plays of run 1 are there to show it.

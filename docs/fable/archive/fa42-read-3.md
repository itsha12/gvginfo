# Fable Analysis 42, read 3: why step 4's test did not hold, and the next step (12 Dec)

Nothing built, nothing run, nothing to GitHub. This read rests on `r8-cut.md` and the files in `r8-cut/`.

## The answers
1. **The cut is the right base, and three of its faults are in my design, not in the build.** The records do what R-1134 asks, and set p5 rises from 3 of 13 to 6 (run 1) and 7 (run 2) with no rule aimed at it. But a record as I specified it is not always one group of players, and that is the root of five of the fourteen rows.
2. **Of the fourteen rows:** five are the cut's (three roots, section 1), seven are the readers' (two roots), two were not traced. Nine of the fourteen are checks on where a play starts, within six seconds of what he saw.
3. **The next builder step is the cut's three roots only**, on `r8-cut`, in one step (section 2). The readers come after it, as the step that follows.
4. **Questions 1 and 2 are withdrawn.** Each now changes a word on a record and no play, and no wording is being put to him this round. R-1131 stands as ruled; both plays go on the checkpoint's marking list.
5. **No new question for Denning.** Each choice below is settled by a mark he has already made.
6. **A stop is set** (section 3): if the next step does not bring the cut's rows back, round 8 keeps r8-monks' cut and step 4 moves to round 9.

## Read and not read
- **Read whole:** `r8-cut.md`; the old and new records of Men v hold, Men v NwAy, hold v RACK, HC v cope, Men v RACK; `sample20.txt`; the failing rows' checks in `score_run1.txt`.
- **Prints read** (`pos_rows_run1.txt`): Men v RACK 3:16 to 3:40, Men v hold 0:28 to 0:52 and 4:04 to 4:36, hold v RACK 6:44 to 7:08.
- **Not read:** `pos_sample20.txt` (the twenty plays' positions); the code of `_cut` and `_attempts_cut`; the prints of the other rows. The twenty plays were read as lines only, so nothing below rests on them.

## 1. The fourteen rows by root

### The cut's roots (my design, read 2 section 3)
| Root | Rows | What the print or the record shows | The mend at the root |
|---|---|---|---|
| **C1. One trailing player takes the whole part off the other team's ground.** Read 2's A, 2 judged each player alone: linked with any team mate not on that ground, he is not away | Men v hold 0:48 (f1-572c-5); Men v RACK 3:42 (f1-45cf-11) | hold's Fire Ele and Air Ele are on Men's side of the field from 0:36 and 0:44; the 8 Monk walks a few steps behind on his own side, so none of the three is away until 0:52. RACK's Hammer is at Men's front door at 3:24 beside the Ranger, linked back to team mates at RACK's own door, and is not on the split until 3:32 | **Judge the linked part, not the player:** a linked part is on the other team's ground when more than half of it is. It is the measure "round the back" already uses |
| **C2. A record takes in everyone who comes by its lane and never divides** | Men v hold 4:16 (f1-572c-20); Men v hold 10:40 (f1-572c-37) | 4:12: Men's AoB Derv goes alone to hold's back door while four stand at the front door; he stays on their record and no split of one is told. 9:18 to 10:54: the Hammer is alone in the field for a minute, then five come round at 10:22; one record of "1 to 5", which the play reader takes for a chase | **A record is one group.** A player who is no longer merged with the others (R-1094's test) and is at another door or place for 12 s leaves it, and is a record of his own if still away (R-421: a split that divides is a new decision). When newcomers outnumber those already there, the record is the newcomers', starting when they arrive |
| **C3. A whole-team record ends the second the team divides inside the base** | Men v NwAy 4:22 and 4:32 (f1-c19f-10, 11) | NwAy's eight are in Men's base from 2:48. At 3:48 four go to the back door and four stay at the front. The build ends the record there and makes two new ones, which then join into one record of "1 to 8" running to 11:02. He marked the split of four "correct" from 4:22, when the front four are driven out | **The whole team's record lasts while all its living players are still on that ground,** at one door or two. It ends when a part leaves, is routed or dies; those still there are a record from that second. No name is needed |

### The readers' roots
| Root | Rows | What shows |
|---|---|---|
| **R1. Where a play starts: from the leaving or from the crossing** | hold v RACK 7:00, 12:58, 24:40 (f1-d492-19, 35, 61); HC v cope 0:20 (f1-3d0f-3); Men v NwAy 0:38 (f1-c19f-4) | The same players, on the same split, with a start 2 to 12 s away from the window. hold v RACK 7:00: the 8 Monk and Air Ele walk off the stand between 6:44 and 6:52; the old record read their leaving as 5:31, which the reader threw away and told the play from the crossing at 7:00; the new record reads 6:45 and the play starts at 6:48 |
| **R2. The play readers choose a record by its `kind` and read the name by the second** | hold v Men 4:52 and 5:42 (f1-b870-14, 17: the numbers play "from players split elsewhere" is gone); Dz v Team 3:58 and Men v NwAy 11:56 in run 2 only (f1-15a2-6, f1-c19f-27) | This is also why run 2 loses 304 split plays against run 1 though no record moves. The builder said so; it is the step after the next |
| Not traced | HC v cope 3:23 (f1-3d0f-18, a flag play) | The builder traces it in the next step |

**On R1:** the five rows are start-window checks made by the engine, not his words. Each play is the same play he marked correct. Whether a split is told from when it walks off or from when it crosses is a reader's choice, and it is left for the readers' step. I do not ask for the key to be changed now.

## 2. The next builder step (one Fable builder step, on `r8-cut`)

**Coverage-grid row:** "Splits and their answer".

**What is built: the record is one group.** Only `_cut` and `_attempts_cut` change.
1. **C1:** a linked part is on the other team's ground when more than half of it is; the field test (`MEET_R`) and the back-line clause then apply to the part.
2. **C2:** a record divides. A member not merged with the rest of the record and standing at another door or place for 12 s leaves it; still away, he is a new record ("divided from" names the old one). Where newcomers outnumber those there, the record is theirs from their arrival, and the one or two who were there join it.
3. **C3:** the whole team's record lasts while every living player is on that ground. It ends when a part leaves, is routed or dies. Those still there are a record from that second.
4. **Trace** HC v cope 3:23 (f1-3d0f-18).
5. **Nothing else.** No reader is touched. No leaving time is tuned. No rule or cut-off is added for a row (R-465).

**What must hold, on run 1 (the new cut with the old name):**
- **Switch off:** r8-monks exactly, 7,040 plays, 322 and 0.
- **These six rows pass:** Men v hold 0:48, 4:16 and 10:40; Men v RACK 3:42; Men v NwAy 4:22 and 4:32. Men v hold 10:40 must be told as five by the back door, and p5-8 met with the play there.
- **No row passes now and fails after.** The eight left (five of R1, hold v Men 4:52 and 5:42, HC v cope 3:23) may still fail; each is reported with its start, its players and its end beside r8-monks'.
- **Set p5:** run 1's six kept.
- **Run 1 against run 2, records:** the same but for `kind` and `label_spans`, as now.
- **Records are groups:** the count of records whose members are not all merged with one another for more than 12 s is reported, before and after. It should fall to near nothing.

**What the builder hands in:** the commit on GitHub; both runs' scores; the six rows' records, old and new; the eight left, as above; the counts by kind; the records count just named; the trace of f1-3d0f-18.

**The step after (not now): the readers.** `split_plays` and `push_plays` take a play from the record, never from `kind` by the second, and the eight that need no name stop reading it. Its test: run 2 against run 1, no play differs in start, end or players. R1 is settled there.

## 3. The stop
- Round 8 has now spent four mends on the old name and one build on the new cut. His words were that the work is stuck on this.
- **If the next step leaves any of the six rows failing, or breaks a row that passes now, step 4 stops for round 8.** Round 8 then closes on r8-monks' cut (322 and 0), with his order of the name stored as a label beside each play and the monks on every fight, and the cut goes to round 9's list with what was learnt.
- If the six pass, the readers' step follows and the checkpoint has the cut in it.

## 4. Questions 1 and 2
- **Question 1 (Men v RACK 12:32 to 12:56) is withdrawn.** The row passes in both runs. The record is the Ranger's from 11:00, with the 7 Monk a member from 12:48 and the Hammer from 12:58; his answer would change the word on it from 12:52 and nothing else. R-1131 and R-1132 stand as he ruled them.
- **Question 2 (HC v cope 1:48 to 2:04) is withdrawn.** By place, the three at cope's front door are members of the Ranger's record from 1:48 in both runs, and his marks at 0:46 and 2:08 pass. Only the word differs.
- Both plays go on the checkpoint's marking list, each with its replay link and time, to be marked on the report and not asked in the chat.

## 5. The standing check of earlier rulings
- **R-1124 (3), "a player is on the split from when he arrives",** was read by me as "every newcomer joins the record that is there". His marks say otherwise where five come to where one stands (Men v hold 10:40: a split of five by the back door). Mended in C2; no question, the mark settles it.
- **R-421** (a split that divides is a new decision) was left out of read 2's design. Back in, in C2.
- **Nothing in his rulings is holding this back.** The three roots are my design's.

## Decided by Claude (his to overrule)
- The cut's roots are mended before the readers are touched.
- A linked part is judged as a part; a record divides; the whole team's record lasts while all its living are on that ground.
- Where newcomers outnumber those there, the record is the newcomers'.
- The five start-window rows are left for the readers' step, and the key is not changed now.
- Questions 1 and 2 withdrawn; both plays to the marking list.
- The stop of section 3.

## Not done
- The twenty sampled plays were not read against their positions.
- Three of the fourteen roots rest on the builder's reading and the records, not on a print I read: Men v NwAy 4:22 and 4:32 (C3), and hold v Men 4:52 and 5:42 (R2).
- No count of how many records C2 and C3 will change; the builder's count is the first.

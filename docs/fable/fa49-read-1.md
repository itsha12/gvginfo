# Fable Analysis 49, read 1: the hypotheses lead's batch 1 (13 Dec)

Nothing built, nothing on GitHub. Main at e70f5188. One read-only recount was run (script and output in `fa49-read-1/` beside this file).

**The four things that matter most:**
1. **The old results stand.** All five reruns hold on today's engine. The rebuild of the fights and the main team moved two of them by a handful of cases and three not at all.
2. **Test TA is not filed. It has a fault that turns one of its results round.** The lead left out every stay during which the staying team lost a player. So its stays could not show a death in their first 45 seconds, and running again looked as if it cost deaths. With those stays kept, running again at once shows **fewer** own deaths (about a quarter of a player in the minute), as H29 and T1 found. There is no disagreement with T1 on flags either. Nothing here needs his word.
3. **Test TB stands as far as it goes, and is not finished.** Answering a split of two or three with fewer than came loses more pit NPCs. It is not filed until the main fight is held alike and its cases are read.
4. **Nothing in this batch becomes an engine reading. Nothing goes to him to answer.** The five mended wordings join round 8, after one change to the third.

## 1. The five reruns

**Do the old results stand? Yes, all five.**

| Result | Before the rebuild | Today | Stands? |
|---|---|---|---|
| A runner out inside 10 s of their cap, against 10 to 20 s (R-1057) | flag lead +7.3 s at two minutes, +10.3 s at four; no cost in own deaths | the same | Yes |
| After our cap with their flag on its way, run again at once (H29) | 0.44 fewer own deaths in the minute; our flag in before their boost 34 points more often | the same | Yes |
| One or two helpers for a pushed runner (H32) | the runner dies 11 points less often; his flag gets in 13 points more often | 11 and 13 | Yes |
| A res in the fight with the base res over 60 s off (H33) | +0.29 kills in the minute; 0.25 fewer own deaths | +0.29 and 0.24 | Yes |
| A spike on a player on death penalty (H2) | killed 11, 17 and 29 points more often at -1 to -15%, -16 to -30% and below -30% | the same | Yes |

**Was each rerun fair? Fair for the question asked, with three limits.**

- **What it is.** The lead did not run the old test kits again. It read the engine's own stored record of each result from two full runs, one before the rebuild and one after, over the same 1,010 counted games. That answers "did the rebuild change what the engine stores for these results". It did not.
- **Limit 1: the sizes are not the filed sizes.** The lead held fewer things alike than the old tests did. So its figures are larger than the filed ones (H33 +0.29 against +0.21; H29 0.44 against 0.27; H2 17 and 29 against 11 and 19). The direction holds. **The filed sizes stay the ones of record.**
- **Limit 2: one line of the hand-in must not be passed on.** It says that on H29 "the kills staying is meant to buy show" (staying, 0.22 more kills in the minute). The old test held the team's state alike and found they do not show. The rerun did not hold the fight alike, and a team stays when it is winning the fight. The filed line stands until a cut with the fight held says otherwise (batch 2, with TA).
- **Limit 3: the sample was the five least exposed.** These five read flag runs, a res and a spike. None reads which fight a player is in. The result that does is the damage-to-monk ratio (H41 and T2), and the record of decisions is built on it. It should be run again on today's fights. Added to batch 2.
- **Three hits or more helpers for a pushed runner:** "three or more helpers lose more helpers" is +0.15, at the edge of what shuffled labels give (0.18). Read as leans on this cut. The filed line is unchanged.
- **Cases:** none read for the reruns. Agreed: the filed pages carry them, and no pool changed.

## 2. The five mended wordings (`r9-hyp-mend` 518bdeb0)

| Result | New words right? |
|---|---|
| The res and fakes (H46) | **Yes.** Matches the filed result: an Aegis on the player resing, 26 points fewer interrupted; a real cast after fakes interrupted 8 points more often; the last-interrupt case too few. |
| The res on the Aegis monk (H42) | **Yes.** No difference per cast (41 against 43%). |
| The runner after their cap (H31) | **Words yes. One field no** (below). |
| Dying again on death penalty (H12) | **Yes, and the lead is right about "+0.06".** The filed table gives +0.15 (+0.06 to +0.23) for -1 to -15%. The +0.06 is the bottom of that range, and also the figure for -16 to -30% (307 against 67, too few). Fable Analysis 46's "a later table gives about +0.06" was a misread. The size stays +0.15. |
| The ratio at a split (H41) | **Yes.** Holds at our split (+0.22 kills a minute) and defending (+0.39). |

**The one change, on H31.** The lead also changed which call the engine stores as the better one: from "a runner out within 15 s" to "a runner out by 45 s". The words beside it say, correctly, that the cost sits with teams that had nobody out by 45 s "and whether those could run is not read". A call cannot be stored as better against teams that may not have been able to run (R-1014, R-1017: "could have" is not "should have"). **Decided: H31 stores no better call.** Its three bands stay as facts. His line (inside 10 s, on flag lead, R-1057) is stored beside it and is the one that names a call. One count is owed before H31 can name one again: of the caps with nobody out by 45 s, how many pass R-1014's three tests (someone to run, a flag to run, time), and H31 cut again on those.

**Does the branch join round 8 or the next round? Round 8,** on three conditions:
1. The H31 change above is made first (two lines in `tested.py`).
2. It merges before step I's run of the 82 games and the trial. I checked: it merges into `round-8` 94209039 with no conflict.
3. Step I's comparison names its keys as allowed to differ. They are not small in count: the ratio's words sit on every fight, so 3,807 of 7,039 development plays differ in that one stored field (`facts.ratio.hyp`). Outside the plays: the stored words of H46, H12 and H31, and H31's two fields.

If step I's trial has already started when this is read, the branch joins the next round. Round 8 is not held for it.

**Still owed in documents (Opus, small):** ENGINE_NOTES section 46; the test queue's row for the five faults still says "about +0.06" for H12; any page that gives H31's better call as "within 15 s".

## 3. TA and TB against the checklist

### TA: the wait after our cap against running again

| Checklist item | TA |
|---|---|
| Count first | Done: 3,260 runs, 1,503 stays, 762 matches |
| Fair comparison (the other choice in the same spot) | **Fails.** See the fault below |
| Fight held alike | **Not done** (only kills ahead and the opening). Said by the lead |
| Inside one match | Not done |
| Shuffled-label run | Done |
| Windows from the same moment | Yes, from the cap |
| Definitions fixed before the data | Yes |
| Cases read | Listed, **not read** |
| Four verdicts only | Yes |
| Selection said | Yes |

**The fault.** A stay was left out if the wait "ended on a death on its side". The engine's record ends a wait at the staying team's first death. So every stay in which the team lost a player before running was dropped: 550 of 2,053. A stay was therefore kept only if nobody died. That is choosing cases by their result. In the band 1.0 to 1.5 flags up, the kept stays show 0.01 own deaths in the minute, which no group of teams does.

**What it shows with those stays kept** (my recount on the lead's own extract; same cells, same ranges; `fa49-read-1/ta_check.txt`). Running again within 10 s of our cap, against no set-off within 45 s, all leads:

| Result | As the lead filed it | With the dropped stays kept |
|---|---|---|
| Own deaths in 60 s | +0.11 (running costs deaths) | **-0.26** (-0.31 to -0.22): running has fewer |
| Own deaths in 90 s | +0.15 | **-0.33** (-0.40 to -0.28) |
| Kills in 60 s | -0.43 | -0.33 (-0.38 to -0.29) |
| Our caps less theirs in 2 minutes | not cut | **+0.13** (+0.11 to +0.15) |
| Our caps less theirs in 4 minutes | -0.00 | +0.03 (+0.01 to +0.05), at the edge of nothing |

The same holds in each band of the lead. A double run and a set-off in the 10 s after the cap read alike.

**So, on the lead's three open points:**

- **TA's "no difference on caps" against T1's "+0.30 flags": no word of his is needed.** They do not disagree. T1 found +0.30 flags at two minutes and +0.09 at four, "does not show". TA counted only at four minutes. At two minutes TA shows it too (+0.13 caps). The measures differ (T1 used his flag tally, which counts a flag on its way; TA counted caps), so the sizes differ. The next cut reads his tally at two and four minutes beside the caps.
- **The kills** are the same open question as on H29: staying shows about a third of a kill more in the minute, with the fight not held alike. Teams stay when they are winning the fight. Leans at most, until the fight is held.
- **His 1.5-flag turn: the test could not see it, and "teams 1.5 up almost never cap again" is wrong.** His tally at the second of a cap almost never passes 1.5: the cap makes the stand ours (one flag), and anything more needs our next flag already well on its way with theirs still at home. Of 7,034 caps, 1,185 sit at exactly 1.0 and 68 at 1.5. So a band "1.5 or more at our cap" is empty by how the tally works. T1 met the same wall ("1.3 or more too few"). **Not a question for him yet.** First a count (batch 2): the lead a team reaches during the run that follows, and at caps of 1.0 exactly (their flag still at home) and 1.1 to 1.5, running again against staying. If his turn still cannot be placed after that, the question to him is what he counts as "1.5 flags up", with the count in front of him.

**TA's verdicts as filed are withdrawn.** What stands from it: on today's record of decisions, with the fault removed, running again at once agrees with H29 and T1 on deaths and on flags at two minutes. That is a check passed, not a new result.

### TB: who answers a split of two or three

| Checklist item | TB |
|---|---|
| Count first | Done: 1,122 answers, 506 matches |
| Fair comparison | Yes: each smaller answer against "as many or more", at a split of the same size |
| Fight held alike | **Not done** (only the split's size) |
| Inside one match | Not done |
| Shuffled-label run | Done |
| Windows from the same moment | Yes, 90 s from the split's arrival |
| Cases read | Listed, **not read** |
| Four verdicts only | Yes; one row is graded too high (below) |
| Selection said | Yes |

**What stands, provisionally.** Against a split of two or three, pit NPCs lost in 90 s, compared with sending as many or more:
- nobody: +0.64 (holds);
- the 8 Monk alone: +0.35 (holds);
- fewer than came, two or more: +0.25 (holds);
- one other player alone: +0.24, **leans, not holds**. Its range (+0.09 to +0.45) reaches below what shuffled labels give (0.14).

No answer kills more of the split. Deaths at the main fight show no difference for any answer.

**Why it is not filed yet.** A team sends few when its main fight needs the players. So the main fight has to be held alike (who is winning it, players alive each side) before "no difference in main-fight deaths" means anything. The kills at the main fight are missing, and they are the whole reason a team sends few. And nobody has read a case. This agrees with H24 and H56 as filed; it does not yet move H24 from leans to holds.

### 317 and 5 against 322 and 0

Settled, nothing to look into. Fable Analysis 47's read (section 2) explains it: on 12 December his set-5 marks on who defends a split were written as firm checks into five Classic rows, and the engine has not yet been rebuilt to pass them. The lead's score on main's own engine names exactly those five rows (f1-45cf-11, f1-572c-23, f1-d492-64, f1-3d0f-13, f1-15a2-24). That is the run Fable Analysis 47 said it had reasoned and not made. HANDOFF's "322 and 0" is out of date and should read 317 and 5, the five owed by the defence.

## 4. What becomes an engine reading, and batch 2's order

**Engine readings from this batch: none.** The reruns confirm what is stored. TA is withdrawn. TB is unfinished. The only engine change is the mended words (section 2).

**Batch 2, in this order** (changed from the brief the batch 2 lead holds):

1. **TB, finished.** Add: kills at the main fight in 90 s; the main fight held alike (the deaths model's state in thirds, players alive each side, the minute); inside one match where a team answered both ways; the 8 Monk alone against one other player alone, directly (H25's question); ten cases a side read against the replay.
2. **TA, cut again.** It is released now, on these terms:
   - A stay is told by the set-off only (none within 45 s). **No case is dropped for what happened after the cap.** A death, a boost, the lead going: none of these removes a stay.
   - Held alike: the fight state in thirds, players alive each side, the minute, kills ahead.
   - Results: his flag tally (R-408) at two and four minutes, and caps beside it; own deaths and kills at 60 and 90 s; their boosts.
   - Double runs apart from a set-off in the 10 s after the cap. The 10 to 45 s band shown, not left out.
   - The count for his 1.5-flag turn described in section 3.
   - Inside one match. Ten cases a side, read.
   - The same cut settles H29's kills.
3. **The ratio on today's fights.** T2's main figure (the ratio met less not met, kills a minute at the main fight, numbers held) run again on round 7's record. It is the one filed result most exposed to the rebuild.
4. **H10** (two of their damage dealers dead: stay about 45 s, then run on a damage dealer). Count first.
5. **H16** (a snare on our side stops their flags). Count first.
6. If room: the count H31 needs (section 2).

Then the commentary tests and the never-tested ones, as the lead's handover has them.

**Two rules for every batch from here,** both from this read:
- No case is ever left out by something that happens after the choice.
- The cases are read before the hand-in, not listed for someone else. A verdict whose cases were not read is marked "cases not read" in its own line.

**Also owed (Opus, small, any time):** a table from gvg.report's report ids to Tolkano match ids, so a case can go to him with a link he can open at the time. Until it exists no case from these tests goes to him.

## 5. What goes to Denning

**Nothing to answer. No question.** By R-1027 this read goes to him as a link with one line. If the co-ordinator wants the result itself in the chat, these are the words:

> The hypotheses are running again. First check: do the results from early December still hold now that the engine's fights and main team have been rebuilt? Five were run again and all five hold, unchanged or nearly:
> - a runner out inside 10 seconds of their cap gives a better flag lead than one at 10 to 20 seconds, at no cost in deaths;
> - after our cap with their flag on its way, running again at once costs fewer deaths than staying, and our flag is in before their boost far more often;
> - one or two helpers save a pushed runner;
> - a res in the fight is worth kills when the base res is over a minute off;
> - a spike on a player on death penalty kills more often, more so the heavier it is.
>
> Two new tests were started and neither is ready for you. The five stored wordings that were wrong have been mended and go in with round 8.

**Not sent to him:** TA's or TB's figures (one withdrawn, one unfinished); any case (no Tolkano links, none read); any sentence for a report.

## 6. Decided by Claude in this read (R-899)

- The filed sizes of the five rerun results stay the sizes of record; the reruns' larger figures are not filed.
- H31 stores no better call until "could run" is counted on the teams with nobody out by 45 s.
- `r9-hyp-mend` joins round 8 after that change, if step I's trial has not started; otherwise the next round.
- TA's filed verdicts are withdrawn; its re-cut is released on the terms in section 4.
- "One other player alone" in TB is leans, not holds.
- Batch 2's order as in section 4.
- The two rules for every batch (no case dropped by a later event; cases read before hand-in). Proposed for WORKFLOW's checklist, under "Windows counted from the same moment": "No case is left out by anything that happens after the choice."
- Proposed line for the wrong-turns list: "13 Dec 2026 | Test TA: stays in which the staying team lost a player were left out as 'not a chosen stay', so staying could show no deaths and running again read as costing deaths | cases chosen by their result | A case is in or out by what was true at the choice, never by what followed."

## 7. Not checked

- No case was read against a replay, by the lead or by me.
- My recount uses the lead's extract of round 7's plays and its own cells. It removes the one fault; it does not hold the fight alike. Its figures are a check on TA, not results to file.
- `docs/opus/hypotheses-12.md`: I read its headings and every verdict line against DIRECTION's record (they agree), not its 952 lines.
- The mended words of H42 and H46 were checked against DIRECTION's record and H12 against `hypotheses-2.md`'s table; `hypotheses-6.md` and `-7.md` were not opened.
- Whether step I's trial has started: the co-ordinator knows; I saw none running on GitHub at the time of this read.
- R-408's own text on how the tally is built was not read; the claim about 1.5 at a cap rests on the code's comment and the count of 7,034 caps.
- No second Fable session has read this cold.

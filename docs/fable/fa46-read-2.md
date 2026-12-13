# Fable Analysis 46, read 2: what happened to the hypotheses (12 Dec, night)

Nothing built, nothing on GitHub. Main at 584d1411.

## The short answer

- **You are right, and the question is the right one.** The hypotheses were the most effective work in this project, and they have not been worked on since 6 and 7 December.
- **Nobody decided to stop them.** They were paused on 5 December at your word, until set 2 was marked. Set 2's tests were read on 6 December. On 7 December the work turned to building the engine's record of decisions, so that later tests could be run on it. On 8 December that turned into the main team, for five days. The queue of tests waiting has not been touched since 7 December.
- **What was done:** 61 numbered hypotheses in four days (3 to 6 December). 37 hold, 4 lean, 6 show no difference, 1 runs the other way, 7 have too few cases, 1 was withdrawn, 11 were never tested, and 5 were counts with no verdict.
- **What is in the engine:** about 25 of them are stored as facts beside each match. No play reads them, and I did not find a line of a report that shows one.
- **They are not a side track.** "What teams usually get from each call" is step 7 of the road I gave you earlier tonight, and the hypotheses are that step. My first read did not name them, and it should have.
- **What I recommend:** testing starts again now, beside the build, led by one Opus builder. It touches no engine file, so it holds nothing up. One question for you at the end, about where new hypotheses come from.

## Is the question right?

Yes. It also finds a gap in my own first read. I listed "what teams usually get, stored on each decision" as a step not started. Most of it is started: it is the hypotheses. What is not started is joining them to the decisions of a match.

## What I read

DIRECTION's record of every test, the test queue, your words of 4 to 12 December, and where the engine stores and reads the results. A subagent read all eleven hypothesis files and the five result pages and built the ledger below; I checked its counts against DIRECTION's record but did not re-read each of the eleven files myself.

## 1. What happened, in order

**3 to 5 December: H1 to H48.** Each was a line of yours: a situation, a choice, and a result that can be seen in the match (a kill, a death, the flag in). Each was tested on every case in the counted games, with the fight held alike.

**5 December: your pause.** "After this round, I think I should mark set 2 before we carry on."

**5 and 6 December: set 2 marked, H49 to H61 tested and read.**

**6 and 7 December: about twenty follow-up tests** (the runner inside 10 seconds, the res with "free to choose", the damage-to-monk ratio again), and the first tests drawn from your commentary.

**7 December: the turn.** You wrote that flags, double runs and splits are played to get a player advantage or the damage-to-monk ratio needed to kill: "such a fundamental concept and the main reason behind the vast majority of decisions we make". From that, the engine was to store every decision of a match with the numbers in each fight (rounds 4 and 5). Seven commentary tests were written into the queue as "wait for round 4". Round 4 landed. I did not find that those seven were ever run.

**8 December on: the main team.** Round 6 found that the fights and the main team had to be rebuilt first. Rounds 6, 7 and 8 did that. No hypothesis has been tested since.

**So the decision that moved the work away was not one decision.** It was "build the record first, then test on it" (7 December, ours), followed by a build that never came back to the tests. Nothing was put to you about stopping them.

### The ledger

| Result | Count | Examples in GvG terms |
|---|---|---|
| **Holds** | 37 (17 of them with a part that did not hold) | A spike on a player at -16% or worse kills 11 to 19 points more often. After our cap with their flag on its way, run again: staying costs a quarter of a player in the minute and the kills it is meant to buy do not show. A runner out inside 10 s of their cap gives a better flag lead at no cost in kills or deaths. One or two helpers save a pushed runner; three or more lose a helper for no more flags. A res in the fight when the base res is over 60 s off is worth about a fifth of a kill. A lone attacker in the base: collapse with a snare, hold one against one without. A team's minutes with a death climb as its lower monk's energy falls: 22%, 28%, 35%, 45% by your bands. A res with an Aegis on the player resing is interrupted 26 points less often. A team held in its base that runs a flag through them loses the runner 12% against 5%. |
| **Leans** | 4 | Nobody or the 8 Monk alone answering a split of two or three loses more pit NPCs. |
| **No difference** | 6 | Keeping our runner home when their split is on our NPCs saves no NPCs. A long numbers disadvantage does not drain the down team's monks for that alone. |
| **The other way** | 1 | A main group down by its own split is not shown to die if it stays; a chosen fall back leans to more deaths. |
| **Too few cases** | 7 | Waiting for resed players after a base res (teams almost never wait). A flag in hand capped first. |
| **Withdrawn** | 1 | "A bad day is long slides." |
| **Counts, no verdict** | 5 | How a level game is lost (mostly the losing team's own deaths, one or two at a time). |
| **Never tested** | 11 | Below. |

**Never tested, and still queued:** two of their damage dealers dead, stay about 45 s then run on a damage dealer (H10); the monk as the target when their backline is dry (H13); the opening, a flag held at the stand on an attacker against a caster, and cap second and send a player back (H15, H17); a snare on our side stops their flags (H16); a flag held in hand and capped just before their boost (H26); up on flags with the group behind the runner outnumbered (H27); pinned with our split taking NPCs, sit or run (H28); a snared, hexed player at low health dies with no spike (H3b). Two numbers, H20 and H23, were never written.

**Also waiting:** the seven commentary tests of 7 December; the test of our own split's pace and leaving, which waited for your set 3 marks (you marked six on 10 December; they were read for engine faults, not turned into tests); and your question of 11 December, "Are any hypothesis from the commentary going into round 7? Or ... round 8?". I did not find that any from the HC v Men commentary were tested.

## 2. Are they still being built? What is in the engine, and does a report read it?

**Not being built.** The last change to a hypothesis page is 5 December; to the test queue, 7 December.

**In the engine today,** stored beside every match: about 25 of the hypotheses, in three rounds built on 5 and 6 December. In GvG terms: the answer to a split and who made it; pushing in for NPCs by their base res clock; the res in the fight against the base res; death penalty on a target and on a runner; running again after our cap; help sent to a pushed runner; their monks' energy when we are up; the runner's delay after their cap; every kill attempt with its saves, its target's state and whether the attackers were hindered; the monks' energy bands; a held team's runs; four or fewer alive and where they stand.

**Read by:** no play. They sit beside the plays. One count from 6 December says the engine's output carried a tested call on 35% of the decisions in the development games. I did not find a report line that shows one, and I did not open the report's own code to be sure.

**One line descends from them directly.** The damage-to-monk ratio (H41: holds at the main fight, at a split, and when their monks are drawn to our split) is what the record of decisions stores for every fight. So the record tonight's test scored against your commentary is the hypotheses' own child.

**Five faults found in what is stored.** The words the engine stores for five results do not match the filed result:
- the res and fakes: stored as "a fake that draws their interrupt lets the real cast through"; the test found a real cast after fakes is interrupted 8 points *more* often;
- the res on the Aegis monk: stored as holds; the test found no difference per cast;
- the runner after their cap: stored as "within 15 s"; the later test found inside 15 s and 15 to 45 s the same on that measure, and your own line (inside 10 s, on flag lead) is the one that holds;
- dying again on death penalty: stored as "-15% or worse, +0.15"; it holds only for -1% to -15%, and a later table gives about +0.06;
- the ratio at a split: stored as leans; the last test says holds.

Nothing reads these words yet, so no report is wrong. They must be mended before anything does. Also, the result pages for H49 to H61 were never put in the repository; their only record is two paragraphs in DIRECTION.

## 3. Were they the most effective thing done? Yes.

| | The hypotheses (3 to 6 Dec) | The main team and splits (8 to 12 Dec) | The record of decisions (7 Dec, round 5) |
|---|---|---|---|
| Time | Four days | Five days | About two days |
| What came out | 37 results that hold, each a line you could read, check and correct | The engine's splits agree with 317 to 322 of your marked rows | Every flag run, wait, split and answer of a match, with the numbers in each fight |
| What a report gains | "Teams in this spot usually get X": the third part of your aim, directly | Splits told where you see them. No new knowledge | Where in this match a call was made: 12 of your 33 calls held, 12 partly |
| Your part | Short. You corrected several in a sentence and were right each time (the 8 Monk's flag, the runner inside 10 s, monk efficiency) | Thirteen rulings in a day and three marking sets | None yet |
| Wrong turns | About 27 on our list, most caught within a day by a count | About 25, several lasting days | A handful |

**Why they worked better.** Each started from your sentence, had a result that can be counted, and was read within hours. When one was wrong, the count showed it or you said why. The main-team work had none of that: a word has no result to count.

**What must be said against them, honestly.**
- 17 of the 37 "holds" have a part that did not hold. About 20 are clean.
- They are averages over all teams. A result that holds says what teams usually get. It is a reading, not advice for one team in one match, until the held-out test shows it gains on games it has not seen.
- Several were first filed wrong and corrected later, some by you. The five stored faults above are of the same kind.
- By themselves they cannot make a report. They need the engine to find the moment in a match where the call was made. That is what the record of decisions is for.

So the two belong together. The hypotheses say what is usually right. The record says where this team made the call. The mistake was to stop the first while building the second.

## 4. Where they belong, and what a restart takes

**In the road of read 1: step 7 is theirs,** and it should not wait for steps 3 to 6. Tests are prints run outside the engine's files, so they run beside any build and hold nothing up.

**Who leads.** One Opus builder leads the testing and Fable reads each batch, as you ruled on 4 December (R-1039). That worked and nothing replaced it.

**What a restart does, in order.**
1. **Mend and file** (small, Opus): the five stored faults; the missing result pages for H49 to H61; the test queue brought up to date.
2. **The tests that pair with decisions the record already holds well.** These give a report something at once, because the engine can already find the moment:
   - the wait after our cap and the runner after theirs (hold). In HC v Men you called "run" five times while Men waited; the record has each wait and its length;
   - which player runs: the 8 Monk against a damage dealer (holds), and stay 45 s then run (H10, never tested);
   - help for a pushed runner (holds), and a snare on our side stopping their flags (H16, never tested);
   - who answers a split and with how many (leans and holds);
   - a res in the fight against the base res (holds). Your HC v Men call at 1:26, pull back and res at once, is this one, and the record has no decision for it yet.
3. **The seven commentary tests of 7 December and the nine never tested,** each first checked for whether the record can find its moment.
4. **New hypotheses** from your HC v Men calls and from the next thing you give (question below).

**What it gives a report.** For each decision the engine finds: what teams in that spot usually got from each choice, in kills, deaths, flags and NPCs. No win points until the price is fitted (R-1055).

**What it does not replace.** Steps 3 to 5 of read 1 (mending the record of decisions and adding the kinds it lacks) still have to be done, or the results have no moment to attach to. It replaces nothing; it fills step 7 early.

**Not known.** Whether results from early December still stand on the engine as rebuilt since (the fights and the main team changed on 11 December). A sample of five should be run again first. And November's games showed some results fading; that was put down to the mix of builds and should be read again once the 111 new games are taken in.

## 5. For you

**Said, yours to overrule:** hypothesis testing starts again now beside the build, led by one Opus builder, beginning with the mends and the tests in step 2 above.

**Question 1. Where should the next hypotheses come from?**
- a) A commentary of a second match, when you have time. Each call you make becomes a hypothesis, and the same commentary is the test of whether the engine sees your decisions.
- b) A new set of blind situations to mark, as sets 1 and 2 were.
- c) Neither for now: work through the queue first (about twenty tests waiting).
- Recommendation: c now, then a. The queue is a few days of work and needs nothing from you. One commentary then serves both purposes.

## 6. Not checked

- The ledger's verdicts are a subagent's reading of the eleven files and DIRECTION. I checked the totals and a dozen rows against DIRECTION, not all 72.
- "37 hold" uses one word for each hypothesis; three labels (H7, H24, H60) are the nearest word, not the file's own.
- Whether the seven commentary tests of 7 December were run: I found no result, which is not proof there is none in a notes folder I did not read.
- Whether the report's own code shows a tested call anywhere.
- Whether your HC v Men commentary produced any written hypotheses.
- The count of wrong turns per stream is by my reading of the list's rows.
- No second Fable session has read this cold.

# Fable Analysis 27: digest of the second batch (7 December 2026)

Read: r5-C1, r5-C2, t6b-t10b, ten-moments-r4 (all 70), r5-12 with its pool, r5-14a, r5-15, r5-9 "(b)". Read against his words
(`his-words-2026-12-07.md`), not against the briefs. Scratch checks of mine: `fa27-c1chk/` (a.py, b.py, c.py), run on r5-C1's
own extraction.

## 1. The flag run: the effect is there. The count asked the wrong question, and the brief that asked it was mine

**His words:** "This is really something we need to see ... make sure we can figure out a way to see the effects."

**What was wrong with the count.** Two things, both from `brief-r5-counts.md` (mine), not from the builder:
1. It compared run seconds with the same teams' eight on eight seconds. Eight on eight seconds hold the hard fighting; run
   seconds are quieter for both teams. So both teams' kills fall, and "the runner's team dies less than at eight on eight"
   says only that.
2. It held the deaths model's fight state alike. That figure is a forecast of deaths in the next 10 s, read in the same
   seconds. Holding it holds away the very thing being measured.
A third point is the builder's caveat: the "one group" test dropped most run seconds. It is not needed for this question.

**The right question:** in the same seconds, which of the two teams loses players? Both teams share the quiet, the minute
and the place, so nothing has to be held.

**What it shows** (1,007 counted matches; all sixteen alive; nobody on a split or answering one; one runner out on one team;
no group test; 66,964 seconds in 832 matches; deaths at the main team, a minute; ranges from drawing whole matches again):

| | the team a body down loses | the other team loses | edge against the team a body down |
|---|---|---|---|
| all run seconds | 0.42 | 0.26 | +0.16 (+0.12 to +0.21); 474 deaths against 292 |
| first 10 s a body down | 0.38 | 0.35 | +0.03 (none) |
| 11 to 20 s | 0.48 | 0.22 | +0.27 |
| 21 to 40 s | 0.46 | 0.16 | +0.31 |
| over 40 s | 0.45 | 0.14 | +0.32 |
| a weapon character runs | 0.52 | 0.14 | +0.38 (+0.29 to +0.47) |
| a caster runs | 0.40 | 0.25 | +0.14 |
| its lower backline monk at 12 energy or under | 1.25 | 0.30 | +0.95 |
| 13 to 28 | 0.66 | 0.23 | +0.43 |
| 29 to 38 | 0.45 | 0.30 | +0.15 |
| 39 or over | 0.33 | 0.29 | +0.04 (none) |

- The same team in the same match (642 teams with 20 s of both): it loses 0.40 a minute a body down and 0.22 a body up.
- In the minute after a team goes a body down, it loses a player first 29% of the time; the other team 16% (1,598 stretches).
- Both runners out (seven on seven): 0.18 each way. Eight on eight: 0.49 each way.

**In his terms.** Every part of what he said shows:
- A short run costs nothing: no edge in the first 10 s. "Briefly give up a player advantage."
- A long one does: from about 10 s on, the team with eight kills three for one. That is the sit at eight on seven.
- Running on a weapon character costs the most: his team almost stops killing (0.14). That is R-1086's offence side.
- "Two damage can kill one monk if his energy is low OR outnumbered": a body down with a monk at 12 or under, the team
  loses 1.25 a minute; with the monk at 39 or over, being a body down costs nothing.
- r5-C2 found the same from its side (inside one match the edge is +0.34, holds) and said so; the two builders agree.

**Not yet shown:** that many short runs wear a team down. By body-down seconds in the three minutes before: none +0.14, 1 to
45 s +0.25, over 45 s +0.04. It does not rise steadily; teams that run a lot are teams not under pressure. The energy band
is too coarse to see a drain inside one run (bands fall 2.2 a minute a body down against 2.0 a body up).
**One oddity to read by cases:** a backline monk running (5,792 s) goes the other way (edge −0.39): the runner's team kills
0.69. Likely a team already winning lets a monk run.

**To Denning:** this table and the five lines "in his terms", as it stands, with: it is a reading, not advice; kills only;
on round 4's who-is-away state. No question.

## 2. r5-C2: his examples beside the rates, and his three working answers

- **31% and 24% are both true.** 31% of two-second samples with a fight are kept; 24% of side-rows over every fight are on
  the kept main fight with hits. Different denominators.
- **The sound rule:** right to leave out splits; the "one group" part is not needed for the main team at eight on eight
  (read it from who is away, as in point 1). Small fights need the groups, so those rows wait for item 9.
- **A run's gain is read on the edge.** Yes. Decided: every rate in item 11's record is stored both ways with the edge.
- **R-1086 (weapon carrier): holds.** A body for defence (his team dies no more than with nobody carrying), out for offence
  (three with a carrier kill like two).
- **R-1088 (hybrid Ritualist): holds, and the line reads as four or fewer a side.** At five or six he defends only against
  two damage; at seven or eight not at all.
- **Example 8 (the 4v4 builds) leans the other way** on 52 matches: the 3-and-1 side kills 0.32, the 2.5-and-1.5 side 0.16.

**To Denning: page one of r5-C2.md as it stands** (his ten examples; he asked for it), with one question:

> **What "expected" means (R-1083, R-1089).** Five damage on three monks at eight on eight: each side kills 0.55 a minute and
> the edge is nought. A player up on the same terms: 0.68 against 0.11. So his instinct holds: lots of kills at eight on
> eight, and no advantage. Options: (a) "expected" is said of the edge: a kill is expected of a side only where it kills
> clearly more than it loses on those terms; even terms read "even: kills both ways"; (b) "expected" is said of the level
> (a side at 0.55 a minute is expected to kill), as round 4's labels do; (c) no word yet, both figures shown.
> Recommended: (a). It is his own reading of the tenth example, and point 1 shows the edge is where a run's effect is.
> The eight on eight rows do not depend on the groups; the small-fight rows (1 to 4, 8) are on today's groups and are
> counted again after item 9.

## 3. T6b and T10b

- **T6b (a kill puts us up, their res 30 s off, our flag at the spawn: run at once or not).** Running within 20 s leaves the
  team about a third of a flag better two minutes on; it costs about 0.7 kills and 0.45 of their pit NPCs in 90 s. Here the
  fight state is held at the kill, before the choice, so the hold is sound. **Yes: who holds the stand becomes the main
  hold** (a team on the stand cannot cap, R-482; 832 of the 932 "none" cases). On that hold the flag gain holds at two and
  four minutes and net kills are no different.
- **To Denning (a reading, not advice):** his call at Men v HC 6:33
  (https://gvg.report/report/faec428a-5b92-54d1-a28c-b79c7f27cfcf#map, HC kill Men's Monk 4 at 6:30, HC's Mes/A sets off at
  6:31): running at once is supported on flags; the price in kills and NPCs is real; which is worth more waits for the price.
- **T10b: his "behind" is the tally (R-408).** The holds reading knows how long a hold will last (hindsight) and has no size.
  What survives both: a split sent from behind loses more players than one sent from ahead; takes fewer NPCs than a level
  one; is fully collapsed on less often. "Splits less when behind": leans at most. No question for him.
- **The self-check (11 in 8 matches):** not round 4's code; round 3's trial holds the same eleven. Three causes, all item 9.

## 4. Round 4 may merge

I read all seventy against the events and positions given. **The stored state (each flag's standing, who is away and why,
the lead, the boost clocks) agrees with the replay in every one.** The faults are in three of the moment kinds, which no
report line uses:
- **Capped, nobody sent:** fires 10 s after a cap (the middle wait to a set-off is 26 s; his "10 s seems too quick"). In
  Men v BcS 17:18 (https://gvg.report/report/5e41030a-b85b-5b40-a7cd-e04ae6d49258#map) the engine's own state has Men's
  8 Monk going back at that second and the moment still says nobody sent: a set-off not read (it is read on 66% of runs)
  becomes "nobody", a blank turned into a no (R-460). It carries T1's verdict in the record.
- **Their runner set off, none of ours out:** wrong on "none of ours out" in 4 of 10: two at 0:00 of a match, hook v Crew
  22:02 (hook's Ritualist picked up at 22:01), hdm v TFS 1:45 (hdm's flag mid-relay on the ground).
- **Free, flag at home, no pickup:** NwAy v Men 11:53 has NwAy's Dervish going back; five of ten are a team holding the
  stand, which is the stay, not a missed pickup.
- Our cap with their flag not in, their boost inside 60 s, in hand at the stand, theirs on our ground: true in all ten
  each. They are clock facts, not decisions.

**Merge c43cd227.** Conditions: the three kinds above are marked not ready (R-496) and nothing reads them; no count of state
moments goes to him; they are replaced by item 12's decisions, not mended. R-1014 gets an engine function in item 12.

## 5. Item 12: the four answers, and step 2 goes

1. **Overlaps:** the whole window, overlaps named. No sharing out.
2. **Run again after our cap:** one record with both clocks. More: at our cap with the flag at home there is **one decision
   with three branches**: set off (the wait stored in seconds, not cut at 10), stay, could not. The stay is the long wait.
3. **Flag held in hand at the stand by the holder:** apart, a field on the flag run (the runner arrived and cannot cap),
   with the carrier's kind stored (R-1086). Not one of R-1085's three branches.
4. **Flag on the ground after our cap:** its own case with where it lies and who dropped it. Neither stay nor could not.
- r5-C1's three: a stay with the other team already down by deaths stays in, cut by the cause of the eight on seven
  (R-557); flag in hand is its own class; one stay a cap, with tries inside one lead spell linked (R-1087's "two moments").
- **Step 2:** build the record. Every field that needs only who is away is final; fields that need the fights groups are
  marked "on the old groups". Every decision stores point 1's figures: seconds a body down or up, deaths each way, each
  side's lower monk band at start and end, seconds into the stretch.

## 6. Item 14a: no new kind of play; two fields

The field holds (every hit names its target). But two of his three calls are about the terms (whose damage could go on a
lone monk), which is items 11 and 12. So: no moment kind. Item 11's record stores, each second and fight, how many dealers
are on each backline monk, by attacks and damage and by any act, with a 3 s hold, lengths not cut. That is the execution
side of a kill to make: the terms gave it; was the damage put on him. H16 is "two damage on the Warrior": the list in my
brief was wrong; correct it. r5-14a checks the extras' degen at hdm v Men 3:25 to 3:32 for the missing second dealer, then stops.

## 7. Item 15: a guard, not a test

Six strict of 36, every kind too few: the 79 calls cannot test a kind. `NAME_FIELDS` stands. What it gives is the list of
what is unread: 74 of 110 rows (every answer, carry and push call; most flag calls). Those are item 12's kinds. After item
12 the map is written again row by row, and a decision is matched by its window holding his second, the kind and the
branch, not by a start within 10 s (his calls come mid-state: 16 of 36 match a state begun earlier).

## 8. Item 9: (b) does not switch; three things first, in this order

The old reading passes his 323 rows and (b) fails 15, so the old grouping stays for every play (R-494). (b) is steadier but
no narrower (over 4,000 across: 14,152 against 15,626 old, 2,296 raw), so it has not yet done what it was for. No tuning.
1. **Dating.** R-350 and R-459 date a join from the arrival and R-464 a leaving from the walk away. Check (b) dates both
   that way. Five fails are a start moved 6 to 30 s.
2. **Where (b) contradicts his mark, his mark is the truth:** Men v hold 10:40 (five defending, (b) reads three), Men v
   RACK 15:20 (up 8 v 6 from kills, (b) reads down 3 v 5), hold v RACK 16:18 (two sides of one play no longer match).
   Hand in, for each, who stood where and who acted on whom at his second, and which step of (b) drops them.
3. **Width.** For the twenty longest stretches over 4,000: who the far member is and why he is still held.
- **The monk step:** narrowed to his casting range of a team mate in the fight, not FIGHT_LINK's 1,600 (Dz's Prot at his
  own base, 1,581 off, is not in a field fight). Count again.
- Nothing else waits on item 9: points 1 and 5 read the main team from who is away.

## What each builder does next

- **A fresh builder, "r5-runs"** (read-only; start from `fa27-c1chk/` and r5-C1's scripts; r5-C1's extraction, 170 MB, is in a
  scratch folder that is not kept: copy `...\854183201817\scratchpad\c1\out` somewhere durable first):
  1. point 1's table with ranges, inside one team-match, and by who runs crossed with monk band;
  2. the stay the same way: seconds at eight on seven inside stays by cause, the edge by seconds into it, who loses a
     player first, and what the other team did (ran seven on eight, gave the boost);
  3. a finer measure than kills: each side's monk energy by the second (the energy model) and damage taken, from set-off to
     return, against same-length windows of the same match with nobody out;
  4. the runner counted away only once he has left his main team (3 of 10 "away" runners were still at the stand);
  5. ten cases a side with links, the backline-monk runs among them.
- **r5-11b:** both rates and the edge in every cell; seconds into the state and each side's monk band as terms; main-team
  rows from who is away; point 6's two fields.
- **r5-12b:** step 2 as in point 5.
- **r5-9b:** point 8.
- **r5-14a:** the H16 degen check, then done. **r5-15, r4-join, r5-C1, r5-C2:** done.

## Decided by Claude this batch (for him to overrule)

The edge as the measure of a run; the stand as T6b's main hold; the tally as "behind" for splits; item 12's four answers and
the one decision at our cap; 14a as fields, not a kind; the monk step narrowed; item 15's window test after item 12.

## WRONG-TURNS, three lines to add (41 to 43)

41. A count held alike on the deaths model's fight state read in the same seconds: a forecast of the result held away the
    result (r5-C1; the brief was Fable Analysis 27's). Hold a forecast only from before the choice.
42. A run's cost was read as a level against eight on eight, not as the two teams against each other in the same seconds.
43. A group test was put on a question that needs only who is away, and dropped most of the seconds it was about.

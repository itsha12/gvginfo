# Denning's answers to the day review, and what follows for the build (7 December 2026)

From the spare Fable Analysis that wrote `day-review-2026-12-07.md`. He answered in that session. His words are
given whole in Part A (relay them whole to any Fable that builds from them). Part B is what he ruled, for RULINGS and
DEFINITIONS. Part C is what to build or change. Part D is what to save. Part E is what still waits on him: nothing in
Part E is built until he answers. Nothing in the repository was changed by this session.

## Part A. His words, whole

His words are kept whole on his machine (`.claude/discussion/denning-words/2026-12-07.md`), not in the repository (R-1026). Any Fable that builds from them gets them whole from the co-ordinator.

## Part B. What he ruled (for RULINGS, next number R-1072, and DEFINITIONS)

1. **An Assassin with weapon attacks, axe or dagger, is a weapon character** for R-1064 (out of the damage count while
   he carries the flag). Confirms the call as built (two or more attack skills of any kind); amends his earlier
   wording on R-1064's caster assassin.
2. **A side with no damage in a group never holds the job to kill there.** Narrows R-462. Confirms piece 1 as built.
3. **A Ritualist is told by his bar** (amends R-457): a spear Ritualist is one damage (and a weapon character under
   R-1064); a healing or protection Ritualist is one monk for his side and no damage; the common hybrid (Spirit Light
   Weapon, Bloodsong) is half a damage and half a monk. So counts go in halves.
4. **Every backline monk's energy pool is 62** (replaces round 4 piece 7's "his own single high on three or more
   samples"). His reason: a reading of 25 or 42 is a monk who never used a high set in that match.
5. **The pressure line is 55% of the player's maximum health at that moment** (amends R-1065's 60%). His reason: 325
   at the top end is a lot.
6. **R-1064 is "while he carries", by the second.** He calls piece 3's reading of the whole play from one second "a
   big miss", and reads hold v Men as Men carrying on weapon characters for very short stretches, handing off or
   dropping, and killing because of it.
7. **A double run** (amends R-472): the next flag run by a player other than the capper who sets off before the
   capper could have got back; "late" when he sets off after the cap. R-472's exclusion stays (a player home anyway,
   from a split or a base res, is no second runner).
8. **The usual defender where a team has no Mes/A can be the Word of Censure smite monk** (R-1068 as written).
9. **A state held 10 s is too short to be a moment.** No figure given. See Part C, 6.
10. **"Ahead on flags" and "gaining on flags" are two things.** Ahead is absolute (the tally, R-408). Gaining is "we
    are further ahead in our run than the other team is in theirs": not ahead, but the other team's lead is
    shrinking. His calls at Men v HC 9:49 and Crew v hook 3:45, and his chain calls in hdm v Men, were "gaining".
11. **How the kill ratio works (his description, to be worded as a definition once he has confirmed Part E, 1):**
    - Two damage on one monk at even numbers (a classic three on three) is not expected to kill.
    - Two damage on one monk does have a kill to make when the monk is low on energy, or when the monk's side is
      outnumbered in that fight (three on two).
    - Two monks hold three damage, even outnumbered three on two. One monk does not hold two damage outnumbered.
    - Five damage on three monks kills, and does often; much more so when the other side is a player down (their four
      damage and three monks against five and three).
    - A difference of 1.5 on each side (the 4v4 builds: 2.5 damage and 1.5 monks against three damage and one monk)
      is not the line but is close enough to give both a kill to make.
    - Both sides can have a kill to make at once (a split defended by a monk: four damage and three monks against
      five damage and two monks; a six-damage spike build). Then it is "kill them faster than they can kill us".
    - Damage defends in two ways: as defence itself (linebacking, defensive interrupts, blinds) and as offence (a team
      under pressure puts out less pressure).
    - **The flag game, splits and double runs are all ways to get a player advantage or the ratio.** A team runs,
      giving up a player for a short time each run, until its flag lead is large enough that it can stop running and
      keep eight; the other team must then fight seven on eight for a minute or more, or concede the boost. A team
      that does not defend a solo split gives up NPCs for a player advantage at the main fight.

## Part C. What to build or change

**Before round 4's trial (mends; none needs his word again):**
1. Piece 3 (`r4-3`) mended to count a weapon carrier out only for the seconds he carries: the job of a split or
   numbers play read over the play, not from its first or middle second. Trace the builder's note of a Men weapon
   carrier at Men v NwAy 4:22 to 11:16 (the carry record shows none). Show him the rows that still move, once.
   Then join, and swap the marked line in `situation.py` so the state and the plays tell an Assassin the same way.
2. Every backline monk's pool to 62 (`energy.py`, piece 7).
3. The dead field `in_main_team_at_end` (false on all 968 entries) dropped or mended.
4. The chain link "next flag late" not made for a team holding the stand through its own boost.
5. Ten stored moments of each kind read against the replay before the trial's counts are believed (only "free" has
   had this).
6. Moment lengths: 10 s is too short by his word. Measure, in the three commentary games, how long the states he
   called lasted, and set the length for "a job taken or lost" and "players on our ground" from that, not under 20 s.
   Report moments a match-minute beside his own calls a minute.

**The fifth round (before its switch is ever on):**
7. F2 at 55%, not 60%. Count again the deaths whose kind changes and the marked rows touched. Move the start of a
   death not kept under pressure from 225 to the same line (one line for "low").
8. One joined fifth-round branch on round 4, and one run of the development set with the switch on and off: F1 and F2
   together, and the count of round 4's "job held and no attempt" and "outnumbered and not leaving" moments both
   ways. The second and third rounds' tested sizes that read pressure records are run again at 55% before any is
   shown beside a play.

**The next round, at his word (Part E, 2). It moves plays.**
9. **The joining of players into fights, rebuilt at its root.** This is the gap round 4 left: the ratio is read at
   the right group only if the groups are right. First count how many seconds one "fight" spans two places a walk
   apart and how many plays would move. Test: the seven wrong-group calls (four still differ: Crew v hook 4:36,
   7:24, 7:41, 8:04), hdm v Men 4:15 and 5:53, and his marked rows (R-465, no new rule for one row).
10. Who is the splitting team when both teams have players at the other's door (Crew v hook 4:36, 5:00).
11. **The kill ratio once, as he described it** (Part B, 3 and 11): counts in halves; the kill to make read as a
    level from the measured kill rate by (damage less their monks, the player difference in the fight, the lower
    monk's energy band), not as one yes or no line; both sides able to hold it at once. R-1064 by the second is part
    of it. The plays that use the ratio move one time.
12. **The decisions read by the ratio they make** (his main point): for every flag run, double run, split and answer
    to a split, store what it did to the player count and the ratio in each fight and for how long, beside what it
    bought (flag lead, NPCs). New measurements, each to name its grid row:
    - the seconds a team is a player down for the flag, by run, and the other side's kills in them;
    - the moment a team ahead on flags stops running and keeps eight, and what the other team did (ran seven on
      eight, or gave up the boost), with the kills and the boost that followed. This replaces the "1.5 flags" bands
      of piece 4 with his own test: a lead large enough to hold them a player down for about a minute;
    - a split's answer by what it leaves on both sides (not defended: a player advantage at the main fight for
      NPCs; a monk sent: both sides a kill to make; a damage dealer sent: neither);
    - who carries the flag into a fight: a weapon character carrying where a hand-off to a Mesmer or a drop would
      have given his team the ratio (Part E, 3).
13. "Gaining on flags" stored beside the tally: each team's next flag, how far along its run, and whether the lead is
    shrinking. Scored on his eleven flag words (eight fit the tally; the two no reading explained fit "gaining").
14. Damage on one player; the missing kinds of moment (put to him first); the facts that read the largest group moved
    to the main team of R-335; fault B of the free moments.
15. The acceptance test made strict: a moment counts only on the same kind and the same players or group, in a
    tighter time; the rate at seconds he did not call printed beside it every time (today 85% against 74%); and the
    stored moments in his commentated minutes that he did not call, counted.

## Part D. What to save (none of it is on GitHub)

1. His 79 commentary calls as test rows (paraphrases with times): to `data/commentary/`.
2. The script that scores them (`accept.py`, in another session's temp scratchpad, which a restart can clear): to
   `tools/golden/`, never `tools/replay_analysis/`.
3. ENGINE_NOTES section 49 (round 4): a draft in the notes folder with stale figures (878 free moments, now 719; 5.00
   moments a match-minute, now 4.82; the count of real differences given as 10, 12 and 13). File it with the trial
   commit's figures.
4. HANDOFF: the State heading says the next ruling is R-1064; the register runs to R-1071 and the next is R-1072.
   "Open for Denning" pruned of what he answered today.
5. Part B as rulings in RULINGS, the amended rulings marked where they stand (R-457, R-462, R-472, R-1064, R-1065),
   and the lines replaced in DEFINITIONS.
6. `day-review-2026-12-07.md` and this note, if he wants them kept: they are in the notes folder only.

## Part E. What still waits on him (asked in the chat; nothing here is built until he answers)

1. The levels of "a kill to make" (expected; a chance; not expected) and whether both sides at 1.5 read as "a chance
   for both".
2. Whether the next round is items 9 to 15 in that order.
3. Whether "a weapon character carried the flag in where a hand-off or a drop was open" is a decision of its own (a
   new kind of moment), with no execution fault for the kill not made while he carries.
4. His marks on set 3.

## Part F. His answers to Part E (7 December, later the same chat)

Asked as set out in Part E, items 1 to 3. His words: "1. Go with your proposal. 2. Sure, as you recommend. 3. Sure,
as you recommend."

1. **The levels of "a kill to make" (ruled):** expected = two or more damage than their monks; a chance = 1.5 more,
   or one more against a lone monk whose side is outnumbered in that fight or who is low on energy; not expected =
   everything else. Both sides at 1.5 read "a chance for both". Counts in halves (Part B, 3).
2. **The next round (ruled):** Part C items 9 to 15 in that order: the joining of players into fights first, then who
   is the splitting team, then the ratio as he described it with the decisions read by the ratio they make.
3. **A weapon character carrying the flag in where a hand-off or a drop was open is a decision of its own** (a new
   kind of moment, ruled), and there is no execution fault for the kill not made while he carries.

Part E is closed but for his marks on set 3. Parts B and F go into RULINGS and DEFINITIONS together.

# Fable Analysis 29, read 13: the switch, the two piles, and Step 4's stop (9 December 2026)

Read whole: `rebuild-switch.md`, `rebuild-step4.md`, `rebuild-step4/failing_rows.md`; the first sixteen lines of
`rebuild-switch/losses_held.md`; the main-team design's sections 2, 3 and 5 again, word by word, against what I
specified in read 12. **Not read against the replay for this read:** any of the 27 rows, any of the piles. I say
below why I am not tracing the 27 yet.

## (a) The switch, the `_numbers` trace and the two piles

**The switch is on and nothing is mended in `_numbers` now.** 322 and 0, his two calls of a second holding, switch
off equal to main. Good.

**The trace.** On the branch as it stands, the loss at cope v hold 8:44 is the following's count (mend C's shape,
already written down), not `_numbers`. The trace under mend C found something else worth keeping: `_numbers`' own
twelve-second clause (a player away twelve seconds or less "has not left") goes on counting cope's Monk 4, who
did not step out and come back. He went to another fight and died in it. That is mend D's case inside `_numbers`:
a clause forgiving a player who never returned.

**One count, read only, before anything is built on it:** on the branch, how many numbers stretches does that
clause level out, or shorten below what is told, where the forgiven player is dead or in another told fight at
the end of his absence. If any told play changes, the clause is mended to its own words (away and **back**), with
322 and 0 as the floor. If none does, it is noted in ENGINE_NOTES and left.

**The piles.** By the same measure both ways: 114 situations gained, 89 lost. Of the lost, 55 are ones where the
told fight holds the difference and no play covers it. The head of that list has long ones: BcS v hook 10:56 to
12:52 (BcS down 4 v 8 at hook's pit, held 110 s), Apes v BcS 0:08 to 2:48 (held 160 s), hold v BcS 26:24 to 28:02
(held 96 s). A difference the told fight holds for two minutes and no numbers play over it is either told as
something else (a split, a team held in its base, a push on the Lord) or is a real hole. The list cannot say.

**For the builder, read only:** those three, each traced: what plays, of any kind, cover those seconds for that
team with the switch on and with it off, and why no numbers play does with it on. Then the 55 sorted by that
cause. I read ten of each pile against the replay once the causes are known; reading them blind would be reading
the list's measure, not the game.

## (b) Step 4's stop

### What the 27 rows show: my specification was wrong in one place, and the builder found it

The builder's three conclusions are right. I am not tracing the 27 rows yet, because two causes are already
plain from the hand-in and both are mine or the design's to correct; tracing rows before they are corrected would
be tracing my own error 27 times.

**1. The parts outside a fight are too fine, because I wrote "casting range" where the design did not.** The
design says: "Players in no fight are a part with those they stand with." In read 12 I turned that into "linked
through their own players at casting range", and listed it as decided by me. Measured: a player 1,300 from his
team with no enemy near becomes a part of his own (Men's Hammer, Ranger, Prot and Ritualist 2 at Men v hold 10:30
are four parts of one), and the judgement, which counts parts by size, then names a lone player or a fragment.

Read again, the design never found the old reach at fault. Its fault 1 is the flicker: "A player 1,400 to 1,600
from the rest is in the group one reading and out the next, and the name jumps". The cure for a flicker is the
twelve seconds of 4a and 4c, which the build has and which work (stretches under twelve seconds fall from 279 to
27). His rule of casting range is his rule for who is in a **fight**. Nothing he has said makes it the measure of
a team walking together.

**So, the builder's question 1:** outside a told fight, a team's players stand together by the reach `main_team`
has always used for it (`FIGHT_LINK`, chained among those in no fight), steadied by the twelve seconds of 4a. No
constant is added or changed. Inside a told fight, the fight is the part, as built.

**2. Errands were taken out of the parts but left in the counts.** The lines ask "all but two of the living
together", and a player walking back was still among the living, so a team with two players walking read as
divided. The design's step 2: a runner, a player walking back from the base res and a dead player "are not parts
to be judged". **Question 3: yes.** Errands are out of "the living" wherever a line counts players. The numbers
in the lines are not changed.

**Question 2: the judgement is not re-ordered, now or later.** The builder was right to feed the lines the new
parts in their own order. The design says so itself and I overlooked it: "The order of the lines in step 3 is the
judgement's order today, with one doubt", and that doubt was his question 1, which he answered as the engine has
it (R-1108). Read 12's "fixed order" is the order that is already there.

**The runner and the player walking back.** Reading a run from the split record loops, as the builder found. Do
not build a new reading of either. `main_team` today already tells the runner and the returning players from the
rest by its own special cases; those tests, as they stand, are what makes a player an errand here. If they cannot
be asked without the loop, say which and stop there.

### The next step for the builder

On `r6-rebuild`, `GVG_MAIN_BUILD` still off by default. One build, the two corrections together, since each is a
correction of the specification and not a new idea:
- outside a told fight, parts by `FIGHT_LINK` chained among players in no fight; everything else of 4a as built;
- errands out of the living in the lines' counts; the runner and the returner told by `main_team`'s own tests.

Then, in this order:
1. The score with both switches on, and every failing row with link and time.
2. The named tests again, as section 3 of the hand-in has them. The ones that must turn: Men v hold 10:30 to 11:08
   (the three who come by the front, never the five: R-560 in his own words); Men v HC 7:14 to 7:34; NwAy v hook
   0:04; hook's main team at situation 6 from 5:00 to 5:28 (the front group, not the three answering at the back
   door).
3. The name's moves and short stretches again, against 570 and 27, and 972 and 279.
4. **Question 4, which rows to trace:** whatever still fails after this. Trace by game, the game with the most
   rows first, starting from the first failing row in it: a main team named wrongly early in a game takes every
   split row after it. For each game, the first second the name differs from today's, which line made it, and
   which part it chose. Those traces come to me; I read each against the replay and say which are the build's
   and which are rows to put to him. Nothing is tuned to a row.

**Stop** on the score not improving on 295, or on any named test that is met today being lost (situation 6 for
Crew, 옷옷옷옷 v RACK 9:52, HC v Team, HC v cope).

One thing the first build already shows and should not be lost: 옷옷옷옷 v RACK 9:52 (R-506, a held base) now
reads as he ruled it, where the engine today flips to the six at 9:52.

## (c) For Denning

**Nothing.**

## Decided by Claude (his to overrule)

- Outside a told fight a team's players stand together by the reach the engine has always used; casting range is
  his measure of a fight, not of a team walking.
- Errands are out of the living in the judgement's counts.
- The judgement's lines keep their own order.
- The 27 rows are not traced until the two corrections are in.
- `_numbers`' twelve-second clause is mended to "away and back" only if the count shows a told play changes.

**For WRONG-TURNS, one line (mine):** "9 Dec 2026. Step 4's parts specified with 'linked at casting range' outside
a fight (Fable Analysis 29, read 12), where the design said 'those they stand with' and named the flicker, not
the reach, as the fault. Built: 27 passing rows failed. The same read asked for a 'fixed order' of his rulings
that the design says is the order already there. The rule: a specification written from a design quotes the
design's sentence beside each step, and says of every word it adds that it is added."

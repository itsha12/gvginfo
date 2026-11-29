# Draft: the register's long lines (R-871, item 2; Opus, 2026-11-29)

For Fable's check; nothing is in place. Cut from main's `docs/RULINGS.md` at f07d4f7 and `docs/ENGINE_NOTES.md` at a16ccea.

The rule (notes, section 34): a line keeps what he ruled, his words and every quote, the date, the figures put to him
and its marks; it ends "(Built: notes, section N.)". What is cut (how it was built, the counts found while building,
commits, tests) goes word for word to that reading's section, unless the section says the same already. No ruling is
renumbered and no quote changed. Opus's judgement on each is below; where a build part also held something put to
him, that sentence is kept in the line and named.

On "said already": a script compared each cut with every section, seven words at a time. No cut is found in its
section word for word (the most shared is 14%, R-583 in section 12), so every cut goes to its section in full, as a
dated item under the ruling's number; where the section restates part of it in other words, Fable may shorten it there.

## Totals

- 35 rulings, 70,080 characters now; 41,997 as drafted (28,083 moved to the notes). 30 are cut; five are left whole (R-416, R-417, R-557, R-591, R-791).
- R-536's build part closes on "a)" inside it, so it was cut by hand; R-804 and R-835 have no build part in brackets: their "Claude's readings ..., his to correct" sentences are the build and go to section 44 (R-835's carries its "(no longer: R-840)" with it).
- Kept marks: every bracket after a build part (R-610's two, R-636's "Source settled by R-637"), R-535's "This amends R-505", R-536's amendment of R-535, R-573's withdrawal by R-577.

### R-416 (2,018 characters, unchanged)

- Opus: his review and his corrections, with the gate result he ruled on: nothing to cut.

### R-417 (1,990 characters, unchanged)

- Opus: the whole line is Claude's reading of his answers, filed as the ruling (no separate build part): nothing cut; Fable may judge otherwise.

### R-421 (1,529 characters, now 779)

The line as it would stand:

- R-421. His rulings on the decision gate's first run (R-394). The comms pass mark is 60% of a team's own calls read the same (part two; 64 of 105 at the first run). A split that changes door, or divides, is a new decision moment for the defending team. NwAy v SKT 14:50: SKT's five pushing NwAy's front door are SKT's main team, not a split (to be fixed). Men v One 6:34 is not scored (his call there is set aside). Men v hdm 3:50: he redrew Nomad's Isle's labels. Apes v Book 22:04: "out by the front door" is the same call as his split out of the front door. hold v Apes 1:37 is accepted as a miss (the replay has no carry before 2:30). His answer key and game 1's Mesmer at 7:06 stand. Crew v One 8:02 (the fall out after the read window) is open. (Built: notes, section 23.)

The words cut, to notes section 23, word for word, as an item headed "R-421 (as built)":

> As built, Claude's: a split that changes door, or divides, with a player leaving it through mid counted as dividing (Men v hdm 9:36), is a family 2 moment, and so is a stand-off of two split groups (R-415; NwAy v SKT 14:52); the defenders of such a moment are the own players on their own ground near the split 20 to 30 s on, against the split still on that ground; in an uneven divide a part of five or more, two bigger than any other and not round the back, is the main team (MAIN_BIG); and a main team that has stepped along the ladder by the read window is told pushing up or falling back however short the walk (Men v hdm 3:50). The gate then passes: part one 12 of 12 found, every part 80% or better (the call 6 of 7, the miss Crew v One 8:02); part two 65 of 105, 61%.

### R-492 (1,813 characters, now 1,719)

The line as it would stand:

- R-492. How a game is graded, from HC v Team on (his proposal, with Claude's changes, all agreed). The engine shows each situation with its own confidence that it is a decision, up front. He grades the moment as he sees it in the game, not the engine's wording of it, with one of four boxes side by side: **Classic** (green), "a quintessential example of this decision"; **Visible** (orange), a decision a team would probably identify in game, "slightly messier or not quite the classic example"; **Weak** (red), "technically true, but not an impactful enough example" to make a difference (a player advantage for a very short time); **No decision** (blue), not a decision, and it should not have been identified (a player who gets close to a split while doing something else and never joins is not a split join). A fifth, smaller box, **Repeat**: the same thing is already told in another row. No decision means that nothing of this kind is happening; a real decision which the engine described wrongly is a grade with Incorrect. For a Classic, Visible or Weak decision he then says whether the engine read it **Correct**, **Partly** or **Incorrect** (three plain boxes), ticks what is off (numbers, who, when, where, kind of play) and adds his words. The calls under a situation, each with its job and result, are asked for only under a Classic or Visible decision read Correct or Partly: not under Weak, No decision, Repeat or Incorrect. A moment the engine reads as no decision is not hidden: it is kept as a folded row which he opens to say that it was a decision. Under the rows he adds the decisions the engine did not read at all (time, kind of play, Classic or Visible, his words). (Built: notes, section 33.)

The words cut, to notes section 33, word for word, as an item headed "R-492 (as built)":

> Built: Model > Game review, `assets/js/pages/review.js`; games exported with `scheme` 2; earlier games shown read only.

### R-505 (1,769 characters, now 1,106)

The line as it would stand:

- R-505. A flag brought up with the team is not a flag run. A run does not need a player going back for it: a defender who kills a split and runs a flag on his way back to the main team, a player who dies, is resurrected at the base and runs a flag, a player coming back from a split through the pit who runs one, and a player left back to double run the first or second flag, are all flag runs, "because the player COULD be doing something else on the map". What is not a run is "someone from mainteam (when they are already in base) bringing up a flag part way to frontdoor with no intention of capping the flag. Mainteam is going to go frontdoor anyway, so they may as well bring a flag up a bit. But they make no serious attempt at capping, they don't push the flag through the other team, and they drop the flag when facing any resistance. They don't send anyone back for flag and the mainteam is not in any fight. So they don't lose anything". If they do cap it, "or even if they make a serious push for flag stand, then that would be a decision that requires a response". (Built: notes, section 18.)

The words cut, to notes section 18, word for word, as an item headed "R-505 (as built)":

> Built as `Moments.brought_up` and `not_run`, Claude's reading, his to correct: at the pickup the carrier and all of his team but one stand on their own ground; while he carries it he is never without his team for 12 s (R-350), and the enemy's main team is not in his base for 12 s; and the flag is never capped and never stands in the stand or greater stand area. Such a flag is no run, has no runner at a boost, and is no moment for the enemy; the other side's row says the team "brings a flag up with its team (who) but does not run it". A flag brought up and later capped is a run from the pickup of the carry that takes it in, as before. On the development set 10 of 653 flag rows go.

### R-512 (1,927 characters, now 1,359)

The line as it would stand:

- R-512. Defending a split is preventing it from accomplishing its objective. "The reason [Men] is defending the split (from 0:48 right up until the warrior rejoins the defence at around 5:30) is because they are PREVENTING THE SPLIT FROM ACCOMPLISHING THEIR OBJECTIVE. They are standing sometimes in pit, sometimes fighting with NPCs, sometimes just standing (without fighting) between the split and their goal (of pit NPCs)." An undefended split's goal is clear and it just takes NPCs; with players in the way there are decisions (dive for NPCs, send more, run back to the main fight ahead of the defenders). A split that holds defenders without dying is already doing its job: "if there are 4 people sitting in Men's pit, not engaging the split, and hold has 3 on split just sitting at Men's back footies, hold is ALREADY ACCOMPLISHING THEIR GOAL. They are keeping 4 people occupied without dying, providing a player advantage elsewhere on the map." The general principle, to apply wherever it fits: "Position is not just absolute but we must consider how positions/actions/decisions are influenced by the enemies' positions/actions/decisions to determine whether there is a true decision point and what that point is." His readings with it: hdm v hook 7:12 and 7:52, four defending; RJT v RACK 8:00, four; 옷옷옷옷 v Men 7:20, two. (Built: notes, section 23.)

The words cut, to notes section 23, word for word, as an item headed "R-512 (as built)":

> Built in `split_plays`, `defends`, Claude's reading: a defender is a player within reach of the split as before, or one on his own ground while the split stands on his side of the hall, whose walk to his own Lord is no longer than that of the nearest split player, and who is nearer to the split than to any group of two or more of the attackers' other players, so a player fallen back in front of the enemy's main team is not counted. No threshold was added. On the 47 development games the split rows told as undefended fall from 261 of 714 to 110 of 614, and the self-check from 218 to 205.

### R-535 (1,631 characters, now 1,247)

The line as it would stand:

- R-535. A part-run is not a flag run. A player who is back at home for a split and carries his flag about on his own ground, then puts it down, has not run it, whether or not a team mate takes it on: "not a flag run; this is a 'part-run' that we have worked on before and should be read as such" (2026-11-18, on cope v One 11:39, cope's Dervish, and meow v One 7:07, meow's 8 Monk); "Definitely a part-run" (True v One 1:48, One's Ritualist); and, of two rows he had earlier graded correct as single runs, "You're actually right! 100% HC v cope and hold v Men are part-runs, not single runs. I think that's what I tried to indicate in that 'hold v men comment'" (HC v cope 2:20, HC's Mes/A; hold v Men 1:05, Men's Hammer, "sort of back for split defence"; with hold v Men 3:10, Men's Ranger: "just brings the flag up (similar to how solo defenders partrun flags)"). It is told on the split he defends, with the job of R-430, and it is no run, has no runner and gives the enemy nothing to answer; the run begins when a player who is not part-running takes the flag out. (This amends R-505 for a player left back at home who is counted in a defence and only brings the flag part of the way: put to him on Men v HC 0:25.) (Built: notes, section 17.)

The words cut, to notes section 17, word for word, as an item headed "R-535 (as built)":

> Built in `Moments._part_carries`, Claude's reading of his seven carries, his to correct: a carry whose carrier never leaves his own ground with the flag, is counted in a split's defence at some second from 12 s before the pickup to the end of the carry, does not stand with three or more of his team on half or more of it, did not hold the flag before the gates opened, and is not pushed as a flagger meanwhile.

- Kept in the line from the build part: a mark (it amends R-505) and put to him.

### R-536 (1,528 characters, now 1,414)

The line as it would stand:

- R-536. What makes a part-run (2026-11-18, on Men v HC 0:25, where Men's Hammer B hands the flag to the Mesmer: "NOT a part-run"). "There are two distinguishing characteristics, one is always true, the other one is usually true. a) always true is that the part runner returns at least in some way to defend base. That is what distinguishes it from a single run or a hand off. The reason a player part runs is because they have a BIT of time to run the flag some of the way, but CANNOT run the flag all the way because they have to be back in base to do something (e.g. defend split). Otherwise, they would just run the whole flag. b) the part that is usually (but not always) true is that part-runners rarely hand-off the flag to another player. They just drop it where they can, and another player will come pick it up usually more than 5 seconds later." Of Hammer B: "The warrior is only briefly defending split, he switches with rit ... Most importantly, he hands the flag to a mesmer and then JOINS MAINTEAM." A player who hands the flag on and goes on to his main team has run it (a hand-off in a run, R-504; a player left back to double run, R-505, which stands). Confirmed part-runs the same day: hdm v Men 18:33 (Men's Prot), 옷옷옷옷 v Team 12:41 (옷옷옷옷's Mesmer), TFS v 옷옷옷옷 3:46 (옷옷옷옷's 7 Monk (WoC)). (This amends the build under R-535, whose last sentence on R-505 falls away.) (Built: notes, section 17.)

The words cut, to notes section 17, word for word, as an item headed "R-536 (as built)":

> Built into `Moments._part_carries` as a) only: for 12 s after he puts the flag down the carrier is still on his own ground. b) is not a test.

### R-557 (2,018 characters, unchanged)

- Opus: his ruling, his words and the figures put to him: nothing to cut.

### R-562 (4,161 characters, now 2,336)

The line as it would stand:

- R-562. A split starts when its players are committed to it: when the other team can know they are going for nothing else (2026-11-20 and 2026-11-21; this is R-510's "when the other team would see it and have to respond", said in full, and it amends R-458, the crossing, for a defence that turns into a split). "Essentially, we call splits from when they have 'committed' to that path and are pushing towards an objective when we know they aren't going to go for another objective." A player who is not defending is committed as he sets out: "When they AREN'T defending, as in the ranger, we know that there is nothing else he could be doing that way. We know where our flag is, where our main team is, where their mainteam is, so the logical conclusion is that he is going on split" (Men v RACK 13:52: "once he leaves portal, we know there is no where else he could be going (he's not going to run all the way frontdoor, he's doesn't have a flag to cap)"). A defence that goes out after the split it defended is committed only once it has passed the last way off to mid: "It's more in the context of a defense turning into a split. Before they cross, we don't really know (in game) whether they are going to continue through mid to join main or run a flag or push front door or if they are going to push back door as a split. When they cross the 'alternative' path, we know there is nothing else they could be doing by running that way so we know it's now an offensive split"; "when a team is defending, sometimes it takes a bit longer to determine whether they are going on split or whether they are going to turn and go somewhere else." Men v hold: Men's five are a split "from around 10:36", "where the most forward player of the split crosses the path that by clicking would have gone to the collapse route/mid" (the row from the crossing at 10:24 he had graded No decision: "they are just running into backdoor, no split yet"). It does not wait for the fight to end: "on Solitude, if a 3 man is defending a split, the fight starts to turn in their favour, they will cross out of their base and turn into an offensive split whilst still engaged with the enemy. This should be captured." He does not want the rule made too specific ("I just think some splits will be captured/not captured incorrectly"). (Built: notes, section 14.)

The words cut, to notes section 14, word for word, as an item headed "R-562 (as built)":

> Built 2026-11-21 in `split_plays` with `Hall.past_turnoff`, Claude's reading, his to correct: the players of a split record who had come to the defence of an enemy split, still out or over for no more than 20 s, before they joined it are a defence turning into a split; while they are half or more of its players on the enemy's ground nobody is on the split until one of its players has no way off to mid left ahead of him. That is read from the walk alone, on every hall: on the rest of his way to the enemy's nearest door the walk to the flag stand reaches a low point and rises again where a way off leaves it, and he is past it when no such point lies ahead; on a back path with no way off, and on the front lane beyond the stand, he is past it from the crossing, as before. It is also told once it is in a fight of its own there: enemy players on it for 12 s (R-350) on the enemy's ground are a split fight wherever it stands (R-365), told from when that began; a few seconds of hitting a player it is chasing down is not that (the Fire Ele at 10:23 to 10:28). Without this, fights of a minute and more on the enemy's back path were told nowhere (Crew v True 1:00, 4 v 4 for 88 s; RACK v OG 15:54), so a defence that crosses still engaged is told from the fight, a little before the way off: his to correct. If it does neither, it never was a split. It takes the door it then comes to. A player who was not defending is read as before: from 4 s after he leaves when he goes straight across, else from the crossing, and from his own doors out of a base that is held in, R-506. Men v hold: the five are told from 10:40 by the back door, where the Hammer passes hold's collapse route; over all 564 matches 100 of 4,956 split rows start later, by a middle 10 s and at most 26 s, and four rows of a lone player who never got there are no longer told.

### R-573 (2,122 characters, now 631)

The line as it would stand:

- R-573. Who counts as pushing a flagger (2026-11-21: "I agree with your four corrections", to the reading put to him of his marks on HC v Team 1:30, 5:26, 6:04 and 8:18 and Men v RACK 1:08). Counts: a player who hits or casts on the flagger. Counts: a player who travels with those players, such as the monk healing them. Does not count: a player who is only nearby because a fight with the flagger's helpers is happening there. When the main team itself moves onto the flagger, it is the whole team's push. (HC v Team 6:04, his "from about 5:25, three players", was withdrawn the same evening: R-577.) (Built: notes, section 16.)

The words cut, to notes section 16, word for word, as an item headed "R-573 (as built)":

> Built the same day in `Moments.flag_pushes`, Claude's reading, his to correct. When he is on his run: a carrier whose flag has stood in hand at the flag stand for 15 s, HOLD_S of R-377, has arrived and holds it in the fight there, and nobody is pushing him (HC v Team 1:30); a push that began on him on his own, someone having landed on him, goes on when his team comes back to him for as long as the pushing team's main team, half of it or more and three at least, stands within reach of him on his own ground (Men v RACK 1:08: Men's five on RACK's flagger at his front door); a main team that walks its fight onto a holder who stands in his team stays R-401's push onto the flag. Who pushes: a player who hits or casts on him and stands within an aggro bubble of him for 6 s, or has left his own main team for him, or from range lands more on him than on the rest of his team, and, when nobody is on him so, the player who casts on him from range (hold v RACK 12:42, Classic: hold's Water Ele follows RACK's flagger at cast range); a player who goes with him inside that bubble without landing on him and trades with nobody else, or who has left his own main team and comes to the flagger with them (HC v Team 5:26, HC's Stand Mes behind the Hammer); not a player of the main team who stands off him or trades with his helpers (HC v Team 8:18: Team's Hammer and 8 Monk push, the Mesmer, the Warrior and the 7 Monk do not), nor a monk healing the pushers across from the main fight (HC v Team 0:40: three become two).

- Kept in the line from the build part: a mark: withdrawn by R-577.

### R-575 (1,706 characters, now 561)

The line as it would stand:

- R-575. On Isle of Jade players walking through the portal are part of the main fight on either side (2026-11-21, asked "Are players walking through the portal part of the main fight on either side?"): "Yes, if they are walking through during the fight." It is his marks on Men v Crew 14:24, 15:10 and 20:10 (No decision: "no numbers disadvantage, it's just people walking back and forth through the portal with basically no fighting") and on cope v Team 6:04 ("the Warrior was only the last one through the portal") said as a rule. (Built: notes, section 12.)

The words cut, to notes section 12, word for word, as an item headed "R-575 (as built)":

> Built later the same evening, `Moments._reach` in `_near` and `linked`: on a hall whose teleporters work both ways, Jade and Nomad's, two players are as far apart as the shorter of the straight distance and the way through a teleporter, its two ends one step apart. A first try had been taken out because Men v Crew 24:34, a Classic row, was told from 24:26 and cope v Team 13:34 to 14:46 was no longer one situation; looked into, both are what he ruled: at 24:26 Crew's first players are through the portal onto Men's seven, the same 7 v 8 from kills, so the start of that row's check is widened by 6 s; and the players missing from cope's fight from 13:34 were cope walking through the portal, cope being a player down only from the AoB Derv's death at 13:52. Men v Crew 15:10 and cope v Team 6:04 and 11:56 are no longer told. Men v Crew 14:24 was another fault, nobody being through the portal: two of Men at its mouth and five behind with no fighting. A numbers stretch that lies wholly in a stand-off of R-405 is no numbers advantage and is no longer told, `jobs.numbers_plays`: seven situations on the development set, Men v Crew 9:14, 14:24 and 16:50 among them.

### R-576 (1,571 characters, now 780)

The line as it would stand:

- R-576. A flag held at home is no flag run (2026-11-21, later). Put to him: three carries at a front door, inside the carrier's team, with the enemy's main team in his base: cope v hold 14:09 ("definitely not a flag run; he just holds the flag for a bit whilst he and his team wait in base and never attempts to run the flag"), Men v hold 7:46 and 8:12, hold's Air Ele 3 (which he had called "an unsuccessful flag run"), and Men v Crew 18:21 (no runner, "I could be wrong"). "I think Men v Hold should also be no flag run. Does that make our rules clearer?" It does: his earlier mark on Men v hold 8:06 is replaced, and all three are a flag in hand (R-553): nobody is sent, so there is no run, no runner at a boost and nothing for the enemy to answer. (Built: notes, section 19.)

The words cut, to notes section 19, word for word, as an item headed "R-576 (as built)":

> Built in `Moments._held_carries`, Claude's reading, his to correct: a carry in which the flag does not leave its own ground, nor in the hands of a team mate who takes it on within 3 s, and on more than half of whose seconds every living player of his team but one at most stands on that ground, he stands with three or more of them, and five or more of the enemy are in his base. A team with players out on the map has a player away for its flag, and that is a run though he gets nowhere: HC v cope 2:53, Classic, cope's Hammer A back from the fight and stopped at his door. A team at home that nobody holds there is R-505's flag brought up, a run once it is capped or taken up the field: Men v Crew 5:05, Classic. A carrier who takes it off his own ground is running it: Men v Crew 19:31, Classic; 옷옷옷옷 v cope 2:01.

### R-579 (2,118 characters, now 897)

The line as it would stand:

- R-579. A player away from his fight for less than 12 s has not left it (2026-11-21, night: "Yes, I agree", to "A player already counts in a fight only after 12 s in it (R-350); the mirror is that a player away for less than 12 s has not left it. Do you agree?"). It is his marks on Men v RACK 12:06 ("this is 7v7": Men's Ranger eleven seconds on RACK's Bodyguard) and Men v Crew 8:18 and 20:10 (No decision: "a very very brief time") said as a rule, with three picked rows of the same shape put to him (Men v hook 2:20, hold v hook 12:56, Book v Crew 5:08: numbers "from players split elsewhere" for 10 s with the missing player on no split and running no flag). Of 2,083 such numbers situations 409 last 12 s or less; of the 11 he had graded none is Classic, against 5 of 10 at 13 to 20 s. A dead player is not away: numbers from a kill are as before (R-552, R-555). (Built: notes, section 12.)

The words cut, to notes section 12, word for word, as an item headed "R-579 (as built)":

> Built the same night on `bundle-4`, in `Moments._numbers`, to close a difference only: where the fight is level with the players who have not left counted, nobody is up; it never lengthens a difference. Every match: 34,272 plays to 34,164, 54 numbers situations fewer and no other play changed; 313 Classic rows pass, fourteen truths hold, self-check 21 in 7 to 20 in 6. Men v RACK 12:06, Men v Crew 8:18 and hold v hook 12:56 are no longer told. Still told, another shape, a player arriving at the fight and not one who stepped away: Men v Crew 20:10, Men v hook 2:20, Book v Crew 5:08; of the 409 brief rows 365 remain. A first build was taken out: in `Moments._numbers`, a player counted in the fight before and after, alive, carrying no flag and on no split's fight, kept in its numbers through a gap of 12 s or less. It took out Men v RACK 12:06 and Men v Crew 8:22, but it lengthens a difference as readily as it closes one: on the development set 61 numbers situations changed, 49 of them moved or joined to another and only 12 gone, Men v Crew 24:34, Classic, was joined to the row of 23:30 through the flicker of Jade's portal, and the self-check rose from 0 to 4. Men v Crew 20:10 is another shape, a player arriving, and was untouched.

### R-580 (1,696 characters, now 561)

The line as it would stand:

- R-580. A flag a team mate takes up seconds after its runner puts it down is the same run, not a new one (2026-11-21, night, on Men v Crew 12:26, asked which was the fault: "b)", that is "The Derv taking up the Ranger's flag is not a new run at all, only the same flag, then held in hand"). Men's Ranger put the flag down at 12:20, the AoB Derv took it up at 12:26 and held it back 1:51: the run of 11:43 goes on in his hands, then it is a flag in hand (R-553), and Crew's Water Ele setting off at 13:17 answers no new run of Men's. (Built: notes, section 18.)

The words cut, to notes section 18, word for word, as an item headed "R-580 (as built)":

> Built on 2026-11-22 on `bundle-4`, `Moments.handed_on`, the one reading of a flag handed on, asked by `run_starts` and by the flag held at home: a flag has not been left while the team mate who takes it stands by it, an aggro bubble from it or less, from the second it was put down to the second he has it. Any other flag taken up again is a run from where it is taken up, as before. Read from the flag and the taker, not from a count of seconds. Tried and taken out the same day, each for a Classic row: a player coming straight for the flag as the same run (Men v NwAy 8:19, "NwAy single run (Hammer)": the Hammer walks 31 s to the flag left at his front door); the carrier taking his own flag up again as the same run, and a taker never away from it for 12 s (Men v hold 6:18 and hold v RACK 16:43, each a run he graded from the second it was taken up). Men v Crew: one run from 4:53 to 11:36, "Men single run (Ranger, handing it to AoB Derv); Crew stays", which is also his word on 5:52, "crew does not run a flag"; the row of 12:26 is gone, and Crew's run of 13:17 is told once, against Men's flag in hand. Over every match: see the changelog of that day.

### R-583 (1,658 characters, now 533)

The line as it would stand:

- R-583. A numbers difference that only a player's coming or going makes, for 12 s or less, is level and is not told (2026-11-21, late, in a new chat: "(a) No. It is level, as you said of 20:10 ("this is a 7v7"). The engine would stop telling these rows", to the rows R-579 left: Men v Crew 20:10, Men v hook 2:20, Book v Crew 5:08). It is the other half of R-350 and R-579: a player counts in a fight after 12 s in it and has not left it until 12 s away, so the count of a fight does not change for less. (Built: notes, section 12.)

The words cut, to notes section 12, word for word, as an item headed "R-583 (as built)":

> Built on 2026-11-22 on `bundle-4`, in `Moments._numbers`: a stretch of 12 s or less every reading of which is level once the living players are counted who were counted in that fight within 12 s before it began or are within 12 s after it ends, carrying no flag and given to no split's fight; a situation with no other moment in it is not told. Read on the whole stretch and the whole situation, so no other row moves: a first build that made such a stretch "no moment in its own right" cut the lead-in or the tail of twelve situations, Men v RACK 18:04, Visible and correct, among them, and was taken out. A dead player is not on his way: a difference from a kill is as before, R-552. Development set: 30 numbers situations fewer, all "from players split elsewhere" of 10 or 12 s, no other play changed, 313 Classic rows pass. Among them two he had graded Visible and correct, Men v Crew 23:30 and Men v hold 12:46, each a player leaving and the other team's player leaving 12 to 14 s later, the shape of Book v Crew 5:08; one Weak, HC v Team 11:34; and one history row marked right, hdm v hook 6:52. Over every match: see the changelog of that day.

### R-590 (3,023 characters, now 2,019)

The line as it would stand:

- R-590. What a team reads at the opening (2026-11-22, asked what any player knows of the opening that the engine should check). His guess on why leaving a player back shows no flag gain: "the OTHER team waits for the other team to cap first, so is essentially 8v7 with a 1.0 flag advantage. This plays out in a longer time period." What is assessed, his four points: "1. How many players do they have at mainteam? If they have 7 with one waiting back for flag, and we are 8 we may either send a player back as well or we will hold the flag and wait for them to cap first. If we also have a player waiting back, we can either cap first and get the flag game going or 7v7 and wait to see if we can kill in a better 7v7 position rather than 8v8. 2. We see if they have any on split, if they do, we will decide that response. 3. We see if they have no flag at all, in that case we decide whether to cap or hold. 4. We see WHO they bring the flag up on and when they try to transfer." On the fourth: a flag on a frontline with one waiting back "usually means they will try to cap first"; eight at the stand with the flag stuck on a frontliner, "we may try to hold the flag because that frontliner is basically doing nothing, and they will have to try to hand off to a midline if they also want to hold the flag, which means it is at risk of getting returned"; eight walking up with the flag on a stand mes, "we assume they are most likely going to try to hold the flag and not cap first"; a flag on "their usual split response character (e.g. a mes/a)", "we may try to split (either solo or a 2+ player split) because they will have to hand off the flag if they want to defend with their split response character"; and the same for us: "we may have to cap first to get the flag off our split response, and send that response back to defend whilst someone else (likely a frontline) runs back immediately to run the next flag (because we are at disadvantage by capping first)". Tactics F42 to F46. (Built: notes, section 24.)

The words cut, to notes section 24, word for word, as an item headed "R-590 (as built)":

> Built on `bundle-4`: the opening play carries what the other team showed, `open.their`, `their_flag`, the line of the player the first flag came up on, `beside.flag.line`, and the record 5 and 7 minutes from the gates, `open.later`; `cases.py opening` is set out by his four points. What teams do is as he says: eight against seven cap second 86% of the time against 52% in an 8 v 8; a flag on a frontliner with a player back is capped first 78% against 44%; with eight at the stand a flag on a midline is capped second 64% against 44% on a frontliner, and one on a frontliner is handed on 50% against 21%. What it is worth does not show: capping second is no better in flags at 3:00, 5:00 or 7:00, and the team that leaves a player back against eight takes more of the first three boosts, +0.37, and loses a player no more often. Not read: the usual split response, which measured from who defends first comes out as the flag runner; and a flag returned at the hand-off, which is not yet told apart from a flag lost another way.

### R-591 (1,752 characters, unchanged)

- Opus: its build part is the figures put to him with the question whether it is a family, and the recommendation: nothing to cut.

### R-595 (2,477 characters, now 1,580)

The line as it would stand:

- R-595. The greedy stay, from his reading of the stays where two or more died (2026-11-22). Six are it. yM v hook 24:00: "yM is having a bit of a rough time ... and takes two deaths in their base. Hook has 2 footies, 1 outside archer, and 2 pit archers all attacking them in the base. Lots of damage. They can pull out and run a flag, be safe, etc. Instead, they are greedy and stay through the base res. They die for it and lose the game." Crew v One 12:00: "Crew takes 3 deaths, and One has a few options to go from. But they stay in Crew's pit, with knights and other NPC damage on them, take 3 deaths and eventually lose the game." Men v BcS 6:00: "men is in a great position, has killed a BcS player but stays very close to res shrine, gets based on and takes 4 deaths." Book v hook 10:00: "hook is in a great position, got a kill, but stays with NPCs on them and deep past the res shrine. Book bases on them and hook takes 3 deaths." DUM v ohno 8:00: "ohno is in great position, but it took alot of monk energy (i.e. they took alot of dmg) getting those kills and taking NPCs. They stay too long in pit, DUM bases on them and ohno takes deaths." Men v NwAy 10:00: "Men gets kills, is in good position but has NPCs attacking them, has been fighting for a while, and is deep in pit. nWay bases and kills 2." Two are not: "Book v cope and hook v Men are a different situation because it is a player basing on the split, so not really what I was talking about (and also in hook v Men, men is pretty far away from pit/res shrine when they base res)." (Built: notes, section 24.)

The words cut, to notes section 24, word for word, as an item headed "R-595 (as built)":

> Built on `bundle-4`: a base res play carries how the players in their base stand 20 s before the res and as it lands, `res.early` and `res.at_res`: health, each player's distance from the enemy's res shrine and how many are past it, the damage enemy NPCs did them in the 20 s before and on how many, all damage taken in the minute before, and how many are of the main team; no play changes. `cases.py res`, section D: the main team's stays, a res onto a split set aside, by four marks read 20 s before the res, deep, NPCs on them, low on health, worn. With two or more marks two or more die in 3% of stays against 0% (+1% to +4%); with three or four, one dies in 13% and two or more in 4% (134 stays). The marks agree with him on 7 of the 8; hook v Men 6:00 is read as the main team, four of it past the shrine. Hardly any team leaves where the marks are on, 3 of 391, so leaving cannot be judged from the matches in hand.

### R-596 (1,655 characters, now 1,192)

The line as it would stand:

- R-596. What a call at the opening is judged on (2026-11-22, asked whether flags, boosts, first kills and the chance of winning at 7:00 would miss a gain from the opening: "Yes, ability to defend splits (so NPCs lost) would also affect that. I think 7:00 is probably a bit too far out too. The main thing is flag advantage and kills; then to smaller extent boost and winning at 5:00 and 8:00."). And that the differences in what teams do are decisions to be judged: "the fact that there is such a significant difference in who caps first, flag on frontline etc. ... indicates to me there ARE lots of decisions to make here. E.g. ... when it's eight against seven and the seven has a player waiting back; the eight team caps second 86% of the time, against 52% in an 8 v 8. That tells me when they see that aspect, they make a decision to hold the flag and cap second. But we do want to know what that means from the data (e.g. this shows it is INDEED a decision to make, and that it's a common decision, but we don't know if it's the right decision)." (Read at 3:00, 5:00 and 8:00: his "7:00 is too far out" and "8:00" are both kept until he says which he meant.) (Built: notes, section 24.)

The words cut, to notes section 24, word for word, as an item headed "R-596 (as built)":

> Built on `bundle-4`: the opening play carries the record 8 minutes from the gates beside 5 and 7, the second each team's next runner turned for home, who ran its flags and the first death of the match; `cases.py opening`, sections D and E: each call from the side of the team that makes it, on flags and kills at 5:00, the NPCs, the boosts of 2:00 and 4:00 and the chance of winning at 5:00 and 8:00, set level on strength; like spots and the test on unseen matches only where teams divide.

- Kept in the line from the build part: an open question for him.

### R-601 (2,247 characters, now 1,127)

The line as it would stand:

- R-601. The base res is a gamble, and which side of it is better is to be read from the data, with the circumstances (2026-11-22: "if these are more likely to cause deaths (as I suspect they are), all of these are symptoms of staying for the base res, where if a team falls out, they can remove all of them (e.g. the will have a period of lower dmg taken to recover energy, won't have npcs on them, won't be in range of the players that base. But this is a gamble, and we want to see which is better. THere is a risk of taking deaths, but also in those crutial seconds before a base res you have a very significant chance of taking NPCs, getting more kills. My guess would be it's usually better to stay and risk it, but if there are particular circumstances (e.g. the build, whether you have the flag capped, how many npcs, how many are base resing, what moral is like, how late in the game is it for amulet of protection) that mean staying is better or worse in certain situations, we would want to know that."). Tactics P18. (Not built: when the Amulet of Protection matters, which he is asked.) (Built: notes, section 24.)

The words cut, to notes section 24, word for word, as an item headed "R-601 (as built)":

> Built on `bundle-4`: `jobs.res_spots`, a record beside the plays, one a base res and team with three or more in their base 40 s before it and enemy dead to come back; `cases.py res`, section E, 582 spots of a main team: 524 stayed through the res, 58 fell out before it, the middle one gone 12 s before. By a minute after the res the team that stays has taken +1.00 more NPCs (+0.73 to +1.26) and +1.36 more kills (+0.97 to +1.71) and no more deaths of its own (0.30 against 0.40); two or more of its players in the base die in 4%. Its chance of winning three minutes after is +4.1 points better as it fell (-0.1 to +8.2) and +3.9 at like spots (-2.5 to +10.4); on unseen matches +4.8 (-3.6 to +13.3): his guess leans right and is not yet clear. By circumstance, staying is clearly ahead holding the stand (+6.9, +2.0 to +13.5), with one dead to come back (+7.7, +1.5 to +14.5) and with one or none of the three marks (+7.2, +2.3 to +13.8); with two or three marks it is not (-1.8, -5.2 to +1.0, 16 teams fell out), nor at the res of 12:00 to 20:00 (-3.3, -7.6 to +0.8, 18): both under the floor. The build is read only as the monks in their base.

- Kept in the line from the build part: a question put to him.

### R-610 (2,443 characters, now 896)

The line as it would stand:

- R-610. The danger spot of the base res is his three factors together, and the engine is to say when staying in it is the correct or the incorrect call (2026-11-23, asked what makes it the danger position: "I thought we already had factors? Half of team past res shrine, 2 or more NPCs attacking them, heavy damage taken in the minute before. I think this is the danger spot and I assume only around 8% of teams take deaths here but we need to know why some do and some don't (from the day) and by know I mean build into the engine when that is the correct/incorrect call."). (Put to him: the 19 of his 25 Classic base res rows that lie outside the danger spot.) (Built: notes, section 24.) [The damage line is R-612; the factors of the call are R-613.] [Read with R-617: no verdict of correct or incorrect; the engine says what the team stood at, what stood against the stay and what followed.]

The words cut, to notes section 24, word for word, as an item headed "R-610 (as built)":

> Built on `bundle-4`: the danger spot is one reading in the engine, `jobs._res_stand`, `marks` and `danger`, on every base res play and res spot: the main team, three or more of it in their base, half or more of them past their res shrine, two or more enemy NPCs hitting them, and 300 or more damage a player in the minute before, Claude's draft from the data; no play changes. `cases.py res`, D to F. It is 118 of the 806 times a main team is in their base at the res, in 104 of 564 matches; 117 stayed and 1 left. Of the stays, one of the players in their base dies in 13% (7 to 18) and two or more within 60 s in 9%. Why some do: a team that is not far ahead, its chance of winning in the lowest third, loses a player in 21% against 9% (+0% to +25%) and two or more in 23% against 1% (+11% to +35%); with their morale in the highest third, an enemy that has not died much, two or more die in 17% against 4% (+2% to +25%); a team low on health is 5.7 points worse off three minutes on (-11.8 to -0.8). The three factors themselves, the dead to come back and the monks in the base tell nothing apart. When it is the correct call is not built: the reading of each stay from like stays does not hold on matches it never saw (T1, -1.8 points, -7.9 to +3.6), almost nobody falls out of the danger spot to set a stay beside, and 15 stays with a death are too few to carry a fitted input, SPEC 5 rule 3. His games: four of his six greedy stays are in the danger spot; Men v BcS 6:00, one player past the shrine and no NPC on them, and DUM v ohno 8:00, 74 damage a player, are not.

- Kept in the line from the build part: put to him.

### R-620 (2,101 characters, now 2,065)

The line as it would stand:

- R-620. A flag returned at the hand-off may be read, and what it is for (2026-11-23: "For the hand-off, you have permission to read, but what is this being built into? Essentially, the important thing here (at least on my guess) is three fold. 1. is for flags. When you are already up on flags and run on a frontline, there is a decision of whether to run it all the way up to stand on a frontline or whether to hand off to midline. Common wisdom says running up to stand on a frontline is a mistake because they can just hold the flag and you are a man down, or you will have to handoff close to the enemy team, leading to a possible flag return. 2. is for the opening. Common wisdom says if you are 8v7 (and they have one waiting back), it's a mistake to keep the flag on your frontline (if you ran it up on frontline) as you want to hand-off to your midline out of range of the enemy so you're not in danger of getting it return. 3. is for holding flags in general (e.g. 8v8 with both teams holding and not capping, or holding flag when your more than a flag up). Common wisdom says you generally want to hold it on stand mesmer or a character that ISN'T your primary defender/flag runner. If you hold on for example mes/a, you don't have a character to defend split as effectively nor run the next flag. All of these are essentially dependent upon having to hand off the flag in a place where the enemy can return it. When you drop a flag, if the enemy picks it up, it gets returned. This (I assume) puts you at a very big disadvantage, as you essentially lose nearly a whole flag's worth of advantage."). The rule of the game: a flag put down is returned when an enemy player picks it up. Tactics F52 to F54. (Claude's plan, put to him the same day: one record on every put-down of a flag, who put it down and of which line, where, the enemy within reach, and what became of it, taken up by a team mate, taken up again by its carrier, or returned; then his three points as readings on it, and the price of a return.) (Not built when ruled: notes, section 24.)

The words cut, to notes section 24, word for word, as an item headed "R-620 (as built)":

> The second a flag is returned is inferred until the rebuild, R-481.

- Kept in the line from the build part: Claude's plan, put to him.

### R-625 (1,694 characters, now 120)

The line as it would stand:

- R-625. The hand-off record and the three readings are to be built (2026-11-23: "5. Yes."). (Built: notes, section 24.)

The words cut, to notes section 24, word for word, as an item headed "R-625 (as built)":

> Built on `bundle-4`: `jobs.flag_hands`, kept beside the plays as `flag_cost[rid].flag_hands`, one record a flag life and one a put-down; no play changes, 33,371 the same. `cases.py handoff`, report `data/model/handoff_cases.json`, on 564 matches, 6,537 flag lives and 4,506 put-downs. Of 4,324 put-downs by a living player a team mate took 2,659 up, the carrier himself 480, 800 were returned and 385 left lying. Returned: 13% of those put down out of range, 24% with one enemy player in range, 41% with two or more; in range against out of range +21% (+19 to +23), holds. A return against a flag a team mate took up: -0.16 of a flag 90 s on (-0.22 to -0.11), -0.09 at 180 s, and -2.8 points of winning three minutes on, the two not starting level (37% against 49%): well short of his "nearly a whole flag". His first point, 711 later flags run by a frontliner with the stand held at the pickup: run to the stand on him, 416, returned 6%, capped a middle 43 s from the pickup; handed on before the stand, 185, returned 6%, 66 s; in deaths, flags and the chance of winning the two do not differ clearly. A frontliner's hand-off is returned 24% of the time out of range and 50% in range before the stand, 37% in range at the stand. His second point: of 494 first flags that came up on a frontliner 23 are eight against seven; kept on him 8, three returned; handed on 15, one returned: under the floor. His third: 79 held flags, three on a stand mesmer and six on a Mes/A: too few. RJT v RACK: the record has four returned flags, as many as gvg.report's list, R-481; the second of a return is not kept.

### R-626 (1,569 characters, now 733)

The line as it would stand:

- R-626. What a return costs is the delay of the next cap, the boost it can lose and the player sent back, all three; and a contested return is told apart from an uncontested one. What is measured is the flag difference that follows a returned hand-off (2026-11-23, asked which cost he means: "1. All of the above. But we need to separate like "contested v uncontested" returns. I imagine if you are trying to hand-off and it gets returned it's worse than if a flag has been lying on the ground for 2 minutes and gets returned. Because the boose and player sent back are already included in our flag model, I think we just need to measure the flag difference that results from a returned hand-off flag."). (Built: notes, section 24.)

The words cut, to notes section 24, word for word, as an item headed "R-626 (as built)":

> Built on `bundle-4`: every put-down carries `handoff`, a living player putting the flag down with a team mate within an aggro bubble of it, Claude's draft of the word; `first_enemy_s`, when an enemy player first stands on it; and `returned_soon`, returned with an enemy on it within 15 s. `cases.py handoff`, B. A hand-off returned within 15 s against one a team mate took up, both with an enemy player in range, 277 against 537: -0.32 of a flag 60 s on (-0.39 to -0.25), -0.19 at 90 s (-0.28 to -0.10), -0.06 at 180 s, not clear; -4.2 points of winning, the two starting at 30% and 45%. As it fell, a flag that lay two minutes or longer before it was returned, 199, moves the tally +0.06 at 60 s: his picture. The second of a return is an estimate until the rebuild, R-481: the first enemy to stand on the flag, which has RJT v RACK's four known returns right.

### R-632 (2,184 characters, now 871)

The line as it would stand:

- R-632. Lord damage is read from gvg.report, everywhere, in place of the engine's own figure (2026-11-23: "lord damage should be read directly from gvg report rather than inferred from our engine"; asked where: "It would replace everywhere I think but there may be some nuance. Our own I think is measuring damage only, where as gvg report measures aggressiveness. Both should be taking Amulet of Protection into account. aggressiveness matters for 28 minutes (who wins). I don't know where raw damage would matter apart from actually killing the lord."). What decides 28:00 is aggressiveness; raw damage matters only for killing the Lord. Until the rebuild the stored figures are used, gvg.report's match total set beside the engine's sum (his "Build now with stored figures as you recommend"); the refetch waits for the rebuild, with R-481. (Built: notes, section 25.)

The words cut, to notes section 25, word for word, as an item headed "R-632 (as built)":

> Built on `bundle-4`, 2026-11-24, `Moments.lord_record`: every Lord damage figure is gvg.report's; who is on a Lord and when stays read from the replay's hits, R-655. Before that: Probed on Book v hook, 19f38ea6: gvg.report's `summary.objectives.guild_lord_damage` holds, beside the two totals the trim keeps, `team_scores` (damage to the enemy Lord, blind misses at 30 each, effects on the own Lord at 50 each, and `lord_damage_equivalent`, its aggressiveness: Book 1,133, hook 1,611), `events` (every hit, heal and effect on a Lord with its second, its source, whether Entourage was up, the Amulet's limit and the pit NPCs alive), `second_buckets`, `entourage_intervals`, `defender_deaths` and `defender_states` (the pit NPCs), `health_samples` (each Lord's health once a second, its own estimate) and per-player `source_totals`. It leaves life steal out of Lord damage; the engine's sum of the recorded hits counts it: 1,901 against 1,811 and 1,418 against 1,233 there. Over the 658 stored replays the sum and gvg.report's total differ by more than 5 on 230 of 1,316 Lords, the sum higher on 212; in the 45 matches that reach 28:00 with no Lord kill both name the same team ahead, the winner in 44; the other is Book v One, 996e36a3. The earlier note that the record "adds nothing we cannot derive" (CHANGELOG, 2026-11-14) is withdrawn.

### R-636 (3,078 characters, now 1,530)

The line as it would stand:

- R-636. At the next rebuild, with the flag objects (R-481) and the Lord damage record (R-632), GvG Info keeps from gvg.report's summary what tells how much each prot did, and what a death or a survived spike had on it (2026-11-23, after the probe: "it looks like we need to add all the ones you said we need as well as the previous ones you said we should add"). Per skill a player cast: attacks blocked (`blocked_attacks_estimate`), knockdowns prevented (`knockdowns_prevented_estimate`), overhealing, and Divine Favor healing apart from the skill's own. For healing and prot skills: healing and damage prevented by target, the Lord among them (`cast_targets`, `healing_targets`). What each player received from each ally, by skill: casts, healing, prevented and blocks (`skill_analytics.received.skill_rows`). Who stripped each enchantment (`removed_by_*` on `skill_analytics.skill_effect_intervals`) and the enchantments on each Lord (start, end, caster, how it ended), which the trim's intervals leave out. For every death and spike save: healing and prevention in the window by source and skill, the defensive enchantments up (from whom, start, end, still up at the death), knockdowns and interrupts on the target, blocks, health at the start and end of the window, and condition uptime. Not kept: crits, and cast timing (the event log times every cast's start, finish, stop and interrupt). (Not built when ruled: notes, section 26.) (Source settled by R-637: our replays. Degen added by R-638, interrupt attempts by R-639.)

The words cut, to notes section 26, word for word, as an item headed "R-636 (as built)":

> Probed from the site in the chat on hdm v Men, 0f1fd794, and BcS v Apes, 04befe7e: about 18 to 20 KB a match uncompressed, 5 to 6 KB gzipped, against 8.8 KB a match record and 207 KB a gzipped replay now; kept in its own file a match and filled from the summary, so only summaries are fetched again, not replays. All block and knockdown-prevented figures are gvg.report's own estimates, its block scoring "legacy_inferred"; the raw events carry no block or failed knockdown, and `attack.finished` names no target at the source. Knockdowns prevented are a count per caster and skill only, with no time or target. gvg.report links a strip to the enchantment it took only in reports it read from about 3 to 6 November 2026 on and reads no report again: none in 1, 9, 17 and 26 October or hdm v Men (2 November), 56 in BcS v Apes (6 November), 58 on 11 November; the strips are still credited to the stripper (In Khia Asylum 45, Candyboy Timewaster 78 in hdm v Men). From our own replays, the strip's cast start naming its target, the stripper's next cast finish and an enchantment on that target ending within 0.4 s of it links 81 of Maverick's 90 finished strips, 45 of In Khia Asylum's 49 and 57 of Candyboy Timewaster's 62 there, his two examples among them (2:23.6, Shatter Enchantment on Oko Trump Jr took Patient Spirit; 4:54.9, Shatter Enchantment on Maverick took Vigorous Spirit; the replay clock runs about a second behind the game's); Gaze of Contempt, which removes every enchantment, is credited with one only so far. Which of the two sources is read is open for him.

### R-638 (1,752 characters, now 797)

The line as it would stand:

- R-638. Degen and regen are kept with R-636 at the next rebuild (2026-11-23: "Yes.", asked whether to add them): gvg.report's degen dealt and taken by each player (what landed, net of regen), the regen each player received, degen by condition and its source skill (`skill_analytics.skills` rows with a condition, `condition_damage_sources`), and in every death and spike save the regen and degen on the target (`active_regen_degen_effects`: condition or hex, source skill, caster, pips, still up at the death), the degen and Deep Wound damage in the window and, for a save, the pressure split (applied damage, prevented, Deep Wound, degen). The engine's degen (`pressure.py`, game pip values on the replay's condition and hex intervals) then reads gvg.report's figures. (Built: notes, section 8.)

The words cut, to notes section 8, word for word, as an item headed "R-638 (as built)":

> Built on `bundle-4`, 2026-11-24, as far as the totals go: `degen.py`, `Match.degen()`, which lays gvg.report's totals over the seconds the replay shows each condition or hex, and `pressure.py` reads it. Left out as no damage: a weapon's own upkeep, gvg.report's "Vampiric Weapon", 11% of all the degen it records. Not yet read: the regen and degen in the recaps of a death and a spike save, with R-636. Before that: The replays record degen as no damage, and the trim keeps only the intervals. hdm v Men, 0f1fd794: about 14,600 health of burning in our replay has no caster and is credited to nobody; J O King's burning from Blazing Finale 1,600 in the engine's way against gvg.report's 4,183 plus 929; R O C K M A N's from Burning Arrow 4,400 against 6,830; J O King's bleeding from Jagged Strike 5,600 against 2,061, the engine not netting off regen. gvg.report's raw `agent.regen_changed` events carry no amount, so its summary is the only source. A few hundred bytes a match.

### R-640 (1,769 characters, now 1,051)

The line as it would stand:

- R-640. The play for 28:00 is one play of both teams (2026-11-23, with his marks on the Lord push rows: "lord play is generally the "final" aspect of every game. When time is late in the match, teams decide who they are going to send to the enemy base (to either kill the lord or try to do the most amount of lord damage) and who they are going to keep to defend (to protect the lord and limit the amount of lord damage). This choice often depends on how much lord damage a team already has, how much DP they have, and how many NPCs are alive in each pit. There is OFTEN (but not always) a corresponding play on the other team. If there is, it should be tracked as one play/transaction."). Teams see these plays as very distinct and talk of them before and during the game ("what's our plan for 28?" "we win at 28" "we can turtle and play for 28" "we have to save NPCs at all costs as we are playing for 28"). He does not know how best to describe for the engine what they look like or how to identify them. (Not built when ruled: notes, section 25.)

The words cut, to notes section 25, word for word, as an item headed "R-640 (as built)":

> Not built: the engine reads a Lord push as any stretch of hits on a Lord from 23:30, one row a team, R-435. Claude's draft of the reading, to which he answered "Yes! Very good analysis.": one row a match, both teams together, read from where the players stand and not from hits on a Lord; each team's eight counted as sent, on the enemy's ground and not coming back, or kept at home; the shapes both send, one sends and the other keeps everybody, neither sends; what each team chose from: the aggressiveness lead, DP, the pit NPCs alive on each side, the players alive; the result aggressiveness at the end, or the kill. In the five of the seven picked games that ran to the end the deciding Lord damage began between 26:00 and 27:00, by gvg.report's record.

### R-646 (1,618 characters, now 686)

The line as it would stand:

- R-646. What tells a push before the play for 28:00 from the play itself: three signs, read together (2026-11-23, asked which of the clock, one team already in the other's base, and the state of the defending team tells him so on Crew v cope and Book v hook: "All of the above tells me so. The two examples you had have very early pushes. Maybe we should even make the cut off at 25. They also have one team already in the enemy base and NO corresponding push."). So: the push is early; one team is already in the enemy's base; and the other team makes no push of its own in return. The cut at 25:00 is his "maybe", not yet a line he has set. (Not built when ruled: notes, section 25.)

The words cut, to notes section 25, word for word, as an item headed "R-646 (as built)":

> Not built in the engine. In the draft tool, `tools/golden/endplay.py`: a match run to its end always ends in a play for 28:00; a match ended by a Lord kill holds one only when the team that killed him sent its players at 25:00 or later. His "NO corresponding push" was right against Claude's reading put to him: three of Crew's four "sent" stopped at cope's front footmen and never came within 4,000 of cope's Lord, one stood in the pit for 9 s; sent is now read within the base of the enemy Lord, R-446. In Book v hook two of Book's players did stand in hook's pit from 23:36 to 24:36, 80 on the Lord, and had left by the end. Over 564 matches: 42 run to the end, all a play for 28:00, both teams sending in 37; 44 ended by a Lord kill at 25:00 or later, 19 a play for 28:00 and 25 a push before it; in 9 of those 25 the other team did send two or more in return, and in 16 kill games the killing team's send lies between 24:30 and 25:30: those are the rows to bring him.

### R-649 (2,152 characters, now 413)

The line as it would stand:

- R-649. (Its probe before the rebuild is amended by R-657.) Once degen is in the engine (R-638), NPC damage accounts for it, and so does every other place damage shows up (2026-11-23: "ensure NPC damage (and other places damage shows up) accounts for degen once we have pulled/build the degen function into the engine."). It is built with R-638 at the next rebuild, not before. (Built in part: notes, section 8.)

The words cut, to notes section 8, word for word, as an item headed "R-649 (as built)":

> Built in part on `bundle-4`, 2026-11-24: the damage a player took, NPC damage by kind of bar and its benchmark, the execution measures and `pressure.py` take degen in; the danger zone's line is still asked of the hits it was set on until he gives it on the new figure; the death accounts, the nodes and the older layers are to come. Before that: The places, as Claude lists them, each to be gone through then: NPC damage by kind of bar, `npcpower.py`, its benchmark and `npc` on a group's properties, and a split's damage against NPCs; damage on their NPCs and the damage measures of `execution.py` (damage a living player, against the roles' usual, the shares on their monks and on one player); the danger zone's damage line, `jobs.RES_WORN`, R-615, whose 250 he set on recorded hits alone and which is put to him again on the new figure; the aim of a Lord push, damage into the defenders against damage into the Lord; the death accounts and the nodes that read damage taken or dealt (`forensics.py`, `events.py`, `nodes.py`, `eventlayer.py`, `fights.py`, `scoreboard.py`); the story and the reports. Claude's reading, put to him: it is the amounts that take degen in; who is in which fight, a stand-off and who killed a player stay read from hits and casts, since degen runs on after the player who put it there has left. Found the same day: gvg.report's condition and hex intervals, which the replays keep, name players only: in 40 stored matches not one bleeding, burning, disease or poison interval is on an NPC or a Guild Lord. So degen on NPCs is in nothing GvG Info stores, and whether gvg.report's summary or its Lord damage record holds it has to be probed before the rebuild; failing that it can only be estimated from the casts that put a condition on an NPC.

### R-667 (1,661 characters, now 754)

The line as it would stand:

- R-667. Monk energy by weapon set, and a first line for low (2026-11-24): a monk has a maximum of 40 energy on a staff, 42 on a 40/40 set, 62 in single high and 72 in double high; "Monks are always able to change weapons sets so we should consider that monks will always have a maximum of 72 energy available"; single high takes 1 off energy regeneration and double high 2, so it is hard on energy to fight on them. "As a starting point (and just a guess) I consider myself low when I have around 15 energy left in single high." Whether low is read from the data or set as points is open ("I'm not sure if we can assess from data what is low energy or how energy looks in the reports or if we need set points"). (Not built when ruled: notes, section 8.)

The words cut, to notes section 8, word for word, as an item headed "R-667 (as built)":

> First look the same day, a quarter of the counted matches with energy, 136: gvg.report's model follows the set a monk holds, its maximum for him standing at 25 on a shield set, at 40 or 42, and at 60 or more 2% of the time; so a monk's energy is put on one scale as what he would have on double high, the energy shown plus 72 less the maximum of the set held, on which his 15 in single high is 25. A monk stands at 58 there half the time or more; a team's living monks average 25 or less in 32 of 20,311 moments read every 10 s from 1:00, 35 or less in 1%, 45 or less in 8%. A death on the team in the next 20 s follows 8% of the moments at 65 or more, 11% at 55 to 65, 17% at 45 to 55, 23% at 35 to 45, 41% at 25 to 35 and 72% at 25 or less: the data does show where low begins, though a team under pressure both spends energy and dies, so the table says where to look and is no cause. It assumes every monk carries a double high set.

### R-791 (2,233 characters, unchanged)

- Opus: the prot rules and the five recommendations he approved: nothing to cut.

### R-804 (1,721 characters, now 1,047)

The line as it would stand:

- R-804. Claude's readings of the other stage 5 kinds are confirmed (2026-11-27, the same words): too deep is a player's distance past his own team's front line, the cut-off taken from who dies and who survives (R-741); monk following is a monk who takes pressure after moving up behind a player who was too deep; a snared frontline is a why, not a fault (the cripples and slowing hexes on our attackers against their distance to the target; R-738's skills left out); should have kited is a player not of the frontline standing still and not casting while a melee attacker hits him, never counted while that attacker has Bull's Strike or Harrier's Grasp ready (R-746, R-792); Flail's melee reach is 250, as measured (R-724, R-741). The three readings the match report asks for (Shadow Shroud on the target, their monks disabled or cast-prevented at the spike itself, the weapon set the target was in) come after stage 5 (parked with the match report the same day: `docs/OPUS.md`). (Built, with Claude's readings his to correct: notes, section 44.)

The words cut, to notes section 44, word for word, as an item headed "R-804 (as built)":

> Claude's readings in the build, his to correct: the front line is the most forward team mate in the same fight who is no backline monk, read at the first big hit, and a player with only monks beside him has none (not read); the cut-offs by the rule of `cases.py positions` are 1,200 (too deep, a backline monk too) and 400 (the monk in monk following, behind a too-deep player within a cast range); both are whys and are named faults only once they pass on unseen matches (R-713); standing still is idle or attacking at the position samples either side of the hit, counted from a melee hit that follows another by 0.2 to 3 s, the attacker a Warrior, Dervish or Assassin within 250; crits while moving are counted as context on each attempt.

### R-835 (1,696 characters, now 1,182)

The line as it would stand:

- R-835. A strip that matters (2026-11-28, late morning, on the finding that a strip before the first big hit goes with 6.8 points more kills and one in the 1.5 s after it with none: "Effective strips are those that remove prots that matter for a spike (e.g. spirit bond, guardian, prot spirit, shielding hands, aura of faith) BEFORE the damage lands or a shatter enchantment that removes DURING the spike and does damage. Effective strips for bursts are those that remove prots or heals that matter for the burst (e.g. patient spirit, spirit bond, guardian, prot spirit, shielding hands, aura of faith) BEFORE OR DURING the damage langing, or DURING the spike and does damage (because bursts tend to be over a slightly longer time window)."; his sentence after it broke off at "Can we make this"; 2026-11-28, on being asked: "Nothing else to add to my answer."). Amends R-729's "or during it": on a spike a strip that deals no damage counts only before the first big hit (amended by R-839: it counts during the spike too where it takes a prot or a heal; and by R-840: a damaging strip counts only by what it took). (Built, with Claude's readings his to correct: notes, section 44.)

The words cut, to notes section 44, word for word, as an item headed "R-835 (as built)":

> Claude's readings, his to correct: taken as the definition of the strip done in time, built and checked; before = in the 3 s before the first big hit; during = from the first big hit to 3 s after it; a prot or a heal that matters = the engine's own reading of the enchantment taken (`is_prot`, `is_heal`); a strip that does damage = Shatter Enchantment, Chilblains, Pain of Disenchantment, Test of Faith, Hex Eater Vortex (`execution.STRIP_HITS`), counted whatever it took (no longer: R-840); a strip before the spike that left no prot on him counts (it did not, an engine fault).


# Fable Analysis 43, read 1: the name step after its stop; the Tolkano fix; jobs A to C; the halls; the order (12 Dec)

Nothing built, nothing on GitHub. Read: `fa42-handover.md`, read 8, the eight hand-ins of the brief, the name step's prints (`r8-name2/prints/`), set 4 to 6 with his marks, `gaps.txt`, PLAN 2, 3 and 12. Two prints of my own on main's engine (scratch, outside the repository): hold v RACK 24:50 to 25:16 every 2 s (health and place of all sixteen), and the places of both teams over the unseen 11 s of four cards.

**Folded in after hand-in: his answers to read 8's three questions (R-1138 to R-1140, main f2a6a3e9).** Section 0 says what they change; sections 1, 5 and 6 are rewritten to match. Sections 2, 3 and 4 are as first handed in.

## 0. His three answers, and what they change here

| His words | Ruling | What it does to this read |
|---|---|---|
| "Men v RACK is a." | R-1139 | The 7 Monk and Hammer joining the Ranger are a split. The join rule of section 1 is built as the rule, not behind a switch. |
| "hdm v hook I marked this wrong. the 3 are the split; the 5 are mainteam." | R-1140, reversing R-1130 | Run A is the name. Run B is dropped, and with it my note that it held his ruling for one minute of two. |
| "HC v cope is a." | R-1138 | The four at the stand with the 7 Monk are HC's main team; the three at cope's front door are a second split. The three HC v cope rows are judged on the key as now rewritten in his words. |
| "cope v Team ... mainteam is 7, 6, 5, 3" and "RACK v chic ... 7 monk, 3 ranger, 1 warrior" | with R-1140 | Cards 4 and 9 as run A already reads them (14 of 14, 16 of 16). The builder checks the slot numbers against the names on the key. |

- **R-1139 and R-1140 do not pull against each other.** At hdm v hook the Prot is with the 7 Monk's five, so the join rule does not apply and the five are the main team. At Men v RACK the Prot and 8 Monk stay home together and the 7 Monk goes out with one other: the exception.
- **What his answer does not say.** R-1139 is given on one play. That Dz v Team 3:34 and 5:26 and Men v RACK 3:30 are the same shape is my reading. It rests on his own Classic marks on those rows (each marked correct as a split), so it is not asked again; it is said to him, his to overrule.

**The three things that matter most:**
1. **The name step's stop is question 2's shape, and it is in five places of his marks, not one.** He has since answered (a) (R-1139), so the step runs now with the join as its rule.
2. **No marked card needs his eye again for a death in the unseen 11 s.** The one that looked worst (set 5 card 1, four of hold dying at 25:06) is the match ending. One card goes back to him; four checks are trimmed to what he watched.
3. **Every card he could not watch is in one of the four games Tolkano has no stats for.** The link is the fault, so read 8's "not asked again" no longer holds for them.

## 1. The name step after its stop

**What the prints show, in GvG terms.** In all the lost places the 7 Monk leaves with one or two players while the Prot and the 8 Monk stay together with the rest:

| Play | The 7 Monk's part | Who stays | His mark |
|---|---|---|---|
| Dz v Team 3:34 to 3:42 | 7 Monk, Hammer, Ritualist at Dz's back door | 8 Monk, Prot, Mes/A at Team's front door; Stand Mes by the stand | Classic rows 5, 6, 7 correct: a split, Team's main fight elsewhere |
| Dz v Team 5:26 to 5:36 | 7 Monk joins the Warrior at Dz's back door | 8 Monk, Prot, Ritualist, Stand Mes at the stand | row 13 correct: "join: 7 Monk at 5:26" |
| Men v RACK 3:30 to 3:46 | 7 Monk and Hammer at the greater stand, the Ranger at Men's door | 8 Monk, Prot and three at RACK's front door | the Hammer on the Ranger's split (L016) |
| Men v RACK 12:48 to 12:56 | 7 Monk, then Hammer, join the Ranger at Men's front door | 8 Monk, Prot and three at home | "rack's simultaneous split join (7 monk, hammer)" |

**So yes: it is question 2's shape.** Question 2 was put as one play; it is four plays in two games, and in each his mark reads the 7 Monk as joining a split.

**What tells these from set 6's cards, where the 7 Monk's part is the main team** (each checked against the card's print):
- Card 1 (hdm v Men): the Prot and 8 Monk are together at home, but the 7 Monk's three are at the flag stand, not on the enemy's ground, and no split of Men's is out.
- Cards 2, 4 and 7: the Prot goes with the 7 Monk.
- Card 9 (RACK v chic): the Prot is alone at the stand and the 8 Monk at home. They are not together, and the 7 Monk's three are RACK's largest part.
- Read 8 said question 2 differs "in that the Prot stays with the five". Card 1 shows that alone is not enough. The Prot and the 8 Monk staying together, and the 7 Monk going onto the enemy's ground or to a split already out, is what the four plays share and no card has.

**The rule (R-1139, widened by his Classic marks to the three other plays):** the 7 Monk's part is the main team (R-1131), but when the Prot and the 8 Monk stay together in another part, a 7 Monk who goes onto the enemy's ground, or to players already on a split, has joined the split. The Prot and 8 Monk's part keeps the name.

**The next step: one Fable builder step, now, not waiting.** Branch `r8-name3` from `r8-name2` ee539182, `moments.py` only.
- **Run A only** (R-1140: the 7 Monk's part is read before the place, always). Run B's code comes out.
- **J (the join), as the rule** (R-1139). A switch `GVG_NAME_JOIN` is kept only so the builder can show `r8-name2`'s reading beside it (on by default; any value but on or off stops): N1 does not name the 7 Monk's part when (i) the Prot and the 8 Monk are alive and in one other part, and (ii) the 7 Monk's part is on the other team's ground (its doors, pit or base, by the label's own places) or holds a player who is on a running split (the builder's own test from N4). The name is then read among the other parts. Off reads as `r8-name2`.
- **N3's clause mended:** a part is out of a lone 7 Monk's name when it is round the back or in the enemy's base by the label's own test, wherever the 7 Monk stands. The builder's clause ("where the 7 Monk is himself on the other team's ground") took card 5 from 12 readings of 18 to 2: cope's 7 Monk was in the field on Apes's side, which is not Apes's base.
- **Two traces, no mend unless the cause is the name:** card 2's lost readings (see section 2: the Prot leaves at about 15:27, which he did not see) and L092 (HC v cope 5:02, the record ending at 5:22).
- **Must hold:** Classic rows f1-15a2-5, 6, 7 and 13 pass again; f1-45cf-missed-2 is expected to pass; lines L080 to L084, L003, L016, L107 and L113 are met again; set 6's cards 1, 4, 6, 7 and 9 stay as on `r8-name2`; card 5 meets more than 12 of 18. hdm v hook 0:08 to 2:20 names the five throughout (R-1140). Still expected to fail: the five rows of who defends. HC v cope 0:20, 0:46 and 2:08 are scored on the key as the co-ordinator has rewritten it for R-1138; if any still fails it comes back named with its print, not mended.
- **The stop:** any other Classic row failing, or a table line that `r8-label` meets lost. Nothing mended; back with its print.
- **Known miss, not for this step:** set 4 card 22 (ohno's five on a split for 8 s; a record needs 15). The name is right there.

**Nothing in this step waits on him now.** The step joins `r8-label` when it holds; the key rows changed to his words (R-1138 to R-1140) are the key it is scored on, so the builder takes main's key at its newest commit and says which.

## 2. The Tolkano fix: what goes back to him

**What I checked.** He watched each card 11 s early, so he missed its last 11 s. I read every flagged card's unseen events against his mark and asked: could seeing it change the mark?

**Why most cannot.**
- **Set 5, the twelve marked (a):** "exactly those within casting range in the 30 s" is defined by the window and the card's own list. What he missed does not change it.
- **Set 5 card 1** (hold v RACK): four of hold die at 25:06. My print: all four go from full health to dead in the same second, one at the stand and three in the field, with no damage before. The match is 25:16 long and RACK won flawless. That is the match ending, not RACK killing the split. His "nobody defends" stands.
- **Set 5 card 5:** the AoB Derv is first in casting range at 2:27, one second before the window ends. His "not defending" holds by his own set-5 rule.
- **Set 5 cards 12 and 13, set 6 card 9, set 4 card 11:** what he missed agrees with what he said (the Hammer "at the end"; all eight collapsing; a death in the Lord push; Apes's Hammer dying, beside his point about BcS's four).

**One card back to him.**
- **Set 6 card 5, Apes v cope.** Tolkano https://tolkano.com/match/1792700243996287 at **4:23 to 4:34**; replay https://gvg.report/report/ce7e957d-b8a2-5c04-a7cf-b0e4f3fa5816#map. Look at cope's Necromancer. In the 11 s he did not see, the Necromancer leaves the stand and goes to Apes's side, where the five are. He named the Necromancer in the main team "if you had to name one". Does the Necromancer join the split from about 4:24 (then the split is six and the others are the 7 Monk and AoB Derv), or is he still apart? This card is one the name step is scored on.

**Four checks trimmed to what he watched (decided by Claude, his to overrule; an Opus builder writes them on main's key).** In each, a player the check names moves in the unseen seconds, so the check should not hold the engine to them:
- Set 6 card 2 (ohno v Book): to 15:27. The Prot goes home at 15:27 to 15:38. This is very likely why the card reads 21 of 31.
- Set 6 card 5: to 4:23, until he has looked.
- Set 4 card 16 (Men v NwAy 4:32 to 4:54): to 4:43. Men's 7 Monk goes to NwAy's back door at 4:42 and the Ritualist at 4:51; the two fights he confirmed become one.
- Set 4 card 21 (ohno v Book 13:34 to 13:50): to 13:39. Book's Prot and 7 Monk leave the stand for ohno's base.

**The cards he could not watch.** Set 4 cards 3, 23 and 24 and the NwAy v Men point of card 2, set 5 card 16, set 6 cards 3 and 8. Every one is in the four games Tolkano has no stats for (26ba6a2d, 29aad8d4, d6ef0b00, faec428a), and no card in any other game was unwatchable. The co-ordinator opens one of the four on Tolkano to see whether its replay plays at all. If it does not, they go back to him once with the gvg.report replay as the only link, and he says whether he can watch there.

**Question 2's own window** opens in the unseen part of set 4 card 9 (RACK's 7 Monk and Hammer leave at 12:29 to 12:40). Nothing to re-ask: he has answered it (R-1139).

## 3. Jobs A, B and C and the defence label

All four moved no play and added only their own keys. All four can join the round's branch as stored facts read by nothing. What each needs before his eye:

**The defence label (`r8-defend` 6dd32131): two mends, then it is the test for the phases.**
- **`with` and `healed` start no stay.** Cards 8 and 10 fail because a monk standing by, or healing, an engaged team mate is counted though he is never within casting range of the split. His mark on both is "exactly those within casting range". They may carry on the stay of a player who has engaged; they do not begin one.
- **`set out` is "coming", not "defending", until he is in casting range.** Cards 11 and 12's Hammer are a fault of how the test read the label, not of the label: the kinds are stored apart already. The card test counts a defender in a window only on `engaged`, `hit` or (after the mend) a carried stay.
- **Card 9 is not a label fault yet.** The card's own list has Men's 8 Monk within casting range in 3:42 to 4:12; the label has him 1,870 to 1,970 away throughout. Two measures of one distance disagree. The builder prints both for that player before anything is mended (R-707's spirit).
- One Fable builder step on `r8-defend`, `jobs.py` only, plays the same, the fifteen cards printed again.

**Job A, setups (`r8-setups` ff6743d0): one mend (R-1141, added after hand-in), then ready to join. The five things:**
1. *Chest Thumper (R-1141; his words: "That is Sundering Weapon... the cracked armor hits at the same time as the deep wound").* The 34 are not the record missing Cracked Armor, as I first wrote. The setup is met when Sundering Weapon is on the attacker at the hit (R-918: a setup on the caster), or Cracked Armor is already on the target. The mend is below.
2. *Mind skills.* `missed` only where the model has the caster at or under the target (`energy.want`). Where the model has him above and the bonus still did not come, it is "not told": the model or a stance is the cause, not the player. One line of code, at the join.
3. *Spell Breaker.* What is stored is "spells begun into spell immunity", and is named that. Read 6's measure stays "not read" on the grid.
4. *Interrupt chances.* A count of chances, never a fault. Named so in the notes.
5. *The table in `execution.py`.* Stays there this round.
- I read the ten facts against the skills' text (`data/skills.json`); each setup is the skill's own condition.

**The mend for R-1141: one Fable builder step on `r8-setups`, `execution.py` only, before the trebuchet (same file, same builder).**
- **The table gets a column: what gives the setup with the hit.** A skill's setup is `up` when its condition is on the target before the landing, or when the giver is on the attacker (or the target, for a hex) at the landing. `where` says which (R-918).
- **Chest Thumper: Sundering Weapon on the attacker.** It lasts three attacks; the builder reads it as on from the effects record and says how the record shows a charge spent.
- **The same shape, checked across the table against the skills' text.** Only two other setups can be given with the hit:
  - *Fierce Blow (Weakness):* Anthem of Weariness or Withering Aura on the attacker. The skill's text says "was suffering from Weakness", and the table has 0 Deep Wounds of 18 with Weakness off. So the builder prints every Fierce Blow with one of the two on the attacker: if none gave a Deep Wound, they are stored "not told", not met.
  - *Glowing Gaze (Burning, group 6):* Mark of Rodgort on the target, since Glowing Gaze is fire damage. Printed the same way before it is counted as met.
  - Not this shape: Steam and Teinai's Wind (cold damage; Mark of Rodgort does not light them), Gash (no sword skill or weapon spell gives Bleeding with the hit), Crushing Blow (a knockdown comes before the hit), Golden Fang Strike and Wearying Strike (already read on the caster), the Mind skills (energy).
- **Must hold:** plays the same as `r8-label`; the only key that differs is `setups` (and `figures.setups`). Chest Thumper's 34 "off, effect" become "on, by Sundering Weapon", or each one left is printed with what was on the attacker.
- **Handed in:** the table of setup against outcome again; Chest Thumper's `missed` before and after (51 on failed spikes); every Chest Thumper with Sundering Weapon on and no Deep Wound, with why (blocked, missed, a Deep Wound already on him); the 96 "not told" again.
- **What to expect:** `missed` should hardly move, because it already needs no Deep Wound, and with Sundering Weapon on a hit gives one. What changes is `up` and a play's "setups met" figure. If `missed` moves by more than a handful, that comes back named.

**Job B, flag drops (`r8-flagdrop` 9f3e8b3c): ready to join.**
- R-630's "handed on" at home: nothing changes. The record already holds `handed` (the same run, R-580) and `lay_s`. A flag put down among team mates and left 193 s is "handed on" by R-630 and not the same run by R-580. He sees one of those at the checkpoint and marks it.

**Job C, NPC kill speed (`r8-npcpower` 52be0804): one mend before his eye.**
- The kill's group counts every team mate within 1,500 of a hitter, busy or not. Fact 2 reads a footman killed in 5.9 s by two players as slow because five others stood near, fighting players. Fact 8 is the same.
- The mend, at the root (R-465): the group is the hitters and the team mates near them who are in no fight with enemy players over the kill (the engine's own "a player counts in one fight only"), in the benchmark and in the kills alike. Opus builder, `npcpower.py`; the tables and the ten printed again.
- Which benchmark the plays read: the rebuilt one, after the mend, at the checkpoint. It moves only the `npc` figure beside 4,187 plays; the checkpoint's compare names that key.

**The checkpoint's marking list from these** (ten each is too many; five each):
- Setups: five missed setups on a spike that did not kill (facts 2 to 5 and one more; fact 1 is a Chest Thumper and is printed again after R-1141's mend before it is shown).
- Flag drops: facts 1, 5, 6, 9 and one long "handed on" at home (cope v hold 0:12).
- NPC kills: five after the mend, a fast and a slow one among them.
- The defence: nothing new; his fifteen cards are the test.

## 4. The halls

Read 8 said nothing could be built until counted games are stored. The two prints change that: the record holds both errands. The readers can be built and checked by print on the fetched December games now, stored and read by nothing. No run reads those games until a Train batch takes them in at his word (R-901). A print is not a run.

**Burning Isle: one Opus builder step, on `r8-npcpower` after its mend (the same file).**
- A sentinel is an unnamed agent that casts Mantra of Recovery and is hit by players (keys 32 and 34 in all 35 games). It is a kill when it dies before 8:00 after player damage; a finish just before 8:00 is listed, not counted.
- Stored per kill, as an NPC kill of kind "sentinel": the team, the first hit, the death, each hitter with his damage, and the group. No usual and no ratio: there is no benchmark yet.
- Check by print: the 35 games give the table of `r8-sentinels.md` (18 in the opening, 2 mid-game, 15 none), and RACK v OG gives 0:28 and 0:53.
- First R-707 check: one game's raw record, to see that the four never-hit Mantra casters are not sentinels a team could have killed.

**Warrior's Isle: one Fable builder step, on `r8-setups` (the same file, `execution.py`), by R-1137.**
- On every death and every survived spike whose recap holds a hit of `map:trebuchet` (skill 501): the hit's damage, its share of the damage in the recap, whether it was the last hit, and which trebuchet, from where the player stood.
- **No cut at 300.** His words are "when they kill or contribute to a kill": the last hit is the kill, any other hit in a death's recap is a contribution. The share is stored, so nothing needs a threshold (R-465).
- The team it helped is the other team from the one who died. A team's own player dying to it is stored as that.
- Not read, and said so: who fired, and the four hits a match that are in no recap (R-460).
- Check by print: Work v meow gives the Monk at 2:42.6 and the three at 7:50.9; the 39 games give 33 deaths with a hit in 15 games.
- The kit carries (read 8) stay as designed. Nothing more.

## 5. The order to the checkpoint

**At once, on five sessions, no two on one file:**

| Session | Step | File | Branch |
|---|---|---|---|
| Fable builder 1 | the name step with J (section 1) | `moments.py` | `r8-name3` |
| Fable builder 2 | the defence label's two mends (section 3) | `jobs.py` | `r8-defend` |
| Fable builder 3 | R-1141's mend (setups given with the hit) and the Mind skills' one line; then the trebuchet | `execution.py` | `r8-setups` |
| Opus builder 1 | the NPC group mend, then the sentinels | `npcpower.py` | `r8-npcpower` |
| Opus builder 2 | the four trimmed checks on main's key; set 6 card 5's corrected card; the unwatchable games looked at | data on main | main |

**Then, in order:**
1. The name joins `r8-label` when its step holds (run A with the join; his answers are in).
2. The defence into a split's phases (`defence_label` becomes the play's defence), on the joined name. Test: his fifteen cards and the five rows.
3. Step 6, then the join of everything on the round's branch, the readability test, one trial.
4. The Train batch, at his word, takes in the November and December games. Only then do Burning Isle and Warrior's Isle games reach a run.
5. He marks: five reports, and the short lists of section 3.

**The standing check of earlier rulings (R-1128).**
- **R-1131, R-1136:** stand, with R-1139's exception. The exception is widened to Dz v Team and Men v RACK 3:30 on his Classic marks; said to him, not asked.
- **R-1130:** reversed by R-1140. Nothing reads the place before the monks for a part round the back. The label's "round the back, the other part" line goes with it wherever a monk decides.
- **R-1138:** agrees with R-1131; set 5 card 5 (the AoB Derv not defending) fits it.
- **R-1134:** as read 8 left it: not met as worded, said to him.
- **R-1141 (restating R-911, R-921, R-918):** the setups table read a setup only on the target; mended in section 3.
- **R-630:** holds; the long stay at home goes to his eye at the checkpoint, not as a ruling.
- **R-901:** the halls' readers are built by print only; no run reads the fetched games.
- **R-1137:** followed; the 300 cut of the print is dropped.
- **R-465:** the NPC group is rebuilt at its root, no threshold added.
- **R-1124 (1):** still not built on; the card with its print waits.
- **Read 8's "not asked again" for unwatched cards:** no longer holds; the link was the fault.

## 6. Questions for Denning

His three from read 8 are answered. Two new ones, and one thing said to him.

**Said to him, not asked.** R-1139 was given on Men v RACK 12:32. The engine will read three more plays the same way, because he marked each of them a split before: Dz v Team at 3:34 to 3:46 and at 5:26 to 5:36 (Tolkano https://tolkano.com/match/1788982635129939 at 3:35 and 5:27; replay https://gvg.report/report/15a20f7a-0112-519a-a5f9-797a6822bf1b#map), and Men v RACK at 3:30 to 3:46 (Tolkano https://tolkano.com/match/1793648539626584 at 3:31). The rule as built: when the Prot and 8 Monk stay together, a 7 Monk who goes onto the enemy's ground, or to a split already out, is on the split. If any of the three is the main team in his eyes, he says so.

**New question 1. Set 6 card 5 again, for 11 s** (section 2): Tolkano https://tolkano.com/match/1792700243996287 at 4:23 to 4:34. Does cope's Necromancer join the five at Apes's back door?
- a) Yes: from about 4:24 the split is six, and the players not on it are the 7 Monk and AoB Derv.
- b) No: he is still apart, and the card stands as marked.
- Recommendation: none; the print has him on Apes's half with the five from about 4:18, but that print is coarse (halves of the map, not doors).

**New question 2. Burning Isle: what killing the sentinels is for.** The record shows who kills them and when (18 of 35 December games in the first 75 s, five or six players for about 13 s on the first). It does not show why.
- a) Store the kill and what it cost (players and seconds away from the stand), and let the data say what follows.
- b) He says in a line what a team gains by it, and the reading looks for that after each kill.
- Recommendation: b, with a's facts stored either way. One line from him saves guessing what to measure.

## 7. Not checked

- His answers came in after the read was written; sections 2 to 4 were not read again against them, and I see nothing in them that the answers touch.
- I ran no engine build. Whether J brings back every lost row and line is the builder's to show; the rule is drawn from the prints of the four plays and the five cards.
- At Men v RACK 3:30 the 7 Monk's part is at the greater stand, not on Men's ground. J reaches it only through "holds a player on a running split" (the Hammer). If the builder's test does not have the Hammer on one at that second, L016 stays lost and comes back named.
- My prints of the unseen 11 s use the engine's coarse places (stand, base, each half). Set 4 cards 16 and 21 were trimmed on those and on `gaps.txt`, not on a door-by-door print.
- I did not open Tolkano. Whether the four games' replays play there is the co-ordinator's look.
- The ten facts of jobs B and C were read for sense, not against the replays.
- What the sentinels do in the game: I do not know it well enough to state it, so it is a question.

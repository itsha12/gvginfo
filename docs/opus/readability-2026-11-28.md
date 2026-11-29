# Readability test, 2026-11-28 (night): result

Run by Opus for the close (ENGINE_NOTES section 35; R-855's "Opus's part"). A fresh session that had not seen the
build read five files alone, and nothing else: `knowledge/model.md` (bundle-4 f563834, the page as the old node models
write it), the learning report's section "The new families beside the old kinds" (`learning.py families` at
f563834), six Flag advice cards (main's `flag_cards.json`, the first two cards of the first three games), main's
`execution_rows.json` (Men v Crew, the first two groups), and the match report's file for Men v Crew (branch
`reports`, 51683de9). It was asked to say each node, test, card, row and field as a sentence a GvG player would use,
and to mark each pass or fail with the reason.

**Verdict: does not pass.** About a third reads cleanly. Opus checked the main claims against the files; those marked
(checked) below are confirmed.

## What failed, by kind (most important first)

1. **The advice itself is never stated.** The families section gives, for each scenario, "clear advice in X of Y
   cases, Z matched it: +N points: better", but never what the advice was (run by 15 s, hold off, collapse, send two).
   A reader cannot say any family's test as a sentence. Same on the cards: "Similar spots ... a runner out by 15 s +0.6
   (120 cases)" has no unit and no "against what".
2. **The card's verdict and the report's verdict use one look only.** A card has two looks (15 s and 30 s in); its
   `verdict` follows the first. Where the second look goes against the team (cards 2, 4 and 6 of the sample), the card
   still says "no clear difference" or "the answer the data favours". The match report calls the same pattern "no
   clear difference" in one moment and "wrong" in another (moments 293 and 743), and uses "right/wrong" where the
   cards say "the answer the data favours / against".
3. **Whose side "own" is.** (checked) The Lord damage node is "read from the attacking team's", but its inputs say
   "own Bodyguard alive", "own knights alive": those are the defenders'. The win model lists "own minus enemy footmen
   lost so far" with a + direction (more of your footmen lost, higher chance), which a player reads as backwards;
   `cases.py` already calls footmen's price a reaction and leaves it out. Fight outcome's "players within one spike,
   own minus enemy" reads with the opposite sign to the win model's "enemy minus own".
4. **The runner-class code contradicts itself.** (checked) The glossary says 5 elementalist, 6 mesmer; every table
   says 5 mesmer, 6 elementalist. The tables also read the class as a scale ("low end 0..0.5, high end 8.5..9, peaks
   around 7"), though the glossary says to read one value per class.
5. **Units.** "Ahead on flags by 1.0" (flags) beside a glossary that gives flag lead in seconds; "flag lead -1.59 for
   Team" on a card is the change over the window, not the lead; "who is winning the fight (-2.15..2.43)" has no unit
   on the node that uses it.
6. **Death rows with numbers that do not add up.** (checked) Men v Crew 2:04, Men's Ranger: "212 in 0.5 s, most of the
   186 health he had", then "Sum: 84 health of 465; 149 landed; 131 healed; 66 less than the parts give". A row with
   `faults: 4` shows one miss line; "Success: Shield Guardian ... blocking nothing"; one late Blessed Light listed both
   as "Late heal" and "Attempted, failed"; a group line "Crew killed with 0% of its spikes" in a window where Crew
   spiked three of Men's players dead.
7. **The other team's play on a team's act-on list.** Kill conversion (read from the attacker's side) lists the target's
   healers in range and a prot on the target; flag answer lists enemy deaths; Lord damage lists healing on the NPCs as a
   fix while the text below calls it a reaction, with no "reads backwards" tag.
8. **Names.** A player whose role name is "Prot" beside the label "Missed prot"; "the Mesmer" for both teams' Mesmers in
   one row; "pact kill" without the skill; engine words on the families section (stand-in, review key, digest, batch 17,
   bundle 4) and in the win model (flag run Y, lord.py).
9. **Group labels on the model page that do not fit their inputs**: "Control received (snares, Cripple, knockdowns on
   the runner)" over "own attackers spent Blind" (power play, split effect, collapse); "Defenders free" holding damage
   and pushes on the runner (run defence).
10. **Curves with no note**: capture speed (a longer spawn-to-stand reads as a faster enemy capture), split answer (the
    nearest defender arrives later), split effect (a bigger split takes fewer NPCs, yet split size is the fix offered),
    kill conversion (more attackers, fewer kills).
11. **The match report's file**: `start_chance` and `series` are the first team's chance (Men, who lost from 84%), not
    said; `a_before`/`a_after` the same; `at`, `reading`, `lone_deaths`, `occ` unnamed on the page's side; the play for
    28:00 "set at 27:11, the first group gone at 26:49" in the wrong order.

## What passed
Run defence, flag swing, split chance, collapse, pit NPC loss and deaths on the model page (with effort: signs to be
turned over in the reader's head where a high result is bad for the side read); the families section as a whole (the
tally of 14 better, 32 no clear difference, 14 too few); cards 3 and 5; three of the five death rows.

## Where each fix sits (for Fable; Opus edits none of these)
- Items 3, 4, 7, 9, 10 and the win model's words in 8: `modelpage.py` and the old node models (`learnednodes.py`,
  `nodes.py`, `model.py`). If those node models retire at (c), only the win model's lines need the fix; the page is
  then much shorter. Worth settling before the readability test is run again.
- Items 1 and the families' words in 8: `learning.s_families` (state the advice per scenario: e.g. "advice: a runner by
  15 s, clear in 895 of 1,341").
- Items 2 and 5: `cases.py cards` (the verdict from both looks; "flag lead change"; units on "+0.6").
- Item 6 and the rows' names in 8: `execution.py` (`say_death`, the ledger's sum line, the group lines).
- Item 11: Opus's exporter and page (branch `match-report`): the chance's team, field names, and the verdict words once
  item 2 is settled. Opus does this.

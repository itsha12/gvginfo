"""knowledge/model.md: the generated structural reference (Denning, November 2026 review, E1).

Rebuilt by every Train batch run (learning.finish) and by `python3 modelpage.py`, from the files a run writes to
data/model/: the families of the decision tier with every held-out advice test on the stand-in's prices (the macro answer; on the win model's too when a run has read them, R-904), the
execution reading's kinds of missed chance and good play with their checks (the micro answer), the deaths model, which
the win model reads as "who is winning the fight", and the win model. This page is what a reader uses to understand
the structure; if a part can't be explained in GvG terms from it, it isn't explainable yet (the readability test).
The old kinds, the learned nodes and the causal map's waiting list left this page when they were retired (R-894).
Report layer: no cache key."""
import datetime, json, os
from common import REPO

MODEL_DIR = os.path.join(REPO, "data", "model")
NODE_DIR = os.path.join(MODEL_DIR, "nodes")
OUT = os.path.join(REPO, "knowledge", "model.md")


def _load(p):
    try: return json.load(open(p))
    except (OSError, ValueError): return None


def shape(cv):
    """A note when a curve is not a straight rise or fall (the readability test: a reader cannot tell from two ends)."""
    ys = [c["points"] for c in cv]
    if len(ys) < 3: return ""
    hi, lo = max(range(len(ys)), key=lambda i: ys[i]), min(range(len(ys)), key=lambda i: ys[i])
    ends = (0, len(ys) - 1)
    margin = max(5, 0.25 * (max(ys) - min(ys)))          # only a clear bump counts, not the usual wobble
    if hi not in ends and ys[hi] > max(ys[0], ys[-1]) + margin: return f"; peaks in the middle ({ys[hi]:+g} around {(cv[hi]['from'] + cv[hi]['to']) / 2:g})"
    if lo not in ends and ys[lo] < min(ys[0], ys[-1]) - margin: return f"; dips in the middle ({ys[lo]:+g} around {(cv[lo]['from'] + cv[lo]['to']) / 2:g})"
    return ""


import re as _re
_TAGS = _re.compile(r"\s*\((?:discovery, approved|Denning[^)]*|Bounty[^)]*|Nick[^)]*|OG comms[^)]*|movepower\.py[^)]*|fightstate\.py[^)]*|pressure\.py[^)]*|"
                    r"eventlayer\.py[^)]*|lnrows\.py[^)]*|[a-z_]+\.py)\)")
_TAGS2 = _re.compile(r";?\s*(Denning|Bounty|Nick|Claude)[^;)]*(?=\)|$)")


def clean(d):
    """An input's description in game language: internal tags (who proposed it, which file measures it) stripped."""
    d = _TAGS.sub("", d or "")
    d = _re.sub(r"\s*\(session [^)]*\)|\s*\(after [^)]*\)|\s*\(batch [^)]*\)|\s*\(chunk [^)]*\)", "", d)
    # "; Denning", "; Denning, session 4u", "; Claude hypothesis" and the like inside a bracket
    d = _re.sub(r";\s*(Denning|Claude|Bounty|Nick|OG comms)[^;)]*(?=\))", "", d)
    d = _re.sub(r"\s*\((Denning|Claude|Bounty|Nick)[^)]*\)", "", d)
    d = _re.sub(r",\s*P\d+\)", ")", d)
    d = _re.sub(r"\benergy\.py's scale: what each would have on his double high set", "the older scale: what each would have on his high-energy weapon set, 72 at most", d)
    d = _re.sub(r"\b[a-z_]+\.py's\b", "the engine's", d)
    d = d.replace("1 + its knights and Bodyguard alive", "one plus its living knights and Bodyguard")
    d = d.replace("(Shatter)", "(Shatter Enchantment)")
    d = d.replace("distance from its own pit", "the player's distance from his own pit")
    d = d.replace("a spike:   ... ", "a spike: ... ")
    d = d.replace("; the model's baseline", "; the model's starting point, which every other input moves from")
    d = d.replace("(the 28:00 tiebreak; players can't see it)", "(the largest part of aggressiveness, which decides at 28:00; players can't see it)")
    d = d.replace("what decides 28:00)", "this is what decides at 28:00)")
    d = d.replace("the guard of the Lord of the team ahead on Lord damage", "the guard of the leading team's own Lord (the team ahead on Lord damage)")
    d = _re.sub(r"enemy build's measured Lord damage per second(?! if)", "enemy build's measured Lord damage per second if all its non-healers were at the Lord", d)
    d = _re.sub(r"^(a block|spell immunity) up on him", lambda g: "spiked into " + g.group(1) + " up on him", d)
    d = _re.sub(r",?\s*\b[a-z_]+\.py\b( blend)?", "", d)                       # a file name is no game word
    d = _re.sub(r"\s*\(R-\d+[a-z]?\)|R-\d+[a-z]?:\s*|\s*R-\d+[a-z]?\b", "", d)  # nor a bare ruling number
    d = _re.sub(r"\(\s*;\s*", "(", d); d = _re.sub(r"\(\s*\)", "", d)
    return d.strip().rstrip(";").strip()


GLOSSARY = [
    ("the pit", "the room in each team's base where its Guild Lord stands with his guards (two knights, two archers and the Bodyguard); \"pit NPCs\" are those guards"),
    ("footmen", "the NPC soldiers each team has outside its pit, at its gates, with the outer archers; \"fall to footmen\" is a team falling back to fight beside its own footmen"),
    ("healers", "a team's backline monks and healing or protection ritualists"),
    ("a prot, a strip", "a prot is a protection spell that cuts or stops the damage a player takes (Guardian, Spirit Bond, Protective Spirit, Life Sheath and the like); a strip is the attackers removing a prot or a heal-over-time from him (Shatter Enchantment and the like)"),
    ("a job", "what a play was for: to take a flag, kill, hold the stand, defend the base, and the like; a play is judged on whether it did its job"),
    ("a card", "the short block the match report gives one decision: the situation, the call made, the advice and the like cases it rests on"),
    ("a full run, a trial, a Train batch", "a full run reads every counted match with the engine and writes this page's figures; a trial is a full run "
                                           "of a changed engine to check it, which changes nothing; a Train batch is a full run that also takes new "
                                           "matches in and fits the models again"),
    ("Classic", "a moment of a match Denning marked as one the engine must read as he read it; every run checks all of them (the review key)"),
    ("the known truths", "statements about the game Denning approved (\"a team down a player at the main fight loses players faster\", and the like) that every run's plays must bear out"),
    ("AUC, log loss", "how well a model tells what happens from what does not, on matches it never saw. AUC: the chance that a row where it happened is ranked above one where it did not (0.5 is a coin, 1 is perfect). Log loss: how far the chances it gave were from what happened (lower is better)"),
    ("a play, a case", "a play is one thing a team did that the engine tells from the replay (a flag run, a split, a push, a hold, a numbers advantage), "
                       "with the job it carried; a case is one decision read from the plays (a scenario, the call the team made, the calls it could have made)"),
    ("the nearest cases", "the cases of other matches most like this one: the same scenario, then the position (the flag tally, the boost clock, players at the main "
                          "fight, morale, the strength gap, a hall with a flag run of like length) and the factors each family adds; the advice is what did best among them"),
    ("win points", "points of the chance of winning the match (0 to 100): a call is priced by the change in that chance from the decision to the second "
                   "the result is read at"),
    ("the stand-in", "the price of a position in use (Denning chose one price for now): a small model of a position from seven quantities, own minus enemy (strength gap, flag tally, death penalty, "
                     "morale boost, pit NPCs lost, Lord health, the lead in aggressiveness). Lord health is the own Lord's health less the enemy Lord's, each as a share of his maximum, by gvg.report's own estimate (R-635; the win model's \"Lord's health as a share, gvg.report's estimate\", not its rebuilt one); "
                     "a positive weight would mean a healthier own Lord goes with winning, and a weight inside its spread of nought means the stand-in finds no worth in it. The cards and reports use it" + ". Its seven weights are fitted on every position the run holds (each moment and play, at its start and 90 and 180 s on) "
                    "against whether that team won the match, by logistic regression read from both teams' sides; a case is priced by weights fitted "
                    "without its own group of matches"),
    ("the win model's prices", "the other way of pricing a position: the win model's own chance of winning, read every 5 s (the model is fitted on one row per team every 15 s), from a model that never saw the match. "
                               "Kept in the code and not read at a run (Denning chose one price for now); it is to be read again on a big training batch"),
    ("flag tally (the families)", "how far a team is ahead in flags: each team's tally is 1 while it holds the stand, plus the share of its next flag run already done, plus up to half a run more for a following runner already at its spawn; the flag lead is one team's tally less the other's, so it is already in flags (a stand held is 1, a run half done adds 0.5). Denning set the "
                                  "bands at which a lead is said in words: about half a flag from 0.35, a flag from 0.8, a "
                                  "flag and a half from 1.3, two flags from 1.7. The families and the cards count in flags"),
    ("flag lead in seconds (the win model)", "seconds the team is ahead (+) or behind (-) in the flag exchange: how much sooner than the enemy it could "
                                             "capture next. The win model counts in seconds; it is the same position on another scale"),
    ("morale", "death penalty and boosts, in percent of maximum health, summed over a team's eight players (-60 to +10 each); \"own minus enemy\" is the gap"),
    ("stand", "who holds the flag stand: 1 own team, 0 nobody, -1 the enemy"),
    ("boost clock", "seconds until the stand holder's next morale boost (every 2 minutes held): + when own boost is coming, - when the enemy's is, 0 when nobody holds"),
    ("time down", "enemy minus own seconds until all dead players are back: positive means the enemy has more time down than own team, so more is good for own team"),
    ("main", "the team's main team: the part of the team that is not away on a split, a run or a defence (R-335), the name moving to another part of the team only once the reading has named that part the main team for 12 s on end (shorter breaks are not counted, R-579). "
             "The plays, the stored facts and the two stored records at the end of this page read it. The win model alone still reads the older main group: the largest group of living players, each within 1,300 units of another"),
    ("the main fight", "the fight holding most of each team's main team, told from who can reach whom each second (Denning's rule, R-1110): every living player is linked to every living player of either team within casting range of him (about 1,250 units; a teleporter joins its two ends), the links are followed player to player, and a linked set that holds both teams is a fight, followed from second to second. No act is needed: standing in casting range is enough, and a hit from further away joins nobody. "
                       "The numbers, split and push plays read it, and so do the families and the known truths, which are counted from those plays. "
                       "The win model alone still reads the older main fight: the two teams' main groups within 2,500 units of each other"),
    ("the counted matches", "the matches the engine learns from and is tested on: games from 6 September 2026 on, once a Train batch has taken them in, "
                            "less games with a henchman and three games kept only as tests (about a thousand today). A part of this page may count a "
                            "match or two fewer where a match gives it nothing to read, so the totals of its sections can differ by that much"),
    ("the 10 fixed groups of matches", "every counted match belongs to one of 10 groups, set from its id, so it never changes group as matches are added. "
                                       "A figure for a match is worked out without its own group (a model fitted on the other nine), and a check counts in how "
                                       "many of the 10 groups a reading goes the way it should"),
    ("team strength gap", "the measured rating gap between the two guilds (fitted rating blended with the lineup who played); 400 points is about 10 to 1 odds"),
    ("a spike, a burst", "a spike is 400 damage or more on one player inside 3 s; a burst on a hurt player is damage inside 3 s that takes most of the health he had as it began"),
    ("distance", "game units: 1,000 is about the aggro bubble's radius; a spell's cast range is about 1,250; a flag run is 4,000 to 9,000"),
    ("aggressiveness, the 28:00 tiebreak", "a match still going at 28:00 goes to the team with more aggressiveness, the game's own score of its "
                                           "attack on the enemy Guild Lord: one point for each point of damage dealt to him, 30 for each attack on him that "
                                           "misses to Blind, less 50 for each enchantment or weapon spell cast on its own Lord. Lord damage is therefore the "
                                           "largest part of aggressiveness but not the whole of it; the engine reads both from gvg.report's record, and "
                                           "aggressiveness is what decides"),
]


# ---- tier 2: the families
FAMILY_WORDS = [
    "**Words used in the families.**", "",
    "- **A flag in hand**: a team that has capped and holds its next flag (in its base or at the stand) without running it.",
    "- **A boost case**: a case read 30 s before the other team's next morale boost lands, while it holds the stand: run a flag to take the stand "
    "first, or send none.",
    "- **A double run**: a second runner of the same team sets off before the capper (the first runner) could be back (Denning's definition). While answering their "
    "run, \"a double run started by now\" means that by the read second we had two runners out.",
    "- **The calls, in words**: **run a flag for a backup** is to send a runner for the next flag while ahead, so a flag is ready when theirs "
    "comes; **push into their base for NPCs** is to go in and kill their guards; **fall back and reset** is to give ground and regroup before "
    "fighting again; **pull a defender back to the main fight** is to bring a player home from defending a split; **hand it on or keep it** is "
    "whether the first flag brought up is passed to another player to run or kept by the one who brought it; **stay and fight** (a team down) and "
    "**stay and kill** (a team up) are to keep fighting where it is; **retreat to the pit** is to fall back to its own Lord's room; **send more on "
    "the split** and **bring players back from the split** are to add players to its own split or call them home; **collapse on the split** is "
    "the main team putting more defenders on the other team's split by the read second than when the numbers were told. That last is not the "
    "split answer \"a collapse\", which is read from the defenders' side: more defenders on a split than it has players, who come and go again.",
    "- **The opening's rows** read a decision of the opening itself (from the gates, at the stand with the first flag, the first flag brought up) "
    "and take the result at a fixed time on the match clock, 5:00 or 8:00, not a set time after the decision. **Hold**, in both stand rows, is "
    "the first flag kept in hand at the stand 15 s or more before it is capped.",
    "- **The flag only held at home**: a boost case in which the team's \"run\" is a player holding its flag in its own base, which denies the "
    "other team nothing, while the rest fall back; the second row of each pair leaves these cases out.",
    "- **Their run, our answer read at 15 s (or 30 s)**: the call is read 15 (or 30) seconds after the other team's runner set off: by then had "
    "we sent a runner, started a double run, or sent nobody yet. **Read 15 s (or 30 s) after our cap**: the same, counted from our own cap "
    "while their flag is still coming.",
    "- **Down on numbers from a runner away or players on the way**: fewer players where the two main teams meet, because a runner is away or "
    "players are walking back (resurrected or returning from a split).",
    "- **The answers to a split**, read 20 s after the split is told (the second the defending team could first have answered it; the result is then read 60, 90 or 180 s after the split is told), by how many of the split stand on the defenders' "
    "ground and how many defenders are on it: **nobody coming**; **a defender on his way** (nobody there yet, but one arrives within 20 s); "
    "**one defender, a monk** or **one defender, not a monk** (one against a split of one); **one defender** (one against a larger split); "
    "**two monks** (two backline monks against a larger split); **fewer than the split** (any other number below the split's); **mirror** "
    "(as many defenders as split players); **add one** (one more defender than split players, who comes and stays); **two or more extra**; "
    "**a collapse** (more defenders than split players who come and go again); **the whole team**.", ""]


def classic_fails(k):
    """The Classic line's count of failing rows, each named (the readability test, round 9 item 8): a row on the owed list with the step that owes it
    and what it is, any other by its id. The families job writes the names (tools/golden/families.sh `record`: key.owed, key.failing_not_owed); a run
    file older than that carries the count alone, and the page says the names are not in it rather than leaving them out silently (R-460)."""
    n = k.get("classic_fail") or 0
    if not n: return "0 fail"
    if "owed" not in k and "failing_not_owed" not in k: return f"{n} fail; this run's file does not name them"
    owed = []
    for o in k.get("owed") or []:                         # "<id>: owed by <step>, since <date>; <state>[ (<what>)]"
        m = _re.match(r"(\S+): owed by (.+?), since (\S+); (\S+)(?: \((.*)\))?$", o)
        if not m: owed.append(o); continue
        rid, by, since, state, what = m.groups()
        if state == "fails": owed.append(f"{rid}" + (f" ({what})" if what else "") + f", owed by {by} since {since}")
    names = owed + [f"{rid}, not owed" for rid in k.get("failing_not_owed") or []]
    if len(names) != n: names.append(f"the run counts {n}, its file names {len(names)}")
    return f"{n} fail: " + "; ".join(names)


def stand_in_weights():
    """The stand-in's seven weights as the last run fitted them (cases.prices, stored in data/model/flag_cases.json under "prices"), in win points from an
    even position, each with its spread across the ten groups of matches, and its own held-out test; said as missing when the file is not here."""
    P = (_load(os.path.join(MODEL_DIR, "flag_cases.json")) or {}).get("prices")
    if not P or len(P.get("beta") or []) != 7: return " The weights are not here (data/model/flag_cases.json holds no \"prices\" of seven)"
    import cases as CS
    parts = "; ".join(f"{name} {25 * b:+.1f} (spread {25 * sp:.1f})" for name, b, sp in zip(CS.PRICE, P["beta"], P["spread"]))
    return (f". The last run's weights, in win points from an even position (fitted on {P['rows']:,} positions; the spread is across the ten groups "
            f"of matches; each is the worth of being one unit ahead of the other team, so for the death penalty one death's worth less of it on the team, and for a pit NPC "
            f"one more of theirs lost than of ours): {parts}. On matches the weights never saw they name the winner {100 * P['accuracy']:.0f}% of the time (log loss "
            f"{P['logloss']}, against {P['logloss_strength_only']} from the strength gap alone)")


def family_lines():
    import learning as LR
    both = os.path.isdir(os.path.join(MODEL_DIR, "prices_model"))
    run = _load(os.path.join(MODEL_DIR, "families_run.json"))
    L = []
    if run:
        k, t = run["key"], run["truths"]
        L += [f"Last read: {(run.get('matches') or 0) - (run.get('tests_only') or 0)} counted matches, {run.get('plays') or 0:,} plays, {run.get('errors')} stopped with an error; "
              f"{k['classic_pass']} of the moments Denning graded Classic (the ones the engine must read as he did) read as he read them ({classic_fails(k)}); "
              f"{t['hold']} known truths (statements about the game he approved, which the plays must bear out) hold ({t['fail']} fail, {t['not_clear']} not clear, {t['too_few']} too few to call).", ""]
    L += ["One row a test. **Advice** = the call the nearest cases favoured, by how often it was each call, counted over the cases where the advice was clear. **Matched** = cases where the team's own call was "
          "that call, of the cases where the advice was clear. " + ("The two last columns say" if both else "The last column says") + " how the teams that matched the advice fared against those that did "
          "not, in win points, with the 90% range from drawing whole matches again" + (", on each price." if both else "."), ""]
    tally = {"the stand-in": {v: 0 for v in LR.VERDICTS}, "the win model": {v: 0 for v in LR.VERDICTS}}
    for title, fname in LR.FAMILY_FILES:
        a = _load(os.path.join(MODEL_DIR, fname)); b = _load(os.path.join(MODEL_DIR, "prices_model", fname)) if both else None
        if a is None: L += [f"### {title}", "", f"Not read yet (data/model/{fname} is not here).", ""]; continue
        ta, tb = LR.family_tests(a), dict(LR.family_tests(b)) if b else {}
        cases = a.get("cases", sum(x.get("cases", 0) for x in (a.get("scenarios") or {}).values()) or "?")
        L += [f"### {title}", "", (f"{cases:,}" if isinstance(cases, int) else str(cases)) + " cases read in all" + LR.FAMILY_NOTES.get(fname, "") + ".", "",
              "| The situation and the second the result is read at | Advice | Matched | On the stand-in |" + (" On the win model's prices |" if both else ""), "|---|---|---|---|" + ("---|" if both else "")]
        for name, x in ta:
            name = _re.sub(r"^(Up|Down) at the main fight", lambda g: g.group(1) + " in players at the main fight", name)
            adv = "; ".join(f"{call} {n:,}" for call, n in sorted((x.get("advice") or {}).items(), key=lambda kv: -kv[1])) or "none clear"
            y = tb.get(name)
            tally["the stand-in"][LR._verdict(x)] += 1
            if b: tally["the win model"][LR._verdict(y)] += 1
            L.append(f"| {name} | {adv} | {x.get('matched', 0):,} of {x.get('rows', 0):,} | {LR._test_words(x)} |" + (f" {LR._test_words(y) if b else 'not read in this run'} |" if both else ""))
        L.append("")
    say = lambda cn: ", ".join(f"{cn[v]} {v}" for v in LR.VERDICTS if cn[v]) or "none"
    L += [f"**In all, on the stand-in: {say(tally['the stand-in'])}." + (f" On the win model's prices: {say(tally['the win model'])}.**" if both else "**"), ""]
    return L


# ---- tier 3: execution
def execution_lines():
    a = _load(os.path.join(MODEL_DIR, "attempts_cases.json")); p = _load(os.path.join(MODEL_DIR, "pressure_cases.json"))
    L = []
    if p: L += [f"{p.get('spikes', 0):,} spikes and bursts read in {p.get('matches')} matches ({p.get('spike_killed', 0):.0%} killed), and {p.get('deaths_no_spike', 0):,} deaths with no spike. "
                "**A time a player was kept in danger** is the enemy holding a player's health at 225 or under for a second or more, with 90 or more "
                "landing on him (hits and degeneration) inside 3 s, outside any spike; it ends when nothing lands on him for 6 s. These are the "
                "attempts that kill without a spike.", ""]
    if not a or not a.get("parts"): return L + ["The checks of the kinds of missed chance are not here (data/model/attempts_cases.json).", ""]
    L += ["Each row is one kind of missed chance or good play, checked against the result it should go with: \"with\" and \"without\" are the attempts where it "
          "was and was not so (how many, and the share that killed, in percent); the difference is in points of that share, with its 90% range, and is read against like attempts (the same "
          "players in the same matches, where a kind is checked that way), so it is not always the plain gap between the two shares. A kind that "
          "**passes** goes the way it should on matches drawn again: its 90% range lies wholly on the side it should, **and** it goes the right way "
          "in at least 9 of the 10 fixed groups of matches (the **Groups** column); a range on the right side with fewer groups right still **fails**, "
          "and a range wholly on the wrong side **reads backwards**. \"With\" and \"without\" count only the attempts where the kind could arise at "
          "all (for \"a prot ready and not cast on him\": with, a prot ready and none cast; without, a prot cast on him in time; for \"Deep Wound carried\": with, not on him in time, without, on him in time; for a block or spell "
          "immunity: without, a spike of the same make with none up; for \"an interrupt ready and the skill went off\": with, an interrupt ready and the skill "
          "not stopped, without, the skill interrupted and no ready interrupt let it go), so the two need not add "
          "to the section's count; one that **fails** is said on the match report's lines for a death only where Denning ruled it a fault, and "
          "waits otherwise (docs/REDESIGN.md, \"What waits\").", "",
          "In the rows, **him** is the player the attack was on, and **his** team the defending one. **Standing** says what kind of thing a row is: "
          "**a fault by his ruling**, a thing Denning has ruled a fault of the defending team (Deep Wound left on him with a removal ready; a stance of his own that makes him take more damage, such as a warrior's Frenzy, up as "
          "the attack lands); **a why of "
          "the attack's**, a reason the attack killed or failed that lies with the attackers and blames nobody (Deep Wound carried, meaning the "
          "attacking team brings Deep Wound on its bars and did not land it on him in time; and a spike thrown into a block or spell immunity up on him: the "
          "block is his skill, but throwing the spike into it lies with the attackers. The block row counts only spikes in which attacks are more than a third "
          "of what was aimed at him and landed, attacks and spells together, R-831: \"over a third of the spike attacks\"; the spell immunity row only spikes "
          "with a spell in them, \"the spike with spells in it\"); **context: the attack's good play**, a good play of the "
          "attackers set against every other attempt, kept as context: **Shadow Shroud** (an Assassin's elite hex: for 2 to 7 s he cannot be the "
          "target of enchantments, so no protection spell can be put on him) and **a monk of his stopped** (one of his team's backline monks in "
          "reach of him, at the spike itself: knocked down; dazed; his heals and prots disabled; or under a hex that stops his next spell); **the attack's good play**, a good play of the attackers Denning ruled is said as one, set against like attempts (pressure on his monks: a prot or heal of theirs "
          "for him interrupted, a monk knocked down); **the strip that matters**, a removal of his protection or heal by the attackers that came at the "
          "moment that counts; **damage like any other, no strip**, a damaging removal that took neither a prot nor a heal that matters, counted as "
          "plain damage (Denning's ruling): its row checks only that such a spike, the strip's damage in its sum, kills more often than a spike with no strip at all; **a fault (checked)**, a missed chance of the defenders told as a fault only while this check passes; "
          "**not a fault**, a missed chance Denning ruled is not asked of them, kept as evidence: **an interrupt ready and the skill went off** is the "
          "defending team holding an interrupt ready while the attack's skill went off on a burst on a hurt player (a missed interrupt is a fault "
          "on a spike only, never on a burst).", ""]
    head = None
    for name, v in a["parts"].items():
        sec, _, kind = name.partition(" | ")
        if sec != head:
            head = sec
            L += ["", "**" + clean(_re.sub(r"^[A-Z][0-9]+[.] ", "", sec)) + "**", "", "| Kind | Standing | Should | With | Without | Difference (90% range) | Groups | Check |", "|---|---|---|---|---|---|---|---|"]
        w, wo = v.get("with") or [0, 0], v.get("without") or [0, 0]
        rg = v.get("range") or [None, None]
        diff = f"{v['difference']:+.1f} ({rg[0]:+.1f} to {rg[1]:+.1f})" if v.get("difference") is not None and rg[0] is not None else ""
        gr = v.get("groups_right"); grs = f"{gr[0]} of {gr[1]}" if isinstance(gr, list) and len(gr) == 2 else ""
        L.append(f"| {clean(kind or sec)} | {clean(v.get('status', ''))} | {v.get('should', '')} | {w[0]:,} ({w[1]:.0f}%) | {wo[0]:,} ({wo[1]:.0f}%) | {diff} | {grs} | {v.get('verdict', '')} |")
    L.append("")
    return L


# ---- the deaths model
def deaths_lines():
    import nodes as N
    s = _load(os.path.join(NODE_DIR, "deaths.json"))
    if not s: return ["(no deaths model yet)", ""]
    v = s["validation"]; g, b = v["glass box"], v["simple baseline"]
    L = [f"{s['rows']:,} rows (one per living player every 3 s; the rows with no death in the next 10 s kept one in four, each counted four times), {s['events']:,} of them followed by the player's death within 10 s "
         f"(a death is counted in each of the three or four rows before it, so this is not a count of deaths), {s['matches']} matches. Held out by match: AUC {g['auc']} against "
         f"{b['auc']} for a plain baseline model that knows only current health and damage taken in the last 3 s{': better than that baseline' if v['verdict'].startswith('adds') else ': no better than that baseline yet'}.", "",
         "Read from the player's own team's side. The win model takes one number from it: enemy minus own expected deaths in the next 10 s. It gives no "
         "advice and names no fault: why a player died, and what would have saved him, is the execution reading's answer, death by death.", "",
         "| Input | Read from | Reading |", "|---|---|---|"]
    ctx = set(N.MATCH_FIXED["deaths"]); seen = set()
    for t in sorted(s.get("terms", []), key=lambda t: -(t.get("importance") or 0)):
        if "&" in t["term"] or t["term"] in seen: continue
        seen.add(t["term"])
        if len(seen) > 14: break
        kind = "context (fixed for the match)" if t["term"] in ctx or t["term"] == "strength_gap" else "the moment"
        cv = [c for c in t.get("curve") or [] if c.get("from") is not None]
        rd = f"{cv[0]['points']:+g} points at {cv[0]['from']:g}..{cv[0]['to']:g}; {cv[-1]['points']:+g} at {cv[-1]['from']:g}..{cv[-1]['to']:g}{shape(cv)}" if len(cv) >= 2 else ""
        L.append(f"| {clean(t.get('description')) or t['term']} | {kind} | {rd} |")
    L += ["", "Reading: the curve in points of the chance of dying for an otherwise even case, at the input's low end and at its high end. "
          "An input read from **context (fixed for the match)** is a count of skills on the bars, so its curve says which builds die more or less, "
          "not what those skills do in a fight: a curve that peaks or dips in the middle (one enemy interrupt skill, say) marks a kind of build, and no "
          "GvG reason is claimed for its shape.", ""]
    return L


# a win model input whose direction is not a cause (the readability test of 2026-11-28: "more of your footmen lost, higher chance" reads as backwards)
WIN_NOTES = {"pit_pressure_diff_smooth": " (a reaction: more of own team in the enemy pit goes with a lower chance, most likely because a team "
                                         "that is behind goes there to catch up; it is not a cause)",
             "footmen_lost_diff": " (a reaction, never a price: on its own a footman is worth nothing to who wins, and beside the pit NPCs its price runs "
                                  "backwards; the families' price of a position leaves footmen out)"}


def win_model_lines():
    w = _load(os.path.join(REPO, "data", "model", "wp_model.json"))
    if not w: return ["(no win model yet)", ""]
    v = w["validation"]; so, gb = v.get("strength only", {}).get("all", {}), v.get("glass box", {}).get("all", {})
    L = [f"{w['rows']:,} rows (one per team per 15 s), {w['matches']} matches, {len(w['variables_in_use'])} variables in use (the 20 that move the reading most are shown). Held out by whole match: "
         f"log loss {gb.get('log_loss')} against {so.get('log_loss')} for strength alone; accuracy {gb.get('accuracy', 0):.0%} against {so.get('accuracy', 0):.0%}.", "",
         "Importance = the variable's average absolute contribution to the win chance across every row, in log-odds (0.8 is large, 0.1 small); "
         "it says how much the variable moves the reading, not which way. Direction = the sign of its curve from low to high value "
         "(+ means more of it goes with a higher win chance for own team). A direction is what goes with winning, not what wins: a line marked "
         "\"a reaction\" (where one is) reads backwards if taken as a cause. A pairing's effect depends on both its variables at once, so it has no single "
         "direction and that column is blank. Pairings are not chosen by hand: the model keeps a pair where the data shows the two together "
         "move the chance more than each does alone, so no GvG reason is claimed for which variables are paired (the coming boost's morale with the "
         "Lord's figures, say, both weigh most late in a match).", "",
         "| Variable | Kind | Importance | Direction |", "|---|---|---|---|"]
    import features as F
    desc = dict(getattr(F, "DESCRIPTIONS", {}))
    for t in w["terms"]:                                  # a single variable's own description, so a pairing can name both of its parts
        if "&" not in t["term"] and t.get("description"): desc.setdefault(t["term"], t["description"])
    for v in getattr(F, "VARIABLES", ()) or ():           # every variable's definition, where the module lists them as (name, words, ...)
        if isinstance(v, (tuple, list)) and len(v) >= 2 and isinstance(v[1], str): desc.setdefault(v[0], v[1])
    fixed = {"strength_gap", "lord_dps_own", "lord_dps_enemy", "healing_monks_own", "healing_monks_enemy", "spike_build_own", "spike_build_enemy",
             "map_flag_run", "map_pit_to_stand", "map_bases_apart", "period"} | {v for v in w["variables_in_use"] if v.startswith("flux_")}
    for t in sorted(w["terms"], key=lambda t: -(t.get("importance") or 0))[:20]:
        kind = "pairing (two variables together)" if "&" in t["term"] else ("context" if t["term"] in fixed else "state")
        first = lambda x: _re.split(r"\.\s+(?=[A-Z])", clean(x))[0].rstrip(".")       # the first sentence: the definition, not the history
        def one(n):
            if n.endswith("_smooth") and n[:-7] in desc: return first(desc[n[:-7]]) + ", smoothed: the middle of its last three readings"
            return first(desc.get(n, n))
        d = " TOGETHER WITH ".join(one(n.strip()) for n in t["term"].split("&")) if "&" in t["term"] else one(t["term"]) if t["term"] in desc or t["term"].endswith("_smooth") else first(t.get("description") or t["term"])
        cv = [c for c in (t.get("curve") or []) if c.get("from") is not None]
        direction = ("+" if cv[-1]["points"] > cv[0]["points"] + 1 else "-" if cv[-1]["points"] < cv[0]["points"] - 1 else "flat") if len(cv) >= 2 else ""
        L.append(f"| {d}{WIN_NOTES.get(t['term'], '')} | {kind} | {t.get('importance', 0):.3f} | {direction} |")
    L.append("")
    return L


# ---- round 5's stored records (no play reads them, R-496): what each holds, in game terms (the readability test, ENGINE_NOTES 35)
def records_lines():
    return [
        "Two records are kept beside the plays of every match. Nothing in the match report reads them yet: Denning has ruled that no new reading is "
        "used until he says it is ready, so the families and the execution reading above are unchanged by them. They are what the next readings will "
        "be built on: **the kill to make** (who can kill whom, from the players each side has on the spot) and **each decision** (a flag run, a split, "
        "what a team does after its own cap) told by what it did to those numbers. The coverage report written at the end of every full run of the engine over all the counted matches (a trial "
        "or a Train batch) counts the match seconds each kind of play, and now each kind of decision, takes up, and the seconds in none.", "",
        "**Words used below.**", "",
        "- **The counted matches** are as in the glossary.",
        "- **A backline monk** is told by his bar, never by his party slot or name: a Monk whose elite is a healing or protection one (or, with no "
        "elite seen, more healing and protection skills than smiting ones). A smiting monk is damage. **A damage dealer** is every other player: "
        "warriors, rangers, assassins, dervishes, paragons, mesmers, necromancers, elementalists, smiting monks and damage ritualists alike, one "
        "each. A healing or protection ritualist is on the monk side, not a damage dealer (the ritualists by their bars, below); the energy bands "
        "and \"the lower backline monk\" read backline monks only, never a ritualist.",
        "- **A fight** is as in the glossary's **the main fight**: players linked to one another within casting range (about 1,250 units), allies and "
        "enemies alike, a linked set holding both teams, followed from second to second (Denning's rule, R-1110). The players of a team in no fight "
        "are put in **groups** of their own team, each player within 1,600 units of another. **The main team** of a team, in both records, is the "
        "glossary's **main**: its players who are not away (below), wherever they stand, the group responsible for the flags. **The main fight** is "
        "the fight holding most of each team's main team; every other fight is a side fight (a split and its answer, a fight over a flag carrier, a chase). "
        "The win model's older main group and main fight (by distance alone) are not used here.",
        "- **Away**: a player who is not in his team's main team, with the reason: running a flag, on a split, answering the other team's split, "
        "gone back to base, or dead. In the kill-to-make record a fight is read from where the players stand: a side's **bodies** in a fight are its "
        "living players standing in that fight, less a runner passing through it; every other player of its team is listed as away from that fight "
        "with his reason, and one standing in his team's main fight while this fight is a side fight reads \"at the main fight\". So a split's "
        "players are the bodies of the side fight they are in. In the decisions record a team is a body down or up on the errand rule below: a team "
        "whose runner is away has one player fewer at home. **An errand** is a flag run, from the runner's set-off until he is back with his team for 12 s (or dead): a runner counts "
        "away once he stands more than 1,300 from every team mate who is not on an errand himself.",
        "- **A state** of a fight is the stretch in which the same players stand on both sides with the same attackers; it ends when anyone joins, "
        "leaves or dies, or a weapon character picks up or drops a flag. **The seconds held** is how long the present state has lasted.",
        "- **Energy bands**: gvg.report estimates each player's energy every two seconds. A backline monk's estimate is taken against a full pool of "
        "62 energy for every monk (Denning's ruling; the engine used to read each monk's full pool from his own readings, which came out too low, 25 or "
        "42, for a monk who never put on his high-energy set) and put in one of four bands: 12 or under, 13 to 28, 29 to 38, 39 and over. A side's "
        "band is that of its lower backline monk. The win model below still reads monk energy on the engine's older scale (what each monk would "
        "have if he swapped to his high-energy weapon set, 72 at most) and moves to this pool only when the price is next fitted.",
        "- **The pit** (also in the glossary) is the room in each base where the Guild Lord stands with his guards (two knights, two archers and the "
        "Bodyguard).", "",
        "### The kill to make: who can kill whom, second by second", "",
        "For every second, every fight, and each side of it, the record keeps:", "",
        "- **Bodies**: the side's living players standing in that fight, less a runner passing through it (a runner on his way back is not a body, "
        "even inside the group).",
        "- **Attackers**: the bodies less any weapon character carrying a flag (a warrior, a ranger, a dervish, a paragon, an assassin who "
        "fights with dagger attacks, told by his bar (a caster assassin is not one), or a spear ritualist). Denning: a weapon "
        "character with the flag still soaks damage, so his team is not a player down when defending, but he cannot attack, so three against two "
        "with one of them carrying is two against two for the kill. **The player difference** for a side's own kill is its attackers less the other "
        "side's bodies.",
        "- **Damage and monks, counted in halves** (Denning's ruling on Ritualists, told by their bars): a damage dealer, a smiting monk or a spear "
        "ritualist (elite Spirit's Strength) is one damage; a backline monk, or a healing or protection ritualist (Restoration Magic or Communing: "
        "Weapon of Remedy, Shelter, Union) is one monk. The **hybrid ritualist** (a Restoration elite such as Spirit Light Weapon, with three or more "
        "Channeling damage skills, often with Bloodsong) counts as half a damage and half a monk at the same time. Denning's later word narrows the "
        "monk half: the hybrid's half monk matters only in small fights (at the main fight his defence makes little difference, unless against a hex "
        "build). A side's kill is weighed as its damage against the other side's monks, so a hybrid adds half a damage to his own side's kill and half a "
        "monk to the defence the other side must kill through. The record counts him so everywhere, as first ruled, and keeps the hybrids apart so "
        "the small-fight rule can be applied once the line for a small fight is read from the data and put to him.",
        "- **The monk's energy**: both sides' bands, now and at the start of the present state. Denning: two damage can kill one monk when the monk's "
        "side is outnumbered, or when the monk is low on energy; the band is how the second is read.",
        "- **Why the numbers are what they are**: nobody away (the numbers even), a runner, a split or its answer, a death, other, or more than one of these, for each side.",
        "- **The size of the fight** (the larger side's bodies: four or fewer, five or six, seven or eight) and **the seconds held** (10 or under, 11 "
        "to 20, 21 to 40, over 40): the longer a numbers edge is held, the more it kills.",
        "- **Kills ahead so far**: the team's kills less its deaths before that second (behind or level, 1 to 3 up, 4 or more up). Every table is "
        "also shown split this way, because a team well up keeps killing even with its runner away; it is not one of the conditions a second is "
        "matched on.",
        "- **The main fight, and a clean second**: whether this is the main fight, and whether nobody of either team is on a split or answering one.",
        "- **Dealers on each backline monk**: how many enemy damage dealers are on him, each second, counted two ways: by attacks (attack starts and "
        "damage) and by any act (also spells cast at him and skills landed on him). A dealer counts as on the player his last such act was aimed at, "
        "for 3 s after it.",
        "- **The level as first ruled**: Denning's first rule for the kill to make, read from the counts alone. It is kept beside **the name from "
        "the edge** (the measured one, below) to count the seconds where the two disagree. Counted in halves: *expected* where the side "
        "has two or more damage more than the other side's monks; *a chance* at one and a half more, or one more against a lone monk whose side is "
        "outnumbered in that fight or who is low on energy; *not expected* otherwise; both sides at one and a half more read *a chance for both*.", "",
        "**The measured rate.** Seconds alike in all of the above (the side's damage less the other side's monks, the other side's monks, the player "
        "difference, the other side's band, why the numbers are uneven, the size, the seconds held, both bands at the state's start) are pooled over "
        "the counted matches. For each such set "
        "the record gives the kills a minute the side makes, the kills it takes in the same seconds, and **the edge** (the first less the second), "
        "each with its 90% range: the matches are drawn again at random 300 times (a match may come twice), the figure is worked out on each draw, "
        "and the range holds the middle 90% of those figures, so one match cannot make a figure. A match is never read against figures that include itself: its seconds are read "
        "from figures built on the other matches only (held out by whole match, as everything on this page). The name comes from the edge "
        "(Denning's ruling that \"expected\" is said of the edge): **expected** where the range lies wholly above nought (the side clearly kills more "
        "than it loses), **even: kills both ways** where the range takes in nought (this also covers seconds where neither side kills), **not expected** where it lies wholly below. In the record's table, a set seen in fewer "
        "than 30 matches reads **too few**, never \"even\" (30 matches; the families' rules differ: a call counts from 30 cases in 15 matches, and a test needs 30 cases on each side). When one second "
        "is read, it is matched on the most exact set that reaches 30 matches, leaving out first why the numbers are uneven, then the energy bands (the other side's band now, and both sides' at the state's "
        "start), "
        "then the seconds held, then the player difference, then the size; it reads too few only when even the fewest conditions do not reach 30. \"Low on energy\" "
        "has no figure from Denning yet: until he gives one it is taken as the lowest band, 12 or under, and said so wherever it is used.", "",
        "### Each decision, by what it did to the numbers", "",
        "Denning: the decisions that create the situations (flags, splits) are made to get to the ratios a team wants in order to kill. So the unit is "
        "the decision. A team's decisions overlap almost always (a run inside the wait after a cap, a split while a flag is out): each decision keeps "
        "its whole window and lists the other decisions of its team whose windows meet it, and a second inside two windows counts in both. The kinds:", "",
        "| Kind | From | To |", "|---|---|---|",
        "| flag run | the runner leaves his team (the pickup where no set-off is read) | the last carrier back with his main team for 12 s, or dead |",
        "| double run | a second runner sets off before the capper could be back (Denning's definition) | both runners back |",
        "| after our cap | the team's own cap | what ended the wait: its runner set off, its lead on flags gone, a morale boost, a death on its side, its next cap, the match over |",
        "| flag on the ground | after its own cap, the team's flag for its next run lies dropped on the field, the team ahead on flags and nobody of its own running | picked up, returned, the lead gone, one of its own setting off, or the match over |",
        "| split | the first member leaves the main team | its players rejoin the main team, die, or are back on their own half of the map |",
        "| answer to a split | the first defender's first second defending (the split's arrival where nobody was sent) | the split's end |",
        "| flag in a fight | a carrier with the flag in a group holding enemy players | he caps, hands it off, drops it or leaves the fight |", "",
        "For every decision: the players in it; who was away and why, each second, and the seconds each team spent a body down and a body up; the "
        "first death in the window and the deaths each way after it; the same numbers over the 30 s before; what the kill-to-make record keeps for every fight over the window (bodies, attackers, damage and monks, bands); "
        "the flag tally (in flags, as in the glossary) and each team's pit guards lost at its start and end; both teams' lower monk band at its start and end; kills ahead at its "
        "start; and Denning's test of whether a run was possible at all (a choice only if a player who has carried a flag this match is alive and "
        "free, the flag is at home or in a living player's hands, and the run fits before the other team's boost lands at the team's usual pace, which is the walking speed of its runs captured so "
        "far in the match (set-off to cap over the walk, the player's own runs first; with no captured run yet the test is not read, and said); "
        "otherwise \"could not run\", with why). A \"stay\" is a team sitting after its own cap with all eight, ahead on flags and nobody running, "
        "instead of sending its runner. No decision is labelled a stay: \"after our cap\" keeps the wait from the cap to the set-off in seconds, and "
        "the seconds of that wait that were a stay, so any length can be read and the spread shown; \"flag in a fight\" keeps which of three trades the carrier made (carried it in, handed it off, dropped "
        "it), none of them a fault. When both teams have players out at once, which side is \"the split\" and which \"the answer\" is not yet ruled: "
        "the other team's overlapping splits are listed and nothing is called.", "",
        "The decisions record also keeps one block a match beside the decisions, **the bodies block**, which holds, second by second, each team's dead, who is on a split or answering one, each errand and the "
        "second the runner left his team, the main team's lower monk band and the damage taken by the team's players other than a runner who is away: the cost of a flag run "
        "(deaths each way while the runner is away, damage taken, monk energy) is read from it.", "",
        "A decision does not carry the kills a team would usually make with those numbers: they come from the kill-to-make figures above, applied to the "
        "seconds the decision kept, so a decision can be read as kills bought or given up.", ""]


def render():
    today = datetime.date.today().isoformat()
    L = [f"*Generated by tools/replay_analysis/modelpage.py ({today}); don't edit. The design is in docs/SPEC.md, the rulings in docs/RULINGS.md.*", "",
         "# The model: structure", "",
         "The engine answers two questions about a match moment. **The macro answer** (what should the team have done) comes from the families: each reads a "
         "kind of decision from the replay and judges the call a team made against the nearest cases of other matches. **The micro answer** (what went "
         "wrong in carrying it out) comes from the execution reading: every kill and every death told by its whys. Three things are fitted: the "
         "win model, which says who is winning and by how much; the deaths model, whose reading the win model takes in as who is winning the fight; and "
         "the stand-in, the small price of a position that every family row is priced on (seven weights, below). Everything else on the page is "
         "counted or compared, not fitted.", "",
         "Denning is the GvG player whose rulings, marks and tested results the engine follows; where the page says \"Denning ruled\", it is his "
         "word on the game, not a figure from the data.", "",
         "## How to read this page", "",
         "- **Clear advice**: at a case, each call the team could have made is priced on its nearest cases (at least 30 cases from 15 matches "
         "for a call to count), and the advice is clear where the best call's worth beats the next best's by more than the 90% range of that difference (1.645 "
         "standard errors of the difference: the difference's whole 90% range lies above nought) and the case is not an unusual spot (its own chance of winning lies inside the middle 90% of its nearest cases'). "
         "**The second the result is read at** (60, 90 or 180 s on) is how long after the decision the change in the chance of winning is taken.", "",
         "- **better**, **worse**, **no clear difference**: where the advice was clear, the teams whose call matched it did better (the 90% range lies wholly "
         "above 0), worse (wholly below), or neither, on matches the advice never saw. **too few to call**: fewer than 30 cases on either side.", "",
         "- Each row is priced and its advice found on its own: the same situation read at another second (60, 90 or 180 s on) can favour another call, "
         "and the counts of a row are its own cases. **Matched** counts the cases where the team's call was the advice, of the cases where the advice was clear.", "",
         "- A reading is a reading, not advice, until its own situation's test reads better. A test that reads worse is looked into before anything is built on it.", "",
         "- Every test figure is from matches the model or the advice never saw (held out by whole match).", "",
         "## Glossary (the measured terms in game language)", ""]
    L += [f"- **{k}**: {v}" + (stand_in_weights() if k == "the stand-in" else "") for k, v in GLOSSARY]
    L += ["", "## The families (the macro answer)", ""] + FAMILY_WORDS + family_lines()
    L += ["## Execution (the micro answer)", ""] + execution_lines()
    L += ["## The deaths model: does this player die in the next 10 s?", ""] + deaths_lines()
    L += ["## The win model", ""] + win_model_lines()
    L += ["## Stored for the next readings: the kill to make and each decision", ""] + records_lines()
    L += ["## What waits", "",
          "Readings held until more matches are trained (the flag cards for a flag in hand and for a double run from the sender's side, the kinds of missed "
          "chance that fail their check, the decision to split at all, discovery of new variables on the families) are listed with the line each waits for "
          "in docs/REDESIGN.md, \"What waits, and when each is taken up\"; Claude reads that list against every batch's report.", ""]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w").write("\n".join(L) + "\n")
    _index()
    return OUT


def _index():
    p = os.path.join(REPO, "knowledge", "index.json")
    idx = _load(p) or []
    if not any(x.get("id") == "model" for x in idx):
        idx.append({"id": "model", "title": "The model: structure", "file": "model.md", "group": "Structure", "tab": "model"})
        json.dump(idx, open(p, "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    print(render())

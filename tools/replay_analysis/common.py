"""Shared constants and skill helpers for the replay analysis engine, so every layer uses the same thresholds.

Distances are game units, times seconds unless named *_t (tenths). Thresholds are Denning's anchors where he gave one
(knowledge/tactics.md), otherwise first guesses to calibrate on data/review_labels.json and, after the bulk pull, on
benchmarks."""
import collections, json, os

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIT_BUILD = False         # the fifth round (R-1071): the price fit's build behind a switch; off, the engine reads as before (F1 owns this line; F2, F3 read getattr(common, "FIT_BUILD", False))


# ---- the Python and libraries a run uses (the switch to 3.14, 7 December 2026): hashed into every cache key (cache.code_key,
# cache.fit_key) and into the parts folder of a stopped reading (moments._engine_key), so an entry built on one Python or one set of
# libraries is never read by another. Read from the installed packages' metadata, so nothing heavy is imported for it.
RUNTIME_LIBS = ("numpy", "pandas", "scikit-learn", "scipy", "interpret-core")


def runtime():
    """'python 3.14 | numpy 2.5.5 | pandas 3.1.2 | ...' for the running interpreter (a library not installed shows as 'none')."""
    import sys
    from importlib.metadata import version, PackageNotFoundError
    parts = [f"python {sys.version_info.major}.{sys.version_info.minor}"]
    for lib in RUNTIME_LIBS:
        try: parts.append(f"{lib} {version(lib)}")
        except PackageNotFoundError: parts.append(f"{lib} none")
    return " | ".join(parts)


def pool(processes=None, *args, **kwargs):
    """Every multiprocessing pool of the engine is made here, its start method said once: fork on Linux (the GitHub runs; what
    Python 3.13 did by default, and 3.14 changed Linux's default to forkserver), the platform's own default elsewhere (spawn on
    Windows and macOS). The two pools that ask for spawn themselves (moments.run_all, parallel.py) keep it."""
    import multiprocessing, sys
    return multiprocessing.get_context("fork" if sys.platform.startswith("linux") else None).Pool(processes, *args, **kwargs)

# ---- which matches count (Denning, session 4u): replays played before TRAIN_FROM are left out of training and of
# every benchmark built from replays; new picks come from PICK_FROM on. Team strength and lineup ratings still use every
# stored result (they only rate who is good). Dates are the replay index's UTC dates.
# The line is 6 September (R-864, settling R-673; it was 1 September): from there every stored match has an energy record.
TRAIN_FROM = "2026-09-06"
PICK_FROM = "2026-09-07"
# Three games of 3 to 5 September hold rows he marked (xxx v NwAy, Men v NwAy, QenK v Fun): kept as tests only (R-866). A full run and the
# development set still read them (`read_ids`), so the review key is scored on them; they are in no case, no figure and no training set
# (`counted` takes them out of a plays file, and no other pool holds them: `replay_ids` is the counted matches alone).
TESTS_ONLY = ("62c3fad6-2ebb-5a65-ae51-186c08822dc4", "b5760ac4-e21a-54d0-a6ea-d6b5bb0d0e5d", "7ff01864-64ea-5d6a-a396-a959c9673701")
_INDEX = None


_HENCH = None


def henchman_games():
    """Ids of the stored replays in which a team fields a henchman (R-476, R-477: not reviewed, not learned from),
    from data/model/henchman_games.json (written by `integrity.py henchmen`). A stored replay that the scan has not
    read is counted aloud, once (R-460): it would otherwise slip into the pools unchecked."""
    global _HENCH
    if _HENCH is None:
        try: h = json.load(open(os.path.join(REPO, "data", "model", "henchman_games.json"), encoding="utf-8"))
        except (OSError, ValueError): h = {"games": {}, "read": []}
        _HENCH = set(h["games"])
        unread = [k for k in (_INDEX or {}) if k not in set(h["read"])]
        if unread: import sys; print(f"common: {len(unread)} stored replays have not been read for henchmen (run `python3 integrity.py henchmen`)", file=sys.stderr)
    return _HENCH


_CLOCK = None


def clock_games():
    """Ids of the stored replays whose clock cannot be trusted (R-989: the recorded length far short of the Lord's death, the base res drifting through
    the match), from data/model/clock_games.json, a list he ruled on. Left out of every pool and of training as the henchman games are. Without the
    file they would slip back in unseen, so its absence stops the run (R-460)."""
    global _CLOCK
    if _CLOCK is None:
        try: _CLOCK = set(json.load(open(os.path.join(REPO, "data", "model", "clock_games.json"), encoding="utf-8"))["games"])
        except (OSError, ValueError, KeyError) as e: raise SystemExit(f"common: data/model/clock_games.json, the list of the matches whose clock cannot be trusted, cannot be read ({type(e).__name__}): R-989, R-460")
    return _CLOCK


_TAKEN = None


def taken_in():
    """Ids of the stored replays a Train batch has taken in (R-901: fetching a match is not training on it), from data/model/counted.json, which only
    `batch.py add` writes (the Train batch with "add batch" = yes). A replay fetched since is stored and read by nothing: no run reads it, no case,
    figure or benchmark holds it, until the next batch takes it in. Without the file nothing could be told apart, so its absence stops the run (R-460)."""
    global _TAKEN
    if _TAKEN is None:
        try: _TAKEN = set(json.load(open(os.path.join(REPO, "data", "model", "counted.json"), encoding="utf-8"))["matches"])
        except (OSError, ValueError, KeyError) as e: raise SystemExit(f"common: data/model/counted.json, the list of the stored replays a Train batch has taken in, cannot be read ({type(e).__name__}): R-901, R-460")
    return _TAKEN


def replay_index(all_dates=False, tests=False):
    """{report id: index entry} of the stored replays that count: taken in by a Train batch (R-901, `taken_in`), without those before TRAIN_FROM and
    without the games in which a team fields a henchman (R-477) and those whose clock cannot be trusted (R-989); every stored replay with all_dates, the ones fetched and not yet taken in among
    them; with `tests`, the games kept as tests only beside the counted ones (R-866: what a full run reads)."""
    global _INDEX
    if _INDEX is None:
        import subprocess
        _INDEX = json.loads(subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:index.json"]))["matches"]
    if all_dates: return dict(_INDEX)
    hench, taken, clock = henchman_games(), taken_in(), clock_games()
    out = {k: v for k, v in _INDEX.items() if str(v.get("date", ""))[:10] >= TRAIN_FROM and k not in hench and k not in clock and k in taken}
    if tests: out.update({k: _INDEX[k] for k in tests_only()})
    return out


def replay_ids():
    """Ids of the stored replays that count (taken in by a Train batch, from TRAIN_FROM on, no henchman, a clock to trust)."""
    return list(replay_index())


def tests_only():
    """Ids of the games kept as tests only (R-866): stored, played before the line, read against his marks and counted in nothing. One that is not in the
    store stops the run (R-460: his marked rows would go unscored without a word)."""
    replay_index(all_dates=True)
    gone = [k for k in TESTS_ONLY if k not in _INDEX]
    if gone: raise SystemExit(f"common: {len(gone)} of the games kept as tests only are not in the stored replays ({', '.join(k[:8] for k in gone)}): fetch the replays branch again (R-460)")
    return [k for k in TESTS_ONLY if str(_INDEX[k].get("date", ""))[:10] < TRAIN_FROM]


def read_ids():
    """Ids a full run reads: the counted matches, then the games kept as tests only (R-866)."""
    return replay_ids() + tests_only()


def counted(D):
    """A plays file (`moments.py all`) without the games kept as tests only (R-866), for everything that counts, compares or fits: the cases, the reports,
    the truths. The gates that score his marks and the digest read the file whole. The same dict, changed in place and returned."""
    t = {r for r, m in D["matches"].items() if m.get("tests_only")}
    if t:
        D["matches"] = {r: m for r, m in D["matches"].items() if r not in t}
        D["records"] = [x for x in D["records"] if x["rid"] not in t]
        D["plays"] = [p for p in D["plays"] if p["rid"] not in t]
        D["flag_cost"] = {r: v for r, v in D["flag_cost"].items() if r not in t}
    return D


def period(rid):
    """The month a stored replay was played (YYYY-MM), for readings by period (Denning, November 2026 review: a model
    trained on one meta can mislead on the next; show whether readings hold across months). None if unknown."""
    e = replay_index(all_dates=True).get(rid)
    d = str((e or {}).get("date", ""))[:7]
    return d if len(d) == 7 else None


STRENGTH_BANDS = (("even (gap under 200)", 0, 200), ("moderate (200 to 600)", 200, 600), ("uneven (600+)", 600, 10 ** 9))


def strength_band(gap):
    """Which strength band a match sits in (Denning: whether a best play holds at the top and in close games)."""
    g = abs(gap or 0)
    return next(n for n, lo, hi in STRENGTH_BANDS if lo <= g < hi)


def counts(rid):
    """Whether a stored replay counts (played from TRAIN_FROM on, its clock to be trusted, R-989: so no batch lists such a match and no fit takes
    it); unknown ids count."""
    e = replay_index(all_dates=True).get(rid)
    return rid not in clock_games() and (e is None or str(e.get("date", ""))[:10] >= TRAIN_FROM)

# ---- geometry
CAST_R = 1250            # about spell range
IN_AREA = 322            # 'in the area' (knowledge/mechanics.md, Ranges): the largest offensive-spell area
FIGHT_RANGE = 1300       # players closer than this to a group member are in the same group
STAND_R = 1500           # around the flag stand
BASE_R = 2500            # around a team's res shrine
PIT_R = 1500             # around a Lord
NEAR_R = 1200            # "near" (escort, enemies in the way)
SPLIT_FAR = 2500         # away from the own main group
DEFEND_R = 1500          # a split defender

# ---- movement and the flag (measured on 24 matches: spawn to cap carries median 41 s over ~8,400 units)
RUN_SPEED = 270          # units per second, straight line, moving freely
CARRY_SPEED = 205        # units per second, straight line, carrying (25% slower plus pathing)
RES_EVERY = 120          # base res every 2 minutes of match clock
BOOST_EVERY = 120        # a morale boost every 2 minutes of holding the stand
STAY_THEIR_FLAG_S = None # the stay (R-1151, R-1162): it may start while their flag is at home or carried this long or less since its pickup (reading b of R9-7's count 5); None: no limit (the start decided at his word, Fable Analysis 60's batch read 1, section 6)

# ---- spikes and support (Denning's anchors)
SPIKE_BURST = (450, 2.0)        # damage within seconds on a healthy target: a spike, judged on prot timing
SPIKE_REACT = (250, 2.0)        # a burst a monk should react to (monk profiles, catches)
UNSAVEABLE_AI = (550, 0.35)     # armor ignoring damage within seconds: no prot or Infuse saves it
SURVIVABLE_AR = (400, 0.6)      # armor respecting within seconds on a shield set: should be survivable
SUPPORT_SHARE = 0.6             # a monk "in range" of a victim for this share of the alive seconds in the window
PRE = 15                        # seconds looked at before a death
CHAIN_GAP = 20                  # deaths of one team within this many seconds belong to one chain
AFTER_TIME = 15                 # a death within this many seconds after a res is "after time"

# ---- skills
PROT_SKILLS = {"Guardian", "Aegis PvP", "Shielding Hands", "Reversal of Fortune", "Spirit Bond PvP", "Shield Guardian PvP",
               "Life Sheath", "Aura of Faith", "Aura of Stability", "Protective Spirit", "Infuse Health",
               "Shield of Absorption", "Protective Bond"}
CRITICAL = PROT_SKILLS | {"Healing Burst", "Blessed Light", "Dismiss Condition", "Patient Spirit", "Word of Healing"}
BLOCKS = {"Guardian", "Aegis PvP", "Shield Guardian PvP"}
RUN_SKILLS = {"Enchanted Haste", "Illusion of Haste PvP", "Dash PvP", "Sprint", "Storm Djinn's Haste", "Charging Strike"}
GAP_CLOSERS = {"Death's Charge", "Sprint", "Rush", "Shadow of Haste", "Dash", "Death's Retreat", "Charging Strike", "Harrier's Haste"}
SNARE_CONDITIONS = {"crippled", "dazed"}
STRIP_SKILLS = ("Shatter", "Energy Surge", "Energy Burn", "Drain Enchantment", "Power Leak", "Signet of Disenchantment")

_DATA = None


def _skills():
    global _DATA
    if _DATA is None:
        data = json.load(open(os.path.join(REPO, "data", "skills.json")))
        rows = data["skills"] if isinstance(data, dict) and "skills" in data else data
        _DATA = list(rows.values() if isinstance(rows, dict) else rows)
    return _DATA


_KIND = None
def skill_kind(sid, name=""):
    """heal, prot, removal or other, from the skill data (attribute and what the skill removes)."""
    global _KIND
    if _KIND is None:
        _KIND = {}
        for s in _skills():
            k = "other"
            if s["name"].startswith(("Infuse Health", "Shield of Absorption", "Protective Spirit", "Reversal of Fortune")): k = "prot"
            elif s["attr"] == "Protection Prayers": k = "removal" if s.get("removes") and s["type"] == "Spell" else "prot"
            elif s["attr"] in ("Healing Prayers", "Divine Favor") or "Heal" in s["name"]:
                k = "removal" if s.get("removes") and "Hex" in s["name"] else "heal"
            elif s.get("removes"): k = "removal"
            _KIND[s["id"]] = k; _KIND[s["name"]] = k
    return _KIND.get(sid) or _KIND.get(name) or _KIND.get(name + " (PvP)") or "other"


_ACT = None
def activation(name):
    """Cast time in seconds from the skill data (0 for attacks, shouts and stances)."""
    global _ACT
    if _ACT is None:
        _ACT = {}
        for x in _skills():
            a = (x.get("activation") or "").replace(" s", "").strip()
            v = {"¼": .25, "½": .5, "¾": .75, "1½": 1.5}.get(a)
            if v is None:
                try: v = float(a)
                except ValueError: v = 0
            _ACT[x["name"]] = v
    return _ACT.get(name, _ACT.get(name.replace(" PvP", " (PvP)"), 1))


_TYPE = None
def skill_type(name):
    global _TYPE
    if _TYPE is None: _TYPE = {x["name"]: x.get("type") or "" for x in _skills()}
    return _TYPE.get(name, _TYPE.get(name.replace(" PvP", " (PvP)"), ""))


RUNNER_CLASSES = ["warrior", "dervish", "assassin", "paragon", "ranger", "mesmer", "elementalist", "necromancer", "ritualist", "monk"]


def runner_class(m, a):
    """Who carries (Denning: capping on a warrior, a midline, a dervish or a monk is a strategic decision): the carrier's
    primary profession. Coded 0-9 in the order of RUNNER_CLASSES for the node models (each code its own bin)."""
    p = (m.A[a].get("p") or "").lower()
    return p if p in RUNNER_CLASSES else "other"


def runner_code(m, a):
    c = runner_class(m, a)
    return RUNNER_CLASSES.index(c) if c in RUNNER_CLASSES else None


def split_context(st, members, t, def_npc_value=None):
    """Denning (batch 10): whether a collapse is right depends on what the split can get NPC-wise, the death penalty on
    the split characters, and whether they can be killed. Measured at t for the split members (agent ids):
      split_dp          worst morale among the split members (negative = death penalty; lower max health, easier kill)
      split_npc_dps     the split members' measured damage per second against NPCs and the Lord (benchmarks)
      def_npc_value     the defending team's pit NPCs still alive, in win points (scoreboard npc_value)
      split_healers     healers on the split
      split_self_defence  self-heals and self-defence skills on the split members' bars (buildfeat.player_flags)"""
    from scoreboard import lord_dps
    from buildfeat import player_flags
    m = st.m
    alive = [a for a in members if st.alive(a, t)] or list(members)
    fl = [player_flags(m, a) for a in alive]
    return {"split_dp": min([st.morale(a, t) for a in alive] or [0]),
            "split_npc_dps": round(sum(lord_dps(m.roles[a], m.A[a].get("p")) or 0 for a in alive), 1),
            "def_npc_value": def_npc_value,
            "split_healers": sum(1 for a in alive if line(m, a) == "backline"),
            "split_self_defence": sum(f.get("self_defence", 0) + f.get("self_heal", 0) for f in fl)}


# ---- decision moments (moments.py; docs/REDESIGN.md step 2). Definitions: Denning's where a ruling is cited, otherwise
# Claude's draft to confirm (tested against the golden moments, R-303).
READ_FROM, READ_TO = 20, 30     # a call is read from where players stand 20 to 30 s after the trigger (R-294)
CONSEQ_S = (90, 180)            # what followed is read at 90 s and at about 3 minutes after the trigger, over the whole map (R-294)
# ---- the jobs (jobs.py; Denning's rulings of 2026-11-13). Each job runs on its own clock, to the event that ends it (R-424)
FLAG_GAIN = 0.35                # flag advantage gained: the flag lead better by this much, his half-a-flag band; "less negative" counts (R-426)
PART_RUN_GAIN = 0.15            # a lone defender part-running his flag: the slight flag advantage that counts (R-430)
LATE_FLAG = 1.3                 # a pushed flag is delayed when it arrives this many times later than the hall's usual run (R-427)
ANSWER_CAP_S = 15               # a cap is answered "at once" when the flag in hand is capped this soon after it (Claude's draft)
COLLAPSE_VISIT_S = 45           # a collapse: a player from the main team on a split for no longer than this, then back (R-429; the length is Claude's draft)
TURN_S = 4                      # a full collapse is told this long after the team turns for the split: "when I (in a game) would be able to recognize they are going to collapse so likely a few seconds after the turn" (R-508; the length is Claude's draft)
TURN_CLOSE = 400                # a defender is making for a split when he is this much nearer, over 4 s, to where it stood 4 s before: 100 a second, a good third of a free run (R-508; Claude's draft)
KILL_NEED = {0: 1, 1: 2, 2: 4, 3: 5}      # damage against monks, from good play (R-457, his ratios): two or more damage can kill against one backline monk, four or more against two, five or more against three; any damage against none
def can_kill(damage, monks):
    """Is this much damage expected to kill against this many backline monks (R-457)? More than three monks: not expected."""
    return monks in KILL_NEED and damage >= KILL_NEED[monks]
DOUBLE_NEXT_S = 30              # a double run: the player back toward the spawn at the capture takes the next flag within this long (a player who is merely at home, and runs a flag minutes later, was not double running: TFS v 옷옷옷옷 4:02, Men v Apes 1:17; Claude's draft)
FLAG_TAKEN_OUT_S = 20           # no longer read (R-488, 2026-11-15): a flag picked up at home by a player who did not go back for it is a run from the second it leaves the base, however long it was kept
SOH_REMOVED = "2026-10-22"       # the Shadow of Haste flag mechanic left the game on this day (R-456): a run before it is set aside, from it on a bar with the skill is an ordinary runner
# when a flag run's moment is (R-461): a runner who sets off from inside the greater stand area goes to run when he leaves the greater stand area on these halls ...
FLAG_MOMENT_GREATER = ("Corrupted Isle", "Isle of Meditation", "Isle of Weeping Stone", "Nomad's Isle", "Frozen Isle")
# ... and when he leaves the flag stand area itself on these; anywhere else, and on a hall in neither list, it is when he sets off
FLAG_MOMENT_STAND = ("Druid's Isle", "Isle of Jade", "Isle of Solitude", "Imperial Isle", "Warrior's Isle", "Isle of the Dead", "Isle of Wurms", "Burning Isle", "Uncharted Isle")
FLAG_MOMENT_OPEN = ()                    # a hall in neither list is read as setting off and counted in the output of `moments.py all` (Uncharted, first named in both, is by the stand area: R-463)
PINNED_S = 20                   # pinned: a main team in its own base or pit with the enemy's main team on its ground this long (Claude's draft)
LORD_PUSH_FROM = 23 * 60 + 30   # a push on the Guild Lord is its own moment from about 23:30 (R-435)
LORD_BASE_R = 2600              # a Lord push counts the players on the enemy's ground within this of the Lord: the base, not only next to him (R-446; the distance is Claude's draft)
END_LOOK_FROM = 20 * 60         # the end of the match (the play for 28:00, R-640): how far back a player's last stay is followed (Claude's draft)
END_BACK_S = 6                  # ... read this long before the match is over: the base res of 28:00 is recorded a few seconds early
END_ALREADY_S = 120             # ... "already in the enemy's base" (R-646): a team's first sent player there this long before the arrangement is set (Claude's draft)
PLAY28_FROM = 25 * 60           # ... a Lord kill by a team that sent its players before this is a push before the play for 28:00 (R-646, his "Maybe we should even make the cut off at 25"; R-653, his line: "4. Yes.")
AFTER_WIPE_MIN_S = 20           # after a wipe there is time for NPCs when the res is further off than the walk to their pit plus this (R-445; Claude's draft)
NUMBERS_TAIL_S = 10             # a numbers job runs until the numbers are level, and this much longer (R-424: a short tail; Claude's draft)
FLAG_JOB_MAX_S = 180            # a flag job runs to the cap or the return of the flag, and no longer than this
FLAG_LEFT_S = 120               # a first flag put down and left lying longer than this has been left on the field: the player who takes it up is sent for it (R-581; his length, R-586: "2 minutes for now")
AREA_SHARE = 0.5                # a group is "at" a place when more than this share of its living players stand in it (R-319)
PURPOSE_S = 60                  # a leave's purpose is fixed this long after it, earlier on a pickup or on entering the enemy base (R-325)
LEAVE_MIN_S = 8                 # a player out of the main group for less than this never left (a flank, a kite)
HOME_WAIT_S = 5                 # this long in the own base (or at the own flag spawn) before leaving it: a leave from the base or res shrine
SPAWN_R = 800                   # at the flag spawn: waiting for the flag, or picking a fresh one up
GROUP_LEAVE_S = 15              # leaves of one purpose within this many seconds are one group (a three-player split)
MEET_R = 2500                   # the mains meet when their middles are this close (fights.windows, Denning's power play)
NUMBERS_MIN_S = 10              # a numbers difference shorter than this is not a moment (fights.windows)
MERGE_S = 20                    # triggers of one family for one team within this many seconds are one moment
BOOST_WARN_S = 30               # "a boost is coming": the enemy's boost is this far away (Denning, boost clock)
DOOR_R = 700                    # at a door: this close to a labelled Front door or Back door route (its whole drawn length; Claude's draft)
RETURN_R = 250                  # a returned flag: the enemy who came closest to where it lay, within this distance (returns are not recorded)
RETURN_CAP_S = 2                # a flag object at a team's spawn within this many seconds of that team's capture is the flag coming back from the capture, not a return (measured over a quarter of the stored matches: 1,408 objects within 0.5 s of a capture, none between 0.5 and 1 s; R-481)
DOOR_OUT = 1500                 # a door reaches this far along its route outside the base ("in front of their front door"); Claude's draft
DOOR_CLEAR = 300                # a door is named only where its drawn route is this much nearer than the side's other door; where they run together it is the front door (Claude's draft)
FOOT_ENGAGED_S = 10             # footmen are engaged when they dealt or took damage this recently (R-307)
PRESSURE_MIN = 3                # falling back under pressure is said of a group of at least this many
GREATER_STAND_WALK = 3500       # the greater stand area until Denning's drawn areas exist (R-334, R-342): this far from the stand, walked
JOIN_S = 12                     # a player counts in a fight after this long in it; shorter is support, not a player more (R-350)
STAY_HOLD_S = JOIN_S             # the stay: one held under this long is a flicker and is not stored (the start decided at his word, Fable Analysis 60's batch read 1, section 6; R-350's 12 s); None: every stay kept (as counted)
ON_TIME_S = round(1.5 * CAST_R / RUN_SPEED)   # "on time": the answer arrives within the time to run 1 to 1.5 cast ranges unboosted, about 5 to 7 s (R-348)
LATE_S = 30                     # an answer this far behind is late (R-348); between the two the seconds are stated
PRESSURE_HP = 85                # low team health: under 85% (R-352; about the lowest fifth of team health in fights of 3+ a side), to adjust if needed
PRESSURE_DEATH_S = 30           # or a death in this many seconds. Under pressure is health, energy and deaths (R-349); energy is not in the replays
                                # and is left out for now: a monk energy estimate is to be added only if needed (R-353)
OVERCAP_S = 45                  # a capture this soon after the enemy's is an overcap (Claude's draft)
FIGHT_LINK = 1600               # players of either team this close are in the same fight (Claude's draft: about a cast range and a bit)
FIGHT_HOLD = 2100               # ... and stay in it out to this far while they were that close within FIGHT_HOLD_S either side: a player at the edge of reach does not flicker in and out (Claude's draft, from his marks on the whole-game review)
FIGHT_HOLD_S = 6
FIGHT_ACT = 2600                # players of the two teams this close, one hitting or casting on the other within FIGHT_HOLD_S, are in the same fight, though out of reach (Men v Apes 2:10: his 5 v 3; Claude's draft)
FIGHT_CLOSE = 1000              # a player has joined a fight once he stands this close to someone in it (an aggro bubble) or acts in it, and has left once he no longer does (R-464: joining and leaving are read from movement, not reach)
FIGHT_BUILD = os.environ.get("GVG_FIGHT_BUILD", "1") != "0"      # the fights switch, on by default on this branch since the main-team rebuild (9 December 2026: 322 Classic rows pass with the key as it stands at the switch): the fights of a second by his rule (R-1110, `Moments._acts_raw`), followed through time (`Moments._followed`, `_groups_by_acts`), in place of the chain of nearness (`Moments._groups_by_chain`). GVG_FIGHT_BUILD=0 reads as main does, byte for byte: the one checkout runs either
FIGHT_LEAVES = os.environ.get("GVG_FIGHT_LEAVES", "1") != "0"      # the fight leaves switch, on (round 12, jobs F2 to F5; off reads as before, byte for byte): a player leaves his followed fight from the second he walks away from its enemies and from his own team mates who stay in it (`Moments._followed`, R-464; ohno v Book 13:34); a runner's walk home from his cap ends too when he comes back to a team mate and stays JOIN_S (`Moments._after_caps`, R-1231; Apes v cope 13:08); the fight record files a death under the fight whose group holds him as he dies, not under a split he was ever named on (`fightrecord.record`; RACK v hdm 5:20)
MAIN_BUILD = os.environ.get("GVG_MAIN_BUILD", "1") != "0"      # the main-team switch, on by default on this branch since round 7's trial (11 December 2026, Fable Analysis 38's read 1, section 3; the hold, 6a, 6b, g2, 7a to 7c and N2 accepted): GVG_MAIN_BUILD=0 reads as before, byte for byte. The main-team rebuild, step 4: the hold of the main team's name. The name moves only to a name that holds JOIN_S, breaks shorter than JOIN_S not counted (R-579), with the line that made each move stored (`Moments.main_team`). Off, the name is each reading's answer as before. The team's parts told from its told fights (two builds, f4be9802 and 9d18a73b) are out: ENGINE_NOTES 11 With it too (step 6a): a split record keeps each member's own spells and is read by them (R-439; ENGINE_NOTES 13). And step 6b, laid in and not yet accepted: a held split ends at the merge or when the name takes its players (5a'), the chase by R-1092's second sentence, a push on a flagger a split's part-run only with a pusher on the split at that second, and the went-home clause of a full collapse left out (on his pending answer on hold v RACK 7:00)
NUMBERS_BY_FIGHT = os.environ.get("GVG_NUMBERS_BY_FIGHT", "1") != "0"      # the numbers by the fight (round 12, job B2; batch read 38 s4; R-1234 "just count the number of players in each fight"): the numbers stretches are those of every followed fight holding both teams, each read whole by `Moments._numbers_in` on that fight alone, in place of "the fight holding half of the main team" and its second fight (`Moments._numbers`). GVG_NUMBERS_BY_FIGHT=0 reads as before, byte for byte
SPLIT_MERGED = os.environ.get("GVG_SPLIT_MERGED", "1") != "0"      # a split back with its team, in the numbers only (round 12, job A2; R-1094, R-519, R-1246): once a split's group is merged with the rest of its team in one followed fight, its players and its defenders there count in that fight's numbers (`Moments._split_merged`, read by `_numbers_by_fight`). The split's record, end, plays and verdicts do not read it. GVG_SPLIT_MERGED=0 reads as before, byte for byte
UNCLEAR_MARK = os.environ.get("GVG_UNCLEAR_MARK", "1") != "0"      # the mark "push or split, not clear" (round 12, job A4; R-1249, R-1219, R-1217, R-1221, R-1227): a told split by the front door with somebody who has been on their live flagger, and nobody yet gone for the pit, a pit NPC or the back door, is told under that name with no verdict for either team; from the second one of them goes for the NPCs it is a split again and judged from there (`jobs.unclear_span`). Who is on it, the numbers, the flags and the records do not read it. GVG_UNCLEAR_MARK=0 reads as before, byte for byte
UNCLEAR = "push or split, not clear"      # the play's name
SPLIT_KINDS = ("split", UNCLEAR)          # for a reader that asks only who is away on the enemy's ground, or defends there
FOUGHT = 0.7                    # a numbers difference is a moment only where that fight is being fought: its players start more than this many casts or attacks each in 10 s (players running past one another through mid start about 0.25, a fight 1 to 3.5; casts, not hits: some replays record little damage; Claude's draft, from his marks on hdm v hook 6:10)
SERIOUS_CARRY_S = 5              # a pickup dropped sooner than this, without capping, is not an attempt to run (Denning: "like 3 s")
HANDOFF_GAP_S = 3                # a flag is handed on when a team mate takes it up within this long of its being put down; longer, it lay on the ground (the story's own line between "hands the flag to" and "drops the flag"; Claude's draft)
FLAGGER_R = 2500                # the main group is on the enemy flagger when its middle is this close to that player

HOLD_MIN_S = 10          # a carry this long that closed under HOLD_PROGRESS of the way to the stand is a hold
HOLD_PROGRESS = 0.25


def carry_progress(st, c):
    """Share of the distance from the pickup to the stand the carrier closed at its closest (0 = never got nearer,
    1 = reached the stand), for one carry from GameState.carries (times in seconds)."""
    from state import d
    a, s, e = c["a"], max(c["s"], 0), c["e"]
    p0 = st.pos(a, s)[0]
    if not p0: return None
    d0 = d(p0, st.geo.stand)
    if d0 <= 0: return 1.0
    ds = [d(p, st.geo.stand) for t in range(int(s), int(e) + 1) if (p := st.pos(a, t)[0])]
    return round(max(0.0, 1 - min(ds or [d0]) / d0), 2)


def is_hold(st, c):
    """Denning (batch 10): 8 Monks sometimes hold the flag for a while without trying to capture. A hold = a carry of
    HOLD_MIN_S+ that did not end in a capture and never closed HOLD_PROGRESS of the way to the stand. Holds are kept
    out of the run models, the runner choice and the runners' capture rates, so they don't count as failed runs."""
    if c.get("how") == "flagstand_captured" or c["e"] - max(c["s"], 0) < HOLD_MIN_S: return False
    pr = carry_progress(st, c)
    return pr is not None and pr < HOLD_PROGRESS


_ROW = None
def skill_row(sid, name=""):
    """The skill data's row for a skill on a bar, by its in-game id first, else by its name as the replay spells it (the replays write "Shield Guardian PvP" and
    "Protectors Defense PvP" where the skill data has "Shield Guardian (PvP)" and "Protector's Defense (PvP)"); None where the skill data has neither."""
    global _ROW
    if _ROW is None:
        plain = lambda n: "".join(ch for ch in n.replace(" (PvP)", " PvP") if ch.isalnum() or ch == " ").lower()
        _ROW = {"plain": plain}
        for x in _skills():
            _ROW[x["id"]] = x
            for n in {plain(x["name"]), plain(x["name"].replace(" (PvP)", ""))}:
                if n not in _ROW or "(PvP)" in x["name"]: _ROW[n] = x
    return _ROW.get(sid) or (_ROW.get(_ROW["plain"](name)) if name else None)


MONK_LINES = ("Healing Prayers", "Protection Prayers", "Divine Favor")       # the attributes of a monk who heals and protects
SMITE_LINE = "Smiting Prayers"
def monk_kind(m, a):
    """What a Monk is, told by his bar (R-698): "backline" (he heals and protects) or "smite" (a smiter is damage, R-457, and midline for energy, R-670); None for
    any other profession. The one reading every count of monks asks: never tell a backline monk by his party slot or by his role name (until 2026-11-24 a heal or
    prot monk in slot 1 to 5 was read as a smiter in a dozen places, and a Word of Censure monk in slot 6 to 8 as a backline monk in half of them).
    His elite tells: a Smiting Prayers elite (Word of Censure, Ray of Judgment) makes a smite monk whatever else he carries, any other Monk elite a backline monk.
    Where the observer saw no Monk elite on his bar, the skills it saw tell: more Smiting Prayers skills than Healing Prayers, Protection Prayers and Divine
    Favor ones is a smite monk, more of those a backline monk. A Monk with no heal or prot skill seen and no healing in the match is a smite monk
    (R-925, amending R-698: cope v Men 8a3b4cf2, Men's fifth Monk, of whose bar the observer saw Dash alone). Any other bar that tells neither stops the
    reading (R-460): no slot stands in for it."""
    K = m.__dict__.setdefault("_monk_kind", {})
    if a not in K:
        if m.A[a].get("p") != "Monk": K[a] = None
        else:
            rows = [r for r in (skill_row(b, m.sk(b)) for b in m.A[a].get("bar") or [] if b) if r]
            el = [r for r in rows if r.get("elite") and r.get("prof") == "Monk"]
            hp, sm = sum(1 for r in rows if r.get("attr") in MONK_LINES), sum(1 for r in rows if r.get("attr") == SMITE_LINE)
            if el: K[a] = "smite" if el[0].get("attr") == SMITE_LINE else "backline"
            elif hp != sm: K[a] = "smite" if sm > hp else "backline"
            elif hp == 0 and not any(e[1] == "hl" and e[2] == a and (e[5] or 0) > 0 for e in m.o.get("ev") or []): K[a] = "smite"      # R-925
            else: raise ValueError(f"common.monk_kind: the bar of {m.nm(a)} ({m.tag.get(m.team(a))}, a Monk) tells neither a backline monk nor a smite monk "
                                   f"({[m.sk(b) for b in m.A[a].get('bar') or [] if b]}): no Monk elite seen, {hp} heal and prot skills, {sm} smiting (R-460, R-698)")
    return K[a]


def backline_monk(m, a):
    """A backline monk (R-457, R-698): a Monk whose bar heals and protects. `monk_kind` is the reading."""
    return monk_kind(m, a) == "backline"


def backline_roles(m, tm):
    """The role names of a team's backline monks, for a record that holds role names and no agent numbers (a role name is one player of his team)."""
    return {m.roles[a] for a in m.PL if m.team(a) == tm and backline_monk(m, a)}


WEAPON_PRIMARIES = ("Warrior", "Ranger", "Dervish", "Paragon")      # R-344's weapon characters by primary
SIN_ATTACKS_MIN = 2                 # an Assassin with this many attack skills on his bar is a weapon character; one with fewer is a caster assassin (R-1064)
SIN_ATTACK_KIND = "any attack"      # which skills count: "any attack" (every skill type ending in "Attack": dagger, axe, sword, hammer, bow; an A/W axe bar
                                    # is a weapon character) or "dagger" (Lead, Off-Hand and Dual attacks only, Fable Analysis 25's wording). Set by the co-ordinator
DAGGER_TYPES = ("Lead Attack", "Off-Hand Attack", "Dual Attack")


def _sin_attacks(m, a):
    """(attack skills seen on an Assassin's bar, whether all eight slots were seen)."""
    bar = [b for b in m.A[a].get("bar") or [] if b]
    rows = [r for r in (skill_row(b, m.sk(b)) for b in bar) if r]
    hit = (lambda t: t in DAGGER_TYPES) if SIN_ATTACK_KIND == "dagger" else (lambda t: t.endswith("Attack"))
    return sum(1 for r in rows if hit(r.get("type") or "")), len(bar) == 8


def weapon_character(m, a):
    """A weapon character (R-344, R-1064): primary Warrior, Ranger, Dervish or Paragon, or an Assassin who is not a caster assassin. A caster assassin is told by
    his bar (Denning: "primarily NOT having dagger attacks. It may have one"): fewer than SIN_ATTACKS_MIN attack skills. An Assassin whose bar was not seen whole
    and shows fewer is read as a weapon character, and kept in `weapon_not_read(m)`. Not `line`: a midline Ranger or Paragon is a weapon character too."""
    p = m.A[a].get("p")
    if p in WEAPON_PRIMARIES: return True
    if p != "Assassin": return False
    n, whole = _sin_attacks(m, a)
    if n >= SIN_ATTACKS_MIN: return True
    if whole: return False
    m.__dict__.setdefault("_weapon_not_read", set()).add(a)
    return True


def weapon_not_read(m):
    """The Assassins read as weapon characters because their bars were not seen whole (R-460: said, never silent)."""
    return sorted(m.__dict__.get("_weapon_not_read", ()))


def carriers_out(m, st, ids, t):
    """How many of these players are weapon characters carrying a flag at second t: R-1064 takes them out of their team's damage count while they carry."""
    c = set(st.carrier(t))
    return sum(1 for a in ids if a in c and weapon_character(m, a))


def carriers_out_over(m, st, ids, t0, t1):
    """R-1064 by the second (R-1077) over a play from t0 to t1: the number of these players who are weapon characters carrying a flag that held for the greater
    part of the play's seconds (a tie counts the fewer out). A carrier who hands off or drops after a few seconds is counted in for the play (his word, hold v
    Men: "they carry on weapon damage dealers for very small portions but hand off or drop flag"). Decided by Claude: the share of seconds, not one second."""
    t0, t1 = int(t0), max(int(t0), int(t1))
    n = collections.Counter(carriers_out(m, st, ids, t) for t in range(t0, t1 + 1))
    top = max(n.values())
    return min(k for k, v in n.items() if v == top)


def line(m, a):
    """Denning: frontline = dervishes, warriors, melee assassins; midline = elementalists, rangers, paragons, mesmers,
    caster assassins (and ritualists, to confirm); backline = monks. Decided by build, not profession alone."""
    p = m.A[a].get("p")
    if p == "Monk": return "backline" if monk_kind(m, a) == "backline" else "midline"       # a smite monk is midline (R-670), told by his bar (R-698)
    if p in ("Warrior", "Dervish"): return "frontline"
    if p == "Assassin":
        bar = " ".join(m.sk(b) for b in m.A[a].get("bar", []) if b)
        return "frontline" if any(w in bar for w in ("Strike", "Blossom", "Fang", "Jagged", "Wild Blow", "Twisting")) else "midline"
    return "midline"

# ---- split attempts and main team pushes (moments.py; R-355, R-357 to R-364)
SPLIT_STEP = 2            # the records are read every 2 s
SPLIT_MIN_S = 15          # a player is on a split after this long on the enemy's ground away from his team
SPLIT_GAP_S = 20          # back on the own side of the stand this long ends the attempt (R-363)
FORCED_OUT_S = 15         # a defender arrives and the attackers leave the base within this: one linked move (R-358)
AHEAD_LOOK_S = 60         # after a split ends: how long to look for it and its defenders rejoining the main fight
CAUGHT_S = 20             # in the enemy's base this close to the defenders' base res, outnumbered or about to be (R-359)
NPC_NEAR = 2500           # an NPC's death belongs to a split or push with a player this near
FLUX = ["Odran's Razor", "Amateur Hour", "Hidden Talent", "There Can Be Only One", "Meek Shall Inherit", "Jack of All Trades",
        "Chain Combo", "Xinrae's Revenge", "Like a Boss", "Minion Apocalypse", "All In", "Parting Gift"]


def flux_at(ms):
    """The flux in effect at a time (unix ms): by month, changing at 07:00 UTC on the 1st (Guild Wars Wiki, Flux; R-356)."""
    import datetime
    t = datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc) - datetime.timedelta(hours=7)
    return FLUX[t.month - 1]

# ---- reading step 2: the words of R-371, R-373 and R-375 to R-378 (moments.py). Confirmed by Denning as they stand
# (R-404), with the delayed pickup at 10 s (R-406); the thresholds his later rulings added (R-400 to R-407: STANDOFF_S,
# STANDOFF_HITS, STANDOFF_MIN, STANDOFF_R, HOLD_BACK_S, LEFT_AT_SPAWN_S) are Claude's, left to its judgement; the bands of the flag lead are his (R-408). Their counts over
# every counted match: tools/golden/thresholds.py show; what a looser or tighter value would do: thresholds.py sweep.
PUSHFLAG_R = 1400         # an enemy player is on the flagger when he stands this close to him (a cast range and a little: a ranger pushes from range)
PUSHFLAG_S = 6            # ... for this long, and has hit him or landed a skill on him at least once
PUSHFLAG_SHORT_S = 4      # ... or for this long when he reaches his team with them still on him (R-418)
PUSHFLAG_LATE_S = 4       # ... the hit or skill then landing up to this long after he reaches it (R-418; Claude's draft)
PUSHFLAG_GAP_S = 10       # a push broken for no longer than this is still the same push
PUSHFLAG_MATES = 3        # the flagger is on his own with fewer than this many team mates around him (with more, it is the fight he stands in)
PUSHFLAG_AHEAD_S = 45     # a player is his team's flagger from this long before his pickup, once he is on his way back or at the spawn
ROUTE_ENDS = 1000         # a flag route is read away from the spawn and the stand, where the drawn flag runs lie apart
ROUTE_OFF = 800           # the carrier followed a drawn flag run when he stayed this close to it on average ...
ROUTE_CLEAR = 400         # ... and this much closer to it than to the other one
ROUTE_MIN_S = 6           # ... over at least this many seconds of walking
LEAD_S = 6                # a flag lead counts once it has lasted this long
LEAD_HALF = 0.35          # the flag lead (R-408): a team's tally (1 for the stand, plus the share of its next flag run done, plus up to half a run
LEAD_ONE = 0.8            # for the following runner already back at the spawn) less the enemy's. The bands are Denning's: about half a flag up
LEAD_ONE_HALF = 1.3       # from 0.35, a flag up from 0.8, a flag and a half from 1.3, two flags from 1.7; under 0.35 the teams are level
LEAD_TWO = 1.7
STANDOFF_S = 35           # a stand-off (R-405, framed on OG v hdm, R-411; 35 s and 0.4 hits by R-413): the two main teams standing off this long (the classic example: about 60 s, 42 of them without a hit) ...
STANDOFF_HITS = 0.4       # ... trading no more than this many hits for each of their players in any 10 s (the example's tail: 0.2 to 0.6; the fight before and after it: 1.3 to 2.5)
STANDOFF_MIN = 5          # ... with at least this many alive in each main team (the example: 8 and 7)
STANDOFF_R = 4000         # ... and their middles no further apart than this (the example: 1,900 to 3,400; they need not be near enough to be one fight)
STANDOFF_SPLIT_MIN = 2    # a stand-off on a split (R-415): two groups, at least one not its team's main team, this many or more in each ...
STANDOFF_SPLIT_S = 25     # ... for this long (shorter than the main teams' 35 s: his example, NwAy v SKT, has two of 26 to 35 s) ...
STANDOFF_STILL = 1000     # ... each staying this close to where it stood when the stand-off began (a split running to collapse covers this in 4 s; the example's groups moved 400 to 800)
STANDOFF_NEAR = 1200      # ... and their middles at least this far apart (about a cast range: not on top of each other), and no more than STANDOFF_R
PICKUP_DELAY_S = 10       # a pickup is delayed while pushed when the flagger stands at his spawn this long with an enemy on him (R-377; 12 s by R-404, 10 s by R-406 after the sweep)
HOLD_S = 15               # a flag is held when it stands in hand at the stand this long before it is capped ...
BOOST_LATE_S = 20         # ... and held until just before the boost when the cap lands this close to the enemy's boost (R-377)
HOLD_BACK_S = 45          # a flag is held back, clear and deliberate (R-407): in hand around the stand (the stand or the greater stand area) while the enemy holds the stand, this long without capping
LEFT_AT_SPAWN_S = 45      # a flag is left at the spawn, not run yet, when it is picked up this much later than the walk back for it needed (R-400, R-407)
HELP_IN_S = 8             # a player stays to help a flag in when he hands it off and is still with it this long later, at the cap (R-377)
HELP_BACK_S = 45          # ... and picks the next flag up himself within this long of that cap (later than that he had not stayed for the flag)
LEAVE_RES_S = 20          # leaving a base just before the base res: out of it within this long before the defenders' dead come back (R-377; as CAUGHT_S, R-359)
MONK_S = 12               # a monk count in a fight is told once it has lasted this long (as JOIN_S, R-350)
MONK_MIN = 4              # ... in the main team's fight, with at least this many of the team in it (a two or three player fight has its monks in its numbers)
LORD_GAP_S = 30           # damage on the Guild Lord broken for no longer than this is one stretch on him (as on_pit)

# ---- joins, leaves, swaps and the split fight record (moments.py; R-365, R-374). Confirmed by Denning as they stand (R-390),
# from JOIN_LOOK_S to SPLIT_FIGHT_MIN, with their counts over 606 matches beside them (tools/golden/thresholds.py).
JOIN_LOOK_S = 16          # a join or a leave is read over this long before or after it
JOIN_MOVE = 800           # the player moved at least this far in that time ...
JOIN_LEAD = 1.3           # ... and this many times further than the players he joined or left: otherwise the fight came to him
JOIN_ENGAGE = 1000        # a join or a leave is at a fight only where the two sides stand this close (an aggro bubble) or trade damage within JOIN_ENGAGE_S: a team regrouping within linking range of one enemy is not joining a fight (golden game 1, 7:50; Claude's)
MAIN_BIG = 5              # an uneven divide: a part this big, two more than any other and not round the back, is the main team (R-421; Claude's. Tried on 2026-11-15 and not kept: four as the size, and without "not round the back": his four-player splits of xxx v Men 2:36, hdm v hook 7:12 to 10:30 and RJT v RACK 6:10 were then read as main teams)
OPEN_FROM_S, OPEN_BY_S = 20, 46      # the opening is read when the two main teams first stand within MEET_R of one another, no sooner and no later than this (R-520: who went where from the gates; Claude's draft: on a small hall players stand in the stand area 12 s in, before anybody has chosen a way)
OPEN_S = 10               # ... and each player is placed by where he stands for most of this long from then
SIDE_MOVE = 300           # a player who trades with nobody is moving to a fight when he closes on it by this much over the stretch (R-519: "if neither, the one he is moving to"; Claude's draft)
HOME_GUIDE = os.environ.get("GVG_HOME_GUIDE", "1") != "0"      # the parts of a divided team are read against their own base (Denning, 2026-11-17, a guide and not a ruling: a split is almost never in its own base, and a small group at home with its main team elsewhere is most likely a defence; `Moments.main_team`). A switch and not a number of the reading, so it is not in TRY_NAMES: GVG_HOME_GUIDE=0 reads without it, to see what it does (reading tools only, never a training run)
JOIN_ENGAGE_S = 30        # ... damage or a skill between the two sides this close in time, either side (Claude's)
SWAP_S = 40               # a leave and a join by one team at the same fight within this long is a swap
SWAP_STAY_S = 30          # ... when the one going out had been in it this long, the one coming in stays this long, and the first does not come straight back
GROUND_MOVE = 2000              # the main team has moved up or back when it covers this much walked distance toward a base (about a fifth of the walk from the stand to the pit)
GROUND_S = 60                   # ... within this long (a fighting retreat is slow; a drift over minutes is not a move)
GROUND_BACK = 1000              # ... and the move ends once the team has come this far back the other way
GROUND_SPLIT_MOVE = 1000        # a split group's move is told from this much (a split fights over shorter ground: back to its footies is a move, R-374)
PIT_S = 10                      # at the enemy's pit: trading damage with its knight, bodyguard or Guild Lord this recently (R-387)
WAY_OUT_GAP_S = 10              # going out by a door: players passing out along the same door this close together are one group, and it is still out this long after (Claude's draft)
SIDE_FIGHT_MAX = 4              # a fight hanging off a bigger one is its own fight when its players trade damage only with each other: at most this many players
SIDE_FIGHT_S = 10               # ... read over this many seconds either side
UNDEFENDED_S = 15               # a split is left undefended when no defender is near it for this long
GROUND_MIN = 3                  # a move of the main team is told when it is at least this many players
GROUND_JUMP = 1200              # more than this in one 2 s step is not walking (a wipe and a base res, the main team redefined): the reading starts again
SPLIT_FIGHT_GAP_S = 60    # the same two groups out of contact no longer than this are still one split fight (R-365)
SPLIT_FIGHT_MIN = 2       # a split fight opens with at least this many players a side



# ---- trying a threshold (tools/golden/thresholds.py sweep): GVG_TRY="NAME=value,NAME=value" replaces thresholds of the
# reading for one run, so their effect on the records and on the line-up can be seen without editing this file.
# For the reading tools only (moments.py, story.py, the line-up, the thresholds table): never set it in a training run.
TRY_NAMES = ("JOIN_S", "JOIN_LOOK_S", "JOIN_MOVE", "JOIN_LEAD", "SWAP_S", "SWAP_STAY_S", "GROUND_MOVE", "GROUND_S", "GROUND_BACK", "GROUND_SPLIT_MOVE", "PIT_S",
             "SIDE_FIGHT_MAX", "SIDE_FIGHT_S", "UNDEFENDED_S", "GROUND_MIN", "GROUND_JUMP", "SPLIT_FIGHT_GAP_S", "SPLIT_FIGHT_MIN", "SPLIT_MIN_S", "SPLIT_GAP_S", "FIGHT_LINK",
             "PUSHFLAG_R", "PUSHFLAG_S", "PUSHFLAG_SHORT_S", "PUSHFLAG_LATE_S", "PUSHFLAG_GAP_S", "PUSHFLAG_MATES", "PUSHFLAG_AHEAD_S", "ROUTE_ENDS", "ROUTE_OFF", "ROUTE_CLEAR", "ROUTE_MIN_S", "LEAD_S", "LEAD_HALF",
             "LEAD_ONE", "LEAD_ONE_HALF", "LEAD_TWO", "STANDOFF_S", "STANDOFF_HITS", "STANDOFF_MIN", "STANDOFF_R", "STANDOFF_SPLIT_MIN", "STANDOFF_SPLIT_S", "STANDOFF_STILL", "STANDOFF_NEAR", "PICKUP_DELAY_S", "HOLD_S", "BOOST_LATE_S",
             "HOLD_BACK_S", "LEFT_AT_SPAWN_S", "HELP_IN_S", "HELP_BACK_S", "LEAVE_RES_S", "MONK_S", "MONK_MIN", "LORD_GAP_S",
             "FIGHT_HOLD", "FIGHT_HOLD_S", "FIGHT_ACT", "FIGHT_CLOSE", "FOUGHT", "DOUBLE_NEXT_S", "FLAG_TAKEN_OUT_S", "TURN_S", "TURN_CLOSE")
for _kv in filter(None, (os.environ.get("GVG_TRY") or "").split(",")):
    _k, _v = _kv.split("=")
    if _k not in TRY_NAMES: raise SystemExit(f"GVG_TRY: {_k} is not a threshold of the reading")
    globals()[_k] = int(float(_v)) if isinstance(globals()[_k], int) else float(_v)
SENT_MIN = 600                 # R-706: a taker who walked less than this to a flag lying on the ground stood by it, and set off at the take-up (Claude's draft)

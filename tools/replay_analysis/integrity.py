"""Data integrity: checks every replay before anything learns from it, repairs what can be repaired, and says what
can't be trusted. Runs inside Match() on load, so every layer sees the same repaired match.

Checks (each recorded in m.o["integrity"]):
- length: the recorded match length against the last event and a Lord's death (RACK v hdm 1f65fd3b was stored as
  2:30 but runs to 17:18). The match ends at the first Lord death, else at the later of the recorded length and the
  last event. The recorded value is kept as meta.match_length_recorded_s.
- lord_damage: a Lord that died with no recorded damage on it means the attackers' Lord damage wasn't observed; that
  team's Lord damage is then unknown (None), not zero (OG v cope 29b7eca0, Men v RACK 45cf6756).
- roster: pit NPCs only appear in a replay once something touches them, so an untouched pit looked empty (winners
  "lost" their Bodyguard in 19 of 30 matches). Every pit starts with the standard roster (ROSTER; Denning) and the
  NPCs never seen are added as alive all match (state.MapGeo, counted in integrity.roster_added).
- window: gvg.report's observed match clock window and joined-mid-match flag, for reference.
- npc_team: gvg.report gives some hall NPCs no team (15 of them in 12 of the 1,012 matches that count on 2026-11-30: footmen, archers, knights; all
  but two in matches from 24 October on). Such an NPC was nobody's: left out of its team's pit, a roster stand-in that never dies put in its place,
  and its death stopped the old analysis (four matches at round 1's Train batch). Its team is the one the players it fought are not on: the players
  who hit it and the players it hit. Checked against the record on 139 matches (R-707): of 1,976 hall NPCs with a team and a fight the reading agrees
  on 1,975, and every one of the 15 with no team fought players of one team only. An NPC that fought nobody stays as it was (untouched all match: the
  roster stand-in reads the same); one that fought both teams about evenly stops the match (R-460).
- henchmen: a team that fields a henchman (an agent named "... Henchman]" that is not a player) is read as a team of
  seven, so every count of players in such a game is wrong. Denning does not want these games reviewed, accounted for
  or learned from (R-476, R-477): they are left out of every replay pool (`common.replay_index`, from
  data/model/henchman_games.json) and out of training (EXCLUDE_IF). Their results still count for ratings.
- whole (round 10, item 13; ENGINE_NOTES 38): a match is whole when its replay holds its end: gvg.report's result (the
  match_results objective), or, where it has none, a Lord's death. Two of the 1,323 stored replays on 13 December hold no result:
  Fun v Dz 45dce220 is whole (observed 0:00 to 18:01, both Lords die 0.4 s apart at 17:47, then the hall is cleared; who
  won is not in the record), Men v hook a7d72fe7 is not (observed 0:00 to 4:43, the tracks stop at 5:27, no Lord dies,
  four stray events at 13:05). A match that is not whole leaves the counted pool as a henchman game does (R-476): its
  exclude reason below, and `integrity.py henchmen` lists it in data/model/henchman_games.json with `not_whole`.
- exclude: a match is left out of training when a problem can't be repaired (EXCLUDE_IF).

Usage:  python3 integrity.py            every replay: what was found and repaired; writes data/model/integrity.json
        python3 integrity.py henchmen   every replay read for henchmen, and for a match that is not whole (a minute); writes
                                        data/model/henchman_games.json. Run it after replays are fetched: `common.replay_index`
                                        says so when a stored replay has not been read."""
import json, os, subprocess, sys
from common import REPO

HALL_NPCS = ("guild_lord", "bodyguard", "knight", "archer", "footman")       # the NPCs of a hall that belong to a team (a spirit is its caster's)
NPC_TEAM_SHARE = 0.9                    # of an NPC's fights with players, the share with one team for its own to be told (the one archer of 1,976 that disagrees with its record is at 0.67)

NOT_NPCS = ("spirit",)                  # what the record gives a kind though it is a player's own: a Ritualist's spirit (R-1236)


def hall_npc(ag):
    """Is this agent of the replay one of a team's own NPCs (HALL_NPCS)? Told by the name of its kind (R-1236): a spirit a player made is none, nor is a
    player or an agent the record gives no kind. A kind that is not known is an error, never taken for an NPC or left out in silence (R-460)."""
    k = ag.get("npc")
    if not k or k in NOT_NPCS: return False
    if k not in HALL_NPCS: raise ValueError(f"integrity.hall_npc: an agent of the kind {k!r} ({ag.get('n')}): not known for an NPC of a team or for none (R-460)")
    return True


def npc_teams(o):
    """Gives every hall NPC that the record leaves without a team the team it fought against's opposite, in place; returns what was told and what was not."""
    import collections
    agents = o.get("agents", [])
    lost = [i for i, a in enumerate(agents) if not a.get("player") and a.get("npc") in HALL_NPCS and a.get("team") is None]
    if not lost: return {"told": [], "untold": []}
    votes = {i: collections.Counter() for i in lost}
    pl = {i: a.get("team") for i, a in enumerate(agents) if a.get("player") and a.get("team") in (1, 2)}
    for e in o.get("ev", []):
        if e[1] not in ("dm", "af"): continue
        if e[3] in votes and e[2] in pl: votes[e[3]][pl[e[2]]] += 1          # a player hit it
        elif e[2] in votes and e[3] in pl: votes[e[2]][pl[e[3]]] += 1        # it hit a player
    told, untold = [], []
    for i in lost:
        v = votes[i]
        if not v: untold.append(i); continue
        foe, n = v.most_common(1)[0]
        if n / sum(v.values()) < NPC_TEAM_SHARE:
            raise ValueError(f"integrity.npc_teams: the {agents[i].get('npc')} with no team (agent {i}) fought players of both teams ({dict(v)}): its side cannot be told (R-460)")
        agents[i]["team"] = 3 - foe
        told.append({"agent": i, "kind": agents[i].get("npc"), "team": 3 - foe, "fights": n})
    return {"told": told, "untold": untold}


# Standard pit roster (Denning): 2 knights, 2 archers, 1 Bodyguard, 1 Guild Lord; Isle of Solitude has a third archer.
ROSTER = {"knight": 2, "archer": 2, "bodyguard": 1, "guild_lord": 1}
EXTRA_ARCHER_MAPS = {"542"}            # Isle of Solitude
OUT = os.path.join(REPO, "data", "model", "integrity.json")


def roster(map_id):
    r = dict(ROSTER)
    if str(map_id) in EXTRA_ARCHER_MAPS: r["archer"] += 1
    return r


def repair(o):
    """Repairs o in place and records what it found in o["integrity"]."""
    meta, ev, agents = o["meta"], o.get("ev", []), o.get("agents", [])
    npc_team = npc_teams(o)             # first: everything below, and every layer after, reads an NPC's team
    rec = meta.get("match_length_s") or 0
    lords = {i: a.get("team") for i, a in enumerate(agents) if a.get("npc") == "guild_lord"}
    lord_death = min((e[0] / 10 for e in ev if e[1] == "dt" and e[2] in lords), default=None)
    last = max((e[0] / 10 for e in ev), default=0)
    end = int(lord_death + 1) if lord_death is not None else int(max(rec, last))
    out = {"length": {"recorded_s": rec, "last_event_s": round(last), "lord_death_s": round(lord_death) if lord_death else None,
                      "used_s": end, "repaired": abs(end - rec) > 15}}
    if out["length"]["repaired"]:
        meta.setdefault("match_length_recorded_s", rec)
        meta["match_length_s"] = end
    hit = {i: sum(1 for e in ev if e[1] == "dm" and e[3] == i) for i in lords}
    dead = {i for i in lords if any(e[1] == "dt" and e[2] == i for e in ev)}
    # the team attacking a Lord is the other team
    out["lord_damage_unobserved"] = sorted({3 - lords[i] for i in dead if hit[i] == 0 and lords[i] in (1, 2)})
    q = o.get("quality") or {}
    out["window"] = {"observed": q.get("match_clock_window_observed"), "joined_mid_match": meta.get("joined_mid_match")}
    out["npc_team"] = npc_team
    out["roster_added"] = {}            # filled by state.MapGeo
    out["henchmen"] = henchmen(agents)
    out["whole"] = whole(o)
    out["exclude"] = EXCLUDE_IF(out)
    o["integrity"] = out
    return out


def henchmen(agents):
    """Names of the henchmen in a replay's agents: not players, named '<name> [<kind> Henchman]'."""
    return sorted(str(a.get("n")) for a in agents if not a.get("player") and "Henchman]" in str(a.get("n", "")))


def whole(o):
    """Whether the replay holds the match's end (round 10, item 13): {"whole", "end": "result" or "Lord death" or None, "at": second, "why"}.
    The end is gvg.report's result (the match_results objective) where there is one, else the first Lord death; a replay with neither has
    no end, and the observer's window and the last second its players are tracked say how far it saw."""
    ev, agents = o.get("ev", []), o.get("agents", [])
    res = [r["t"] / 10 for r in (o.get("objectives") or {}).get("match_results") or [] if r.get("t") is not None]
    if res: return {"whole": True, "end": "result", "at": round(min(res), 1), "why": None}
    lords = {i for i, a in enumerate(agents) if a.get("npc") == "guild_lord"}
    ld = min((e[0] / 10 for e in ev if e[1] == "dt" and e[2] in lords), default=None)
    if ld is not None: return {"whole": True, "end": "Lord death", "at": round(ld, 1), "why": "no result in the record: the end is the first Lord death"}
    tr = max((t["t"][-1] / 10 for k, t in (o.get("tracks") or {}).items() if t.get("t") and k.isdigit() and int(k) < len(agents) and agents[int(k)].get("player")), default=None)
    w = (o.get("quality") or {}).get("match_clock_window_observed")
    def mm(x): return "?" if x is None else f"{int(x) // 60}:{int(x) % 60:02d}"
    return {"whole": False, "end": None, "at": None,
            "why": f"the replay holds no end (no result, no Lord death); the observer's window {w or '?'}, its players tracked to {mm(tr)}"}


def EXCLUDE_IF(chk):
    """Reasons a match can't be used for training (empty = usable)."""
    why = []
    if chk["window"].get("joined_mid_match"): why.append("observer joined mid match")
    if chk.get("henchmen"): why.append("a team fields a henchman (" + ", ".join(chk["henchmen"]) + ")")      # R-477
    if chk.get("whole") and not chk["whole"]["whole"]: why.append("not a whole match: " + chk["whole"]["why"])      # round 10, item 13 (as R-476)
    return why


HENCH_OUT = os.path.join(REPO, "data", "model", "henchman_games.json")


def scan_henchmen():
    """Every stored replay read for henchmen and for a match that is not whole (`whole`; round 10, item 13), straight from the replays branch
    (no match is built): writes the list `common.replay_index` leaves out, with every id that was read so that a replay fetched later is
    seen as unread. A game not whole is listed as a henchman game is, with `not_whole` saying why (R-476)."""
    import gzip
    idx = json.loads(subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:index.json"]))["matches"]
    p = subprocess.Popen(["git", "-C", REPO, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    games = {}
    for rid, e in idx.items():
        p.stdin.write(f"origin/replays:{e['file']}\n".encode()); p.stdin.flush()
        n = int(p.stdout.readline().split()[2]); raw = p.stdout.read(n); p.stdout.read(1)
        o = json.loads(gzip.decompress(raw))
        h, w = henchmen(o.get("agents", [])), whole(o)
        if h or not w["whole"]:
            games[rid] = {"teams": e.get("teams"), "map": e.get("map"), "date": str(e.get("date", ""))[:10], "henchmen": h}
            if not w["whole"]: games[rid]["not_whole"] = w["why"]
    p.stdin.close()
    json.dump({"about": "Stored replays in which a team fields a henchman (R-476, R-477), and those that are not whole matches (`not_whole`: the replay holds no end; round 10, item 13): left out of every replay pool and of training; their results still count for ratings. Written by tools/replay_analysis/integrity.py henchmen; `read` is every replay id that was looked at.",
               "games": dict(sorted(games.items(), key=lambda kv: kv[1]["date"])), "read": sorted(idx)}, open(HENCH_OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    nw = sum(1 for g in games.values() if g.get("not_whole"))
    print(f"{len(games) - nw} of {len(idx)} stored replays have a henchman and {nw} are not whole matches; wrote {HENCH_OUT}")


_USABLE = {}
def usable(ids):
    """ids without the matches integrity leaves out of training (cached)."""
    key = tuple(ids)
    if key not in _USABLE:
        bad = excluded(ids); _USABLE[key] = [x for x in ids if x not in bad]
    return _USABLE[key]


def excluded(ids):
    """The subset of report ids that integrity leaves out of training, with reasons."""
    from replaylib import Match
    out = {}
    for rid in ids:
        r = Match.from_branch(rid).o["integrity"]["exclude"]
        if r: out[rid] = r
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["henchmen"]: scan_henchmen(); sys.exit(0)
    from replaylib import Match
    from state import GameState
    idx = json.loads(subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:index.json"]))["matches"]
    res = {}
    for rid, v in idx.items():
        st = GameState(Match.from_branch(rid))
        chk = st.m.o["integrity"]
        res[rid] = chk
        flags = []
        if chk["length"]["repaired"]: flags.append(f"length {chk['length']['recorded_s']}s -> {chk['length']['used_s']}s")
        if chk["lord_damage_unobserved"]: flags.append("Lord damage unobserved for " + ",".join(st.m.tag[t] for t in chk["lord_damage_unobserved"]))
        add = {st.m.tag[int(t)]: n for t, n in chk["roster_added"].items() if n}
        if add: flags.append(f"NPCs added {add}")
        if chk["exclude"]: flags.append("EXCLUDED: " + "; ".join(chk["exclude"]))
        print(rid[:8], " v ".join(v["teams"]), "|", "; ".join(flags) or "ok")
    json.dump(res, open(OUT, "w"), indent=1)
    print("wrote", OUT)

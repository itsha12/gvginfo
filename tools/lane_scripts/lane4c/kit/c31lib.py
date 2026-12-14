"""C31 shared: per-cast reading of backline monk heals and prots. Read only."""
import json, collections, bisect
import os
REPO = os.environ.get("LANE_REPO", "")
SK = {s["id"]: s for s in json.load(open(REPO + "/data/skills.json", encoding="utf-8"))["skills"]}
def base(n): return (n or "").replace(" (PvP)", "").replace(" PvP", "")
def classify(sid, name):
    s = SK.get(sid)
    nm = base(name)
    attr = (s or {}).get("attr"); typ = ((s or {}).get("type") or "")
    desc = ((s or {}).get("desc") or "")
    if attr == "Protection Prayers" and "Enchantment" in typ: return "prot"
    if nm in ("Aegis", "Protective Spirit", "Guardian", "Shield Guardian", "Spirit Bond", "Shielding Hands", "Reversal of Fortune", "Aura of Stability", "Protective Bond", "Shield of Absorption", "Life Barrier", "Mending Touch"): return "prot"
    if "heal" in desc.lower() and attr in ("Healing Prayers", "Divine Favor", "Protection Prayers", "Smiting Prayers", None, "Restoration Magic"): return "heal"
    return None

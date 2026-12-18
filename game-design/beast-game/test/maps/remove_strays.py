"""Removes the 133 PALGS_* pieces: a leftover prop test grid (gas-station palette) floating ~30 m up west of the maps,
unfoldered and outside play. They still load in memory and count toward the file limit. Rerun is a no-op."""
from ue import *
acts = [a for a in t(LEVEL, "FindActors", {"filter": {"name": "PALGS_"}})[0] if a["label"].startswith("PALGS_") and (a.get("folderPath") or "None") == "None"]
for a in acts:
    p = a["actorPath"]; t(LEVEL, "RemoveFromScene", {"actor": p if isinstance(p, dict) else {"refPath": p}})
left = [a for a in t(LEVEL, "FindActors", {"filter": {"name": "PALGS_"}})[0] if a["label"].startswith("PALGS_")]
print("removed", len(acts), "left", len(left))

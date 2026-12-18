"""Door signs only (zaiyh 2026-12-18): DAY / NIGHT / LAST TRAIN + the small TOUR door. Reruns of decorate.py would
also delete pieces other scripts placed (posters, start), so the signs get their own script. Remove old STD_DoorSign_ first."""
import decorate as D
from ue import t, LEVEL
for v in ("cdfba639", "0d3239be", "603512da", "85db21d4"):               # first letter G variant that loads
    D.D["W_G"] = f"/CRG_Props/SetupAssets/Maps/PPIDs/PPID_CRG_Props_CP_Alphabet_G_{v}.PPID_CRG_Props_CP_Alphabet_G_{v}"
    if D.probe("W_G", 90): print("G", v); break
D.n[0] = 700
for txt, y in (("DAY TRAIN", -1024), ("NIGHT TRAIN", 0), ("LAST TRAIN", 1024)): D.word("DoorSign", txt, D.XD - 60, y, 935, 78, 24, 90)
D.word("DoorSign", "TOUR", D.XD - 60, -1792, 700, 70, 22, 90)
for a in D.PROBES: t(LEVEL, "RemoveFromScene", {"actor": a})
print("signs placed", D.n[0] - 700 - len(D.PROBES))

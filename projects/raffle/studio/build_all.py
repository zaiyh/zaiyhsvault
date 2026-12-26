"""Raffle: joins everything Studio needs. Writes RaffleShots.lua (ModuleScript) and cast_built.luau, from shots.py, player.lua,
driver.lua, RFMoods.lua, OSCam, cast.luau and the uploaded picture ids (ids.json of the faces and the clothes, when they exist)."""
import json, os
import export_luau as X
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, "..", "..", ".."))
rd = lambda p: open(p, encoding="utf-8-sig").read()
inline = lambda n, s: f"local {n} = (function()\n{s}\nend)()\n"
def lua(x):
    if isinstance(x, dict): return "{" + ",".join((k if k.isidentifier() else f'["{k}"]') + "=" + lua(v) for k, v in x.items()) + "}"
    if isinstance(x, (list, tuple)): return "{" + ",".join(map(lua, x)) + "}"
    return "nil" if x is None else str(x).lower() if isinstance(x, bool) else json.dumps(x) if isinstance(x, str) else f"{x:.5g}" if isinstance(x, float) else str(x)
def ids(p): p = os.path.join(root, p, "ids.json"); return json.load(open(p)) if os.path.exists(p) else {}
def build():
    X.write(); d = X.data(); F, C = ids("assets/roblox/talkfaces/raffle"), ids("assets/roblox/clothing/raffle"); keyed = lambda t: "{" + ",".join(f'["{k}"]="{v}"' for k, v in t.items()) + "}"
    src = "-- Written by build_all.py: change shots.py, player.lua or driver.lua, never this file.\n" + inline("OSCam", rd(os.path.join(root, "library/camera/OSCam.lua"))) + inline("Moods", rd(os.path.join(here, "RFMoods.lua"))) + inline("PL", rd(os.path.join(here, "player.lua")))
    src += "local IDS = " + keyed(F) + "\nlocal DATA = {END=" + str(d["END"]) + ",GAIT=" + lua(d["GAIT"]) + ",HAND=" + lua(d["HAND"]) + ",shots={\n" + ",\n".join(lua(s) for s in d["shots"]) + "}}\n" + rd(os.path.join(here, "driver.lua"))
    open(os.path.join(here, "RaffleShots.lua"), "w", encoding="utf-8", newline="\n").write(src)
    open(os.path.join(here, "cast_built.luau"), "w", encoding="utf-8", newline="\n").write("local IDS, CLOTH = " + keyed(F) + ", " + keyed(C) + "\n" + rd(os.path.join(here, "cast.luau"))); return len(src), len(F), len(C)
if __name__ == "__main__": print("chars %d, faces with ids %d, clothes with ids %d" % build())

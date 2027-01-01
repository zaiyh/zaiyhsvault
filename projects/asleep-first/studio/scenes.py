"""Which file makes which module, and the film: every shot, its scene, its set and its length in frames (lengths come from shots.md, so they always add up to the voice).
A new part of the rough cut: write rough2.luau (rough3 ...) beside this file; it is picked up by itself. A shot written in a later file wins. acting.luau, Wear.luau, take.py, poses.py, contact.py, feet.py and draft.py are Scaredy-Cat's, kept for the first clip and not adapted yet."""
import re; from pathlib import Path
D = Path(__file__).resolve().parent; HEAD = "roughkit.luau"
HOUSE = ("HALL", "LIVING", "STAIRS", "KITCHEN", "BEDROOM")          # five places on the cards, one joined set
SCENES = {f"Rough{i}": f"rough{i}.luau" for i in range(1, 12) if (D / f"rough{i}.luau").exists()}
MODS = dict(Strong="Strong.luau", Faces="Faces.luau", Rig="Rig.luau", World="World.luau", **SCENES)
def rd(f): return (D / f).read_text(encoding="utf8")
ROWS = [[c.strip() for c in l.split("|")[1:]] for l in (D.parent / "shots.md").read_text(encoding="utf8").splitlines() if re.match(r"\| s\d+b? \|", l)]
LEN, T = {}, 0.0
for r in ROWS: a = round(T * 30); T += float(r[2]); LEN[r[0]] = round(T * 30) - a
OF = {s: m for m, f in SCENES.items() for s in re.findall(r"^function S\.(s\d+b?)\(", rd(f), re.M)}
def setof(card): w = "CLOUDS" if card == "DREAM clouds" else card.split()[0]; return "HOUSE" if w in HOUSE else w
def src(n):
    if n not in SCENES: return rd(MODS[n])
    fr = ", ".join(f"{k} = {v}" for k, v in LEN.items() if OF.get(k) == n)
    return rd(HEAD).replace("--FRAMES--", fr) + "\n" + rd(MODS[n]) + "\nfunction O.pose(n, t) if cur ~= n then up = S[n]() cur = n end up(t) return n end\nreturn O\n"
def film():
    out = []
    for r in ROWS:
        if r[0] in OF:
            k = re.search(r"function S\." + r[0] + r"\(\).*?begin\(\"(\w+)\"", rd(SCENES[OF[r[0]]]), re.S); assert k[1] == setof(r[4]), f"{r[0]} plays in {k[1]}, its card says {r[4]}"
            out.append('{ "%s", "%s", "SET_%s", %d }' % (r[0], OF[r[0]], k[1], LEN[r[0]]))
    return ", ".join(out)
if __name__ == "__main__":
    n = 0
    for r in ROWS: print(r[0], n, n + LEN[r[0]], r[3], r[4], "made" if r[0] in OF else "-"); n += LEN[r[0]]

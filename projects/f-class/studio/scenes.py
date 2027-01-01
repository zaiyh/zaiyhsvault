"""Which file makes which module, and the film: every shot, its scene, its set and its length in frames (lengths come from the words in shots.md, so they always add up to the voice)."""
import re; from pathlib import Path
D = Path(__file__).resolve().parent; HEAD = "acting.luau"
SCENES = {k: f for k, f in dict(Rough="rough.luau", Rough3="rough3.luau", Rough4="rough4.luau", Tests="tests.luau", Opening="opening.luau", Stunts="stunts.luau", School="school.luau", Dare="dare.luau", Home="home.luau", Night="night.luau", Past="past.luau", Search="search.luau", Train="train_scene.luau", Ending="ending.luau").items() if (D / f).exists()}
MODS = dict(Strong="Strong.luau", Faces="Faces.luau", Rig="Rig.luau", Wear="Wear.luau", World="World.luau", Moves="Moves.lua", **SCENES)
def rd(f): return next(p / f for p in (D, D.parents[2] / "library/actions", D.parents[1] / "three-words/studio", D.parents[1] / "pie/studio") if (p / f).exists()).read_text(encoding="utf8")
ROWS = [[c.strip() for c in l.split("|")[1:]] for l in (D.parent / "shots.md").read_text(encoding="utf8").splitlines() if re.match(r"\| s\d+b? \|", l)]
LEN, T = {}, 0.0
for r in ROWS: a = round(T * 30); T += float(r[2]); LEN[r[0]] = round(T * 30) - a
OF = {s: m for m, f in SCENES.items() for s in re.findall(r"^function S\.(s\d+b?)\(", rd(f), re.M)}
def src(n):
    t = rd(MODS[n])
    if n not in SCENES: return t
    fr = ", ".join(f"{k} = {v}" for k, v in LEN.items() if OF.get(k) == n)
    if n == "Tests": fr = "t1 = 60, t2 = 60, t3 = 30, t4 = 60"
    return rd(HEAD).replace("--FRAMES--", fr) + "\n" + t + "\nfunction O.pose(n, t) if cur ~= n then up = S[n]() cur = n end up(t) return n end\nreturn O\n"
def film():
    out = []
    for r in ROWS:
        if r[0] in OF: k = re.search(r"function S\." + r[0] + r"\(\).*?begin\(\"(\w+)\"", rd(SCENES[OF[r[0]]])); out.append('{ "%s", "%s", "SET_%s", %d }' % (r[0], OF[r[0]], k[1], LEN[r[0]]))
    return ", ".join(out)

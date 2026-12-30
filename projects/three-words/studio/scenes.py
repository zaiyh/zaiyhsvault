"""Which file makes which module. Every scene file after the opening gets the opening's own helpers in front (everything above its `local S = {}`), so all shots share one way of posing, lighting and moving the lens."""
from pathlib import Path
D = Path(__file__).resolve().parent; SCENES = dict(Opening="opening.luau", Birthday="birthday.luau", School="school.luau", Lake="lake.luau", Hospital="hospital.luau")
SCENES = {k: f for k, f in SCENES.items() if (D / f).exists()}; MODS = dict(Faces="Faces.luau", Rig="Rig.luau", World="World.luau", **SCENES)
def rd(f): p = D / f; return (p if p.exists() else D.parents[1] / "pie/studio" / f).read_text(encoding="utf8")
def src(n):
    t = rd(MODS[n])
    if n not in SCENES: return t
    if n != "Opening": t = rd("opening.luau").split("\nlocal S = {}")[0] + "\nlocal S = {}\n" + t + "\nfunction O.pose(n, t) if cur ~= n then up = S[n]() cur = n end up(t) return n end\nreturn O\n"
    return t.replace("--WRIST--", rd("wrist.luau"))
# every shot in the order of the film: name, scene, set, frames (from the voice, projects/three-words/shots.md; 1549 in all)
FILM = [("Opening", "STREET", dict(s1=29, s2=35, s3=37, s4=25, s5=34, s6=28, s7=32, s8=34)), ("Opening", "KITCHEN", dict(s9=33, s10=35, s11=55)), ("School", "SCHOOL", dict(s12=46, s13=28, s14=25, s15=25)),
        ("Birthday", "KITCHEN", dict(s16=26, s17=26, s18=39, s19=40, s20=24, s21=40, s22=39, s23=31)), ("Lake", "LAKE", dict(s24=40, s25=48, s26=67, s27=34, s28=26)), ("Hospital", "HOSPITAL", dict(s29=25, s30=55, s31=42, s32=35, s33=55, s34=60)),
        ("Lake", "LAKE", dict(s35=42, s36=24, s37=55, s38=28, s39=47, s40=45, s41=55))]
def film(): return ", ".join('{ "%s", "%s", "SET_%s", %d }' % (s, m, k, f) for m, k, q in FILM if m in SCENES for s, f in q.items())

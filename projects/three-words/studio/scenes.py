"""Which file makes which module. wrist.luau goes in front of the scenes, so every shot can put a number on an arm."""
from pathlib import Path
D = Path(__file__).resolve().parent; MODS = dict(Faces="Faces.luau", Rig="Rig.luau", World="World.luau", Opening="opening.luau")
def rd(f): p = D / f; return (p if p.exists() else D.parents[1] / "pie/studio" / f).read_text(encoding="utf8")
def src(n): t = rd(MODS[n]); return t.replace("--WRIST--", rd("wrist.luau")) if n == "Opening" else t

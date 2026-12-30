"""Which file makes which module. The later scenes use the helpers at the top of opening.luau (its lines before `local S = {}`), so the approved opening itself is never edited for them."""
from pathlib import Path
D = Path(__file__).resolve().parent; MODS = dict(Faces="Faces.luau", Rig="Rig.luau", World="World.luau", Opening="opening.luau", Middle="middle.luau")
rd = lambda f: (D / f).read_text(encoding="utf8")
def src(n): t = rd(MODS[n]); return rd("opening.luau").split("local S = {}\n")[0] + t if n == "Middle" else t

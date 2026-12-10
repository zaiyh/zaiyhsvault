"""Cast line-up of a project's Roblox-style avatars, in the reference's warm studio look.
Run:  blender -b -P scripts/blender/world/cast_sheet.py -- <out.png> [scale%] <project dir>"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wkit import *
import r6 as AV

OUT, SCALE = args("out/blender/cast.png")
PROJ = sys.argv[sys.argv.index("--") + 3]
cast = AV.load_cast(PROJ)
scn = scene()
BUILD = ["classic"] * 6
if os.environ.get("BUILDS"):   # proportion options: me and grandma in each build
    LINE = [(k, f, "stand", {}) for k, f in (("me", "grin"), ("grandma", "happyArcs"))] * 3; BUILD = ["classic"] * 2 + ["bighead"] * 2 + ["slim"] * 2
elif os.environ.get("HAIROPT"):   # HAIROPT="ren:Ren,Haruto,...": one character in each library hair (its colour kept)
    import json, copy; who, rigs = os.environ["HAIROPT"].split(":"); lib = json.load(open(os.path.join(AV.RBX, "hair", "library", "hair.json")))
    LINE = []
    for rg in rigs.split(","):
        sp = copy.deepcopy(cast[who]); sp["hair"]["roblox"] = [dict(lib[rg], color=cast[who]["hair"]["roblox"][0].get("color"))]
        cast[rg] = sp; LINE.append((rg, "neutralTalk", "stand", {}))
elif os.environ.get("LINE") or "_sheets" in cast:   # LINE="key:face:pose,..." or a named line-up in cast.json "_sheets"
    spec_ = os.environ.get("LINE") or cast["_sheets"][os.environ.get("SHEET", "main")]
    LINE = [tuple(x.split(":") + ["stand"])[:3] + ({},) for x in spec_.split(",")]
elif os.environ.get("FACES"):   # an emotion strip: one character, six faces
    LINE = [(os.environ["FACES"], f, "stand", {}) for f in ("happyArcs", "smug", "shocked", "terrified", "heartbroken", "laugh")]
else: LINE = [("me", "surprised", "stand", {}), ("grandma", "happyArcs", "stand", {"nose": 1, "ears": 0.7}), ("mayor", "grin", "wave", {}),
        ("otto", "cheeky", "pointSide", {}), ("teacher", "smug", "stand", {}), ("mayor_bluest", "shocked", "stand", {})]
CLOSE = bool(os.environ.get("FACES") or os.environ.get("CLOSE") or os.environ.get("HAIROPT")); YAW = 180 if os.environ.get("BACK") else 90 if os.environ.get("SIDE") else 0   # close-up camera / back view (capes)
GAP = (0.62 if (os.environ.get("FACES") or os.environ.get("HAIROPT")) else 0.85) if CLOSE else 1.3
BUILD = (BUILD + ["classic"] * len(LINE))[:len(LINE)]; MID = (len(LINE) - 1) / 2
light("fill", "AREA", (0.5, -4.0, 1.6), hexc("#ffe2c0"), 150, 4.0, (math.radians(85), 0, 0))
for i, (k, f, p, b) in enumerate(LINE):
    AV.avatar(k, cast[k], ((i - MID) * GAP, 0, 0), yaw=YAW, pose=p, face=f, blue=b, build=BUILD[i])
    text(BUILD[i] if os.environ.get("BUILDS") else k.replace("_", " "), ((i - MID) * GAP, -0.45, 0.02), 0.09, mat("lbl", hexc("#3a2a20"), 0.6))
box("floor", (20, 24, 0.1), (0, 0, -0.05), tmat("floor", "old_wood_floor", 1.5), bevel=0)
box("wall", (12, 0.1, 5), (0, 1.6, 2.5), tmat("wall", "painted_plaster_wall", 2.0, tint=hexc("#f0a868"), tint_amt=0.75), bevel=0)
light("key", "AREA", (-2.5, -3.5, 3.0), hexc("#ffcf96"), 500, 3.0, (math.radians(55), 0, math.radians(-35)))
light("rim", "AREA", (2.5, 1.0, 3.0), hexc("#ffb070"), 200, 2.0, (math.radians(-40), 0, math.radians(160)))
world = bpy.data.worlds.new("w"); scn.world = world; world.use_nodes = True; world.node_tree.nodes["Background"].inputs["Color"].default_value = list(hexc("#3a2a24")) + [1]
render(OUT, SCALE, camera((0, -max(3.0, 0.8 * len(LINE)), 1.25), (0, 0, 1.22), lens=30, fstop=0) if CLOSE else camera((0, -7.4, 1.0), (0, 0, 0.75), lens=35, fstop=0), res=(1920, 1080), save_blend=False)

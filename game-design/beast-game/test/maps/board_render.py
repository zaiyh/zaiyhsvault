"""Top-down picture of each stop map for its station board (zaiyh 2026-12-18: the board "looks like a checkerboard with circles").
Renders the map straight down in 2400 cm tiles (narrow lens from high up = nearly flat) and stitches them to exactly the
board's map area: 1880 x 1236 px for local x -2000..7600 (up) and y -7300..7300 (right), the same frame as board_maps.py px().
Run: python board_render.py <stop> [<stop> ...]   ->  stops/<stop>_top.png  (board_maps.py pastes it in)"""
import json, math, os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ue import t, RENDER
from stoplib import COLS, ROWS
H = os.path.dirname(os.path.abspath(__file__))
TILE, FOV, RES = 2400, 10.0, 512
ALT = TILE / 2 / math.tan(math.radians(FOV / 2))                     # 13700 cm: tall pieces lean at most 5 degrees at a tile edge
PX = 1880 / 14600                                                     # board px per cm
for name in sys.argv[1:]:
    spec = json.load(open(f"{H}/stops/spec/{name}.json")); cx, cy = COLS[spec["tile"][0]], ROWS[spec["tile"][1]]
    xs = [7600 - TILE * (i + .5) for i in range(4)]                   # tile centres, top row first (forward is up)
    ys = [-7300 + TILE * (j + .5) for j in range(7)]
    tr = [{"translation": {"x": cx + x, "y": cy + y, "z": ALT}, "rotation": {"pitch": -90, "yaw": 0, "roll": 0}, "scale3D": {"x": 1, "y": 1, "z": 1}} for x in xs for y in ys]
    pre = f"MAP{spec['tile'][0]}{spec['tile'][1]}_"
    def lift(dz):                                                     # indoor maps: lift the roof away so the board shows the rooms
        if not spec.get("indoor"): return
        src = ("import unreal\nfor a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():\n"
               f"    l = a.get_actor_label()\n    if l.startswith('{pre}') and '_Roof_' in l: a.add_actor_world_offset(unreal.Vector(0, 0, {dz}), False, False)\n")
        t("editor_toolset.toolsets.python_scripting.PythonScriptingTools", "execute_python", {"script": {"content": src, "language": "Python"}})
    try:
        lift(50000)
        _, ims = t(RENDER, "RenderLevelPOVs", {"transforms": tr, "render": {"resolution": RES, "fOV": FOV, "bDisableShadows": True}})
    finally: lift(-50000)
    tp = round(TILE * PX); big = Image.new("RGB", (tp * 7, tp * 4))
    for k, im in enumerate(ims): big.paste(im.convert("RGB").resize((tp, tp)), (tp * (k % 7), tp * (k // 7)))
    big.crop((0, 0, 1880, round(9600 * PX))).save(f"{H}/stops/{name}_top.png"); print("top", name, big.size, flush=True)

"""Raffle: colour sketches for the stage 2 look page (three signature images, cast as black shapes). NOT the look: Studio makes the picture.
blender -b -P projects/raffle/studio/look_sketch.py -- <out folder> [s1 s28 s33 cast shapes]      Sets, bodies and cameras come from blockout.py and shots.py."""
import sys
from pathlib import Path
_a = sys.argv[sys.argv.index("--") + 1:]; _a[0] = str(Path(_a[0]).resolve()); _want = _a[1:] or ["s1", "s28", "s33", "cast", "shapes"]; sys.argv = sys.argv[:sys.argv.index("--") + 1] + [_a[0], "s99"]
_f = Path(__file__).resolve().parent / "blockout.py"; _src = _f.read_text(encoding="utf-8").split("tt = shots.times()")
exec(compile(_src[0], str(_f), "exec"), globals())
MUSTARD, LEMON = (146, 132, 58), (255, 230, 84)
LOOK["Mum"] = (MUSTARD, (92, 88, 100), (74, 48, 36)); LOOK["PikeHome"] = (LEMON, LEMON, (120, 84, 58))
# only the ticket may be orange: the town's orange-looking surfaces, cooled (to be done in town.py at stage 4)
COOL = {(150, 74, 58): (74, 92, 98), (150, 88, 66): (112, 94, 96), (128, 84, 68): (100, 88, 92), (150, 100, 84): (112, 94, 96), (164, 96, 76): (112, 94, 96), (255, 206, 128): (255, 238, 176), (196, 156, 72): (150, 148, 140)}
for (c_, e_, a_), m_ in MATS.items():
    if c_ in COOL:
        b_ = m_.node_tree.nodes["Principled BSDF"]; q_ = (*[(v / 255) ** 2.2 for v in COOL[c_]], 1); b_.inputs["Base Color"].default_value = q_
        if e_: b_.inputs["Emission Color"].default_value = q_
def tone(old, new):                                        # one surface, another colour, from now on
    for (c_, e_, a_), m_ in MATS.items():
        if c_ == old: m_.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*[(v / 255) ** 2.2 for v in new], 1)
def cardpop():                                             # s1: the ticket is the lightest thing low in the picture; sign and boards step back
    s0["cam"]["aim"] = (-50, 82.0, 20.9); n_ = mat((250, 130, 32), .25).node_tree.nodes["Principled BSDF"]; n_.inputs["Emission Strength"].default_value = .75
    for o in bpy.data.objects:
        if o.type == "FONT" and o.data.body == "TOWN RAFFLE": o.data.materials[0] = mat((128, 138, 130))
LINING = False                                             # the empty pocket hangs out in s33 only
_actor = actor
def actor(a, u, t):
    m = _actor(a, u, t)
    if a["who"] == "Boy": keep(mesh("hood", [("ball", sized(m["torso"] @ T(0, -.4, 1.12), (2.3, 1.1, 1.1)))], (30, 58, 44)))
    P = m["torso"]
    if a["who"] == "Mum" and not a["pose"].get("sit"): keep(mesh("coat", [("box", sized(P @ T(0, 0, -.75), (2.5, 1.3, .9))), ("box", sized(P @ T(0, 0, -1.4), (2.9, 1.5, .8)))], tuple(int(v * .93) for v in MUSTARD)))
    if a["who"] == "Mum": keep(mesh("pock", [("box", sized(P @ T(s_ * 1.0, .62, -.62), (.8, .5, .8))) for s_ in (-1, 1)], (104, 92, 40))); LINING and keep(mesh("lining", [("box", sized(P @ T(.62, .98, -.62) @ R("Y", 8), (.56, .16, .8))), ("box", sized(P @ T(.68, .98, -1.05) @ R("Y", 45), (.4, .16, .4)))], (240, 236, 224))); keep(mesh("tail", [("ball", sized(m["head"] @ T(0, -.35, .85), (.7, .7, .9)))], (74, 48, 36)))
    if a["who"] == "Pike": keep(mesh("cape", [("box", sized(P @ T(0, -.05, -1.0 - .55 * i), (2.9 + .5 * i, 1.8 + .2 * i, .6))) for i in range(3)], CAPE))
    if a["who"] in ("Kid1", "Kid2") and not a["pose"].get("pyjamas"): h_ = m["head"]; keep(mesh("hoodup", [("ball", sized(h_ @ T(0, -.22, .2), (1.75, 1.5, 1.7))), ("cyl", sized(h_ @ T(0, -.3, 1.0), (.6, .6, .7)))], CAPE))
    if a["who"] == "PikeHome": keep(mesh("gown", [("box", sized(P @ T(0, 0, -1.9), (2.5, 1.5, 2.0)))] + [("box", sized(m[q_] @ T(0, 0, -.5), (1.35, 1.35, .9))) for q_ in ("armR", "armL")], LEMON))
    return m
glow = bpy.data.objects.new("glow", bpy.data.lights.new("glow", "SPOT")); sc.collection.objects.link(glow); glow.data.energy = 0; glow.data.spot_size = math.radians(60)
sc.render.resolution_x, sc.render.resolution_y = 540, 960; sc.eevee.taa_render_samples = 20
MOOD = {"s1": ("square", (.40, .44, .50), .62, .9, .04), "s28": ("flooded hill", (.60, .70, .84), .85, 3.2, .5), "s33": ("roof", (.70, .70, .72), .70, 1.0, .22)}
for name in ("s1", "s28", "s33"):
    if name not in _want: continue
    k, col, st, en, u0 = MOOD[name]; LIGHT[k] = (col, st, en); want = {int(name[1:])}; AT = [u0]; s0 = next(s for s in shots.S if s["n"] == int(name[1:]))
    if name == "s1": s0["cam"]["roll"] = 11; next(a for a in s0["actors"] if a["who"] == "RaffleMan").update(a=(-49.0, 80.2, 18.85, 130), b=(-49.0, 80.2, 18.85, 130)); cardpop(); hp = Vector((-8, 58, 30)); glow.location = (-40, 70, 48); glow.rotation_euler = (hp - glow.location).to_track_quat("-Z", "Y").to_euler(); glow.data.energy = 60000; glow.data.color = (1, .86, .55)
    else: glow.data.energy = 0
    if name == "s28":
        c = s0["cam"]; c["lens"] = tuple(float(v) for v in np.array(c["lens"]) + (-1.6, -.75, -.5)); c["aim"] = tuple(float(v) for v in np.array(c["aim"]) + (0, 0, -1.0)); c["fov"] = 42; tone((150, 146, 138), (70, 76, 88)); tone((142, 138, 130), (64, 70, 82)); [a["pose"].update(RA=(58, 16), LA=(58, 16)) for a in s0["actors"]]; flood.data.materials.clear(); flood.data.materials.append(mat((92, 116, 136)))
    cam.data.shift_y = -.13 if name == "s33" else 0
    if name == "s33":
        GROUP["cover"] = [mesh("cover", [("box", T(0, 0, town.RIDGE) @ R("X", -math.degrees(math.atan2(7, 9))) @ T(0, 3.0, .75) @ np.diag([4.4, 4.0, .3, 1]))], (72, 80, 92))]; LINING = True; s0["life"] = False; s0["cam"] = shots.C((1.5, 11.8, 26.0), (.15, .35, 22.4), 0, 43); m_ = next(a for a in s0["actors"] if a["who"] == "Mum"); m_["pose"].update(RA=(16, 10), HT=(24, 24), HU=(-8, -8), BF=0, face="wistful"); m_["keys"] = None; m_["a"] = m_["b"] = (-1.45, .35, 21.3, 80); b_ = next(a for a in s0["actors"] if a["who"] == "Boy"); b_["keys"] = None; b_["a"] = b_["b"] = (1.75, .35, 21.3, 80); flood.data.materials.clear(); flood.data.materials.append(mat((112, 124, 130)))
    exec(compile("tt = shots.times()" + _src[1], str(_f), "exec"), globals()); (out / f"{name[0]}{int(name[1:]):02d}_{int(u0 * 100):02d}.png").replace(out / f"{name}.png")
LINE = [("Boy", {}), ("Mum", {}), ("Pike", {}), ("Kid2", {}), ("RaffleMan", {}), ("PikeHome", {})]
if "cast" in _want or "shapes" in _want:
    for g in GROUP: show(g, False)
    for o in (land, river, flood, KW, KO): o.hide_render = True
    bg.inputs[0].default_value = (.80, .77, .70, 1); bg.inputs[1].default_value = .8; sun.data.energy = 2.4; sun.rotation_euler = (math.radians(50), 0, math.radians(20)); lamp.data.energy = 0
    for i, (w_, p) in enumerate(LINE):
        b = actor(shots.A(w_, ((i - 2.5) * 4.75, 0, 0, -90), face={"Mum": "hopeful", "Pike": "calm", "PikeHome": "cheerful", "RaffleMan": "show"}.get(w_, "worried"), RA=(4, 6), LA=(4, 6)), 0, 0)
        if w_ == "Pike": place("basket", b["armL"] @ T(0, .75, -1.75))
        if w_ == "PikeHome": place("mug", b["armR"] @ T(0, .6, -.9))
    cam.data.shift_y = 0; cam.data.type = "ORTHO"; cam.data.sensor_fit = "HORIZONTAL"; cam.data.ortho_scale = 29.5; cam.matrix_world = Matrix(look(np.array((0, -30, 3.1)), np.array((0, 0, 3.1)), 0).tolist()); sc.render.resolution_x, sc.render.resolution_y = 1200, 290
    for name in ("cast", "shapes"):
        if name == "shapes":
            kk = bpy.data.materials.new("k"); kk.use_nodes = True; b = kk.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (0, 0, 0, 1); b.inputs["Specular IOR Level"].default_value = 0; sc.view_layers[0].material_override = kk
        bpy.context.view_layer.update(); sc.render.filepath = str(out / f"{name}.png"); bpy.ops.render.render(write_still=True); print("[look]", name, flush=True)

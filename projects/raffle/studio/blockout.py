"""Raffle: plain-block test frames of the shot plan (framing, places, moves). NOT the look: Studio makes the picture.
blender -b -P projects/raffle/studio/blockout.py -- <out folder> [s1 s5 ...] [--at 0.05,0.9]"""
import bpy, sys, os, math, json
import numpy as np
from pathlib import Path
from mathutils import Matrix, Vector
here = Path(__file__).resolve().parent; root = here.parents[2]; sys.path.insert(0, str(here))
import town, shots
from town import T, R
argv = sys.argv[sys.argv.index("--") + 1:]; out = Path(argv[0]); out.mkdir(parents=True, exist_ok=True); AT = [0.04, 0.5, 0.94]
if "--at" in argv: AT = [float(x) for x in argv[argv.index("--at") + 1].split(",")]
want = {int(a[1:]) for a in argv[1:] if a[0] == "s" and a[1:].isdigit()} or set(range(1, 34))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
MATS = {}
def mat(col, em=0.0, alpha=1.0):
    k = (tuple(col), em, alpha)
    if k not in MATS:
        m = bpy.data.materials.new("m"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; c = (*[(v / 255) ** 2.2 for v in col], 1); b.inputs["Base Color"].default_value = c; b.inputs["Roughness"].default_value = 0.8
        if em: b.inputs["Emission Color"].default_value = c; b.inputs["Emission Strength"].default_value = em
        if alpha < 1: b.inputs["Alpha"].default_value = alpha
        MATS[k] = m
    return MATS[k]
def cube(): return np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]), [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
def wedge(): return np.array([(-.5, -.5, -.5), (.5, -.5, -.5), (-.5, .5, -.5), (.5, .5, -.5), (-.5, .5, .5), (.5, .5, .5)]), [(0, 2, 3, 1), (2, 4, 5, 3), (0, 1, 5, 4), (0, 4, 2), (1, 3, 5)]
def cyl(n=14):
    v = [(0.5 * math.cos(2 * math.pi * i / n), 0.5 * math.sin(2 * math.pi * i / n), z) for z in (-.5, .5) for i in range(n)]; return np.array(v), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
def ball(n=12, m=7):
    v = [(0.5 * math.sin(math.pi * j / m) * math.cos(2 * math.pi * i / n), 0.5 * math.sin(math.pi * j / m) * math.sin(2 * math.pi * i / n), 0.5 * math.cos(math.pi * j / m)) for j in range(m + 1) for i in range(n)]; return np.array(v), [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m) for i in range(n)]
GEO = {"box": cube(), "wedge": wedge(), "cyl": cyl(), "ball": ball()}
def mesh(name, items, col, em=0.0, alpha=1.0):                      # items = [(shape, matrix with size in it)]
    V, F, n = [], [], 0
    for sh, M in items:
        v, f = GEO[sh]; V.append((M @ np.c_[v, np.ones(len(v))].T).T[:, :3]); F += [tuple(i + n for i in q) for q in f]; n += len(v)
    me = bpy.data.meshes.new(name); me.from_pydata(np.vstack(V).tolist(), [], F); me.materials.append(mat(col, em, alpha)); ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); return ob
def sized(M, size): return M @ np.diag([*size, 1.0])
def text(s, M, w, h, ink):
    cu = bpy.data.curves.new("t", "FONT"); cu.body = s; cu.align_x, cu.align_y = "CENTER", "CENTER"; cu.size = 1; cu.materials.append(mat(ink, 0.3)); o = bpy.data.objects.new("t", cu); sc.collection.objects.link(o); bpy.context.view_layer.update(); k = min(w * 0.9 / max(o.dimensions.x, .01), h * 0.78 / max(o.dimensions.y, .01)); o.matrix_world = Matrix((M @ R("X", 90) @ np.diag([k, k, k, 1])).tolist()); return o
GROUP = {}; b = {}
for q in town.build().parts:
    em = 1.2 if q["mat"] == "Neon" else 0.0; b.setdefault((q["group"], tuple(q["col"]), em, 1 - q["tr"]), []).append((q["shape"], sized(q["M"], q["size"])))
    if q["text"]: GROUP.setdefault(q["group"], []).append(text(q["text"][0], q["M"] @ T(0, -q["size"][1] / 2 - 0.03, 0), q["size"][0], q["size"][2], q["text"][1]))
for (g, c, em, al), it in b.items(): GROUP.setdefault(g, []).append(mesh(g, it, c, em, al))
xs, ys = np.arange(-130, 72, 2.0), np.arange(-90, 134, 2.0); V = [(x, y, town.ground(x, y) - 0.12) for y in ys for x in xs]; n = len(xs); F = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(len(ys) - 1) for i in range(n - 1)]
me = bpy.data.meshes.new("land"); me.from_pydata(V, [], F); me.materials.append(mat(town.GRASS)); land = bpy.data.objects.new("land", me); sc.collection.objects.link(land)
def plane(z, col, size=700, at=(0, 0)): return mesh("water", [("box", T(at[0], at[1], z - 0.1) @ np.diag([size, size, 0.2, 1]))], col)
river, flood = plane(-1.0, (96, 104, 100)), plane(14.0, (112, 124, 130))
KW = mesh("kw", [("box", T(town.KIT[0], 4, -0.1) @ np.diag([20, 24, 0.2, 1]))], (70, 92, 108)); KO = mesh("ko", [("box", T(town.KIT[0], -45, -0.1) @ np.diag([120, 73, 0.2, 1]))], (58, 74, 88))
GLB = {}
def prop(name):
    if name not in GLB:
        d = root / "library/props" / f"raffle_{name}"; old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=str(d / f"raffle_{name}_parts.glb")); js = json.load(open(d / f"raffle_{name}_parts.json")); L = []
        for o in set(bpy.data.objects) - old:
            if o.type != "MESH": bpy.data.objects.remove(o); continue
            key = o.name.split(".")[0]; rm, rgb, part = js["meshes"][key]; me = o.data; me.transform(o.matrix_world); me.materials.clear(); me.materials.append(mat(rgb, 1.2 if rm == "Neon" else 0)); L.append((me, part)); bpy.data.objects.remove(o)
        GLB[name] = (L, js["pivots"])
    return GLB[name]
TMP = []
def keep(o): TMP.append(o); return o
def rotx(axis, deg): return np.array(Matrix.Rotation(math.radians(deg), 4, Vector(axis)))
def turn(pv, deg): at = pv["at"]; return T(*at) @ rotx(pv["axis"], deg) @ T(*[-v for v in at])
def place(name, M, parts=None):
    L, pv = prop(name)
    for me, part in L: o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.matrix_world = Matrix((M @ (parts or {}).get(part, np.eye(4))).tolist()); keep(o)
CAPE, SKIN = (126, 130, 136), (240, 200, 168)
LOOK = {"Boy": ((38, 72, 54), (70, 78, 96), (92, 62, 42)), "Mum": ((206, 162, 58), (92, 88, 100), (74, 48, 36)), "Pike": (CAPE, (86, 84, 92), (120, 84, 58)), "PikeHome": ((250, 214, 60), (250, 214, 60), (120, 84, 58)), "RaffleMan": ((58, 50, 70), (40, 40, 48), (60, 50, 44)), "Win1": ((112, 120, 134), (70, 72, 82), (80, 60, 44)), "Win2": ((146, 118, 124), (84, 78, 92), (150, 116, 70)), "Big": ((104, 132, 128), (78, 82, 96), (110, 78, 52)), "Small": ((166, 150, 120), (92, 90, 104), (150, 116, 70))}
FACE = {"scream": ("O", 9), "scared": ("o", 8), "cry": ("O", 10), "tears": ("n", 9), "stunned": ("o", 6), "worried": ("n", 8), "guilty": ("n", 8), "smile_talk": ("u", 2), "tired_talk": ("o", 5), "cheerful": ("O", 3), "show": ("O", 3), "polite": ("u", 2), "proud": ("u", 2), "hopeful": ("u", 5), "wistful": ("u", 5), "sly": ("u", -6), "cross": ("n", -10), "set": ("-", -8), "flat": ("-", 0), "calm": ("-", 1), "puzzled": ("-", 6), "unsure": ("-", 7), "tired": ("n", 5), "solemn": ("n", 2), "curious": ("o", 3)}
def actor(a, u, t):
    p, who = a["pose"], a["who"]; m = shots.body(a, u, t); top, leg, hair = LOOK.get(who, (CAPE, (88, 86, 94), (84, 62, 46) if hash(who) % 2 == 0 else (60, 48, 42)))
    if p.get("pyjamas"): top = leg = (250, 214, 60)
    cape = top == CAPE; I = lambda M, *s: ("box", sized(M, s))
    keep(mesh(who, [I(m["torso"], 2, 1, 2), I(m["armR"], .98, .98, 2), I(m["armL"], .98, .98, 2)], top)); keep(mesh(who, [I(m["legR"], .97, .97, 2), I(m["legL"], .97, .97, 2)], leg)); keep(mesh(who, [("ball", sized(m["head"], (1.24, 1.24, 1.3))), I(m["handR"], .8, .8, .3), I(m["handL"], .8, .8, .3)], SKIN))
    h = m["head"]; keep(mesh(who, [("ball", sized(h @ T(0, -.16, .2), (1.42, 1.3, 1.24)))] + ([("ball", sized(h @ T(0, -.72, .05), (.7, .6, .7)))] if who == "Mum" else []) + ([("box", sized(h @ T(0, -.5, -.4), (1.2, .5, 1.1)))] if who in ("Pike", "PikeHome", "Win2") else []), hair))
    f = p.get("face", "calm"); f = shots.keyed(f, u) if isinstance(f, list) else f if isinstance(f, str) else (f[0] if u < .45 else f[1]); mo, br = FACE[f]; dark = [("ball", sized(h @ T(s * .24, .585, .04), (.17, .1, .26 if f in ("scared", "stunned", "scream") else .2))) for s in (-1, 1)] + [("box", sized(h @ T(s * .25, .6, .27) @ R("Y", s * br * 2.2), (.27, .06, .06))) for s in (-1, 1)]
    dark += {"O": [("ball", sized(h @ T(0, .56, -.3), (.42, .14, .4)))], "o": [("ball", sized(h @ T(0, .585, -.27), (.2, .1, .2)))], "-": [("box", sized(h @ T(0, .6, -.26), (.3, .06, .05)))], "u": [("box", sized(h @ T(s * .1, .6, -.26) @ R("Y", -s * 24), (.22, .06, .055))) for s in (-1, 1)], "n": [("box", sized(h @ T(s * .1, .6, -.28) @ R("Y", s * 24), (.22, .06, .055))) for s in (-1, 1)]}[mo]; keep(mesh(who, dark, (34, 26, 28)))
    if cape: keep(mesh(who, [I(m["torso"] @ T(0, -.1, -.9), 2.5, 1.7, 1.9), I(m["torso"] @ T(0, 0, .5), 2.3, 1.3, 1.1)], tuple(int(c * .93) for c in top)))
    if who == "Mum": keep(mesh(who, [I(m["torso"] @ T(0, 0, -1.1), 2.16, 1.2, 1.1)] if not p.get("sit") else [I(m["torso"] @ T(0, .1, -.7), 2.2, 1.4, .8)], tuple(int(c * .95) for c in top))); keep(mesh(who, [I(m["torso"] @ T(s * .6, .56, -.55), .66, .14, .7) for s in (-1, 1)], (168, 126, 40)))
    if who in ("Pike", "PikeHome"): keep(mesh(who, [("cyl", sized(m["torso"] @ T(0, 0, 1.0), (1.3, 1.3, .36))), I(m["torso"] @ T(.45, .68, .3), .36, .14, 1.3)], (116, 56, 98)))
    if who == "RaffleMan": place("tophat", h @ T(0, -.1, .56) @ np.diag([.9, .9, .9, 1]) @ R("Z", 180)); keep(mesh(who, [I(m["torso"] @ R("Y", 36), .4, 1.08, 2.4)], (176, 60, 64)))
    if p.get("blanket"): keep(mesh(who, [I(m["torso"] @ T(0, -.2, -.1), 2.5, 1.5, 2.1)], [(150, 130, 124), (120, 134, 150), (166, 160, 140)][sum(map(ord, who)) % 3]))
    return m
def card(M): keep(mesh("card", [("box", sized(M, (.95, .05, .68)))], (250, 130, 32), .25)); [keep(text("42", M @ R("Z", q) @ T(0, -.04, 0), .9, .66, (40, 30, 26))) for q in (0, 180)]
POSE = {"open": (0, 0, 0, 0), "hold": (-5, -6, 122, -1), "fist": (80, 90, 46, 17)}
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_fit = "VERTICAL"; cam.data.clip_end = 900; cam.data.clip_start = 0.05
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun); sun.data.angle = .1; sun.rotation_euler = (math.radians(48), 0, math.radians(200))
lamp = bpy.data.objects.new("lamp", bpy.data.lights.new("lamp", "POINT")); sc.collection.objects.link(lamp); lamp.data.color = (1, .78, .5); lamp.location = (town.KIT[0] - 2.9, 1.0, 5.2)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]
LIGHT = {"square": ((.52, .56, .62), .85, 1.4), "hill": ((.42, .62, .9), .9, 3.0), "street": ((.55, .57, .6), .85, 1.5), "kitchen": ((.16, .20, .32), 1.0, 0), "roofnight": ((.10, .13, .22), 1.0, .35), "roof": ((.62, .65, .7), .85, 1.3), "flooded hill": ((.58, .68, .82), .9, 2.8)}
sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x, sc.render.resolution_y = 270, 480; sc.eevee.taa_render_samples = 12; sc.view_settings.view_transform = "Standard"
def look(p, l, roll):
    f = (l - p) / np.linalg.norm(l - p); r = np.cross(f, (0, 0, 1)); r /= np.linalg.norm(r); up = np.cross(r, f); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = r, up, -f, p; return M @ R("Z", roll)
def show(g, on): [setattr(o, "hide_render", not on) for o in GROUP.get(g, [])]
tt = shots.times()
for s in shots.S:
    if s["n"] not in want: continue
    k = s["set"]; kit = k == "kitchen"; dur = tt[s["n"]] - tt[s["n"] - 1]; fl = bool(s.get("flood"))
    for g in GROUP: show(g, (g in ("kitchen", "kitchenout", "table")) == kit and (g != "older" or s.get("older")) and (g != "rooflife" or s.get("life")))
    for o in GROUP["table"]: o.location = (*s.get("table", (0, 0)), 0)
    land.hide_render = kit; river.hide_render = kit or fl; flood.hide_render = not fl; col, st, en = LIGHT[k]; bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = st; sun.data.energy = en; lamp.data.energy = 1500 if kit else 0
    for u in AT:
        t = u * dur; e = shots.ease(u); p, l, roll, fov = shots.camera(s["cam"], u); CM = look(p, l, roll); cam.matrix_world = Matrix(CM.tolist()); cam.data.angle = math.radians(fov)
        B = {a["who"]: actor(a, u, t) for a in s["actors"]}; KW.hide_render = not (kit and s["water"][0] is not None)
        if kit: KO.hide_render = False; KO.location.z = s["outside"][0] + (s["outside"][1] - s["outside"][0]) * e
        else: KO.hide_render = True
        if not KW.hide_render: KW.location.z = s["water"][0] + (s["water"][1] - s["water"][0]) * e
        for q in s["props"]:
            nm = q["name"]; pos = np.array(shots.keyed(q["a"], u), float) if isinstance(q["a"], list) else np.array(q["a"], float) + (np.array(q["b"], float) - np.array(q["a"], float)) * e
            if q["on"]:
                who, side = q["on"]; H = B[who]["hand" + side]; sc3 = np.linalg.norm(H[:3, 0]); H = H @ np.diag([1 / sc3] * 3 + [1])
                if q.get("upright") or nm == "suitcase": f = B[who]["torso"][:3, 1] / sc3; H = T(*H[:3, 3]) @ R("Z", math.degrees(math.atan2(f[1], f[0])) - 90 + (90 if nm == "suitcase" else 0)) @ R("X", q.get("tip", 0))
                M = H
                if nm == "hand": M = B[who]["hand" + side] @ T(0, 0, .55) @ np.diag([1 / .75 * 1.0] * 3 + [1]) @ R("X", 90) @ R("Z", 0)
                elif nm == "torch": M = H @ R("X", 90) @ R("Z", q.get("turn", 0))
                elif nm == "card": f = CM[:3, 3] - H[:3, 3]; M = T(*(H[:3, 3] + H[:3, 2] * -.45)) @ R("Z", math.degrees(math.atan2(f[1], f[0])) + 90)
            elif q["rot"][0] == "lens": f = p - pos; f[2] = 0; f /= np.linalg.norm(f); M = np.eye(4); M[:3, 1], M[:3, 2] = (0, 0, -1), f; M[:3, 0] = np.cross(M[:3, 1], M[:3, 2]); M[:3, 3] = pos; roll2 = q["rot"][1] + (q["rot2"][1] - q["rot"][1]) * e; M = M @ R("Z", roll2) if nm != "card" else T(*pos) @ R("Z", math.degrees(math.atan2(f[1], f[0])) + 90) @ R("Y", roll2)
            else: a0, a1 = q["rot"], q["rot2"]; r = [a0[i] + (a1[i] - a0[i]) * e for i in range(3)]; M = T(*pos) @ R("Z", r[0]) @ R("X", r[1]) @ R("Y", r[2])
            if nm == "card": card(M)
            elif nm == "ball": keep(mesh("ball", [("ball", sized(M @ T(0, 0, -.3), (.5, .5, .5)))], (246, 244, 236)))
            elif nm == "box": keep(mesh("box", [("box", sized(M @ T(0, 0, .95), (2.4, 1.9, 1.9)))], (176, 146, 108))); [keep(text("KITCHEN", M @ R("Z", z) @ T(0, -.97, 1.0), 2.2, .6, (60, 44, 36))) for z in (0, 180)]
            elif nm == "floatdoor": keep(mesh("fd", [("box", sized(M, (3, 6.4, .3)))], (104, 66, 60)))
            elif nm == "kettle": keep(mesh("kp", [("box", sized(M @ T(6, 0, 0), (16, .1, .1)))], (110, 90, 70))); place("stove", M @ T(0, 0, -2.2) @ np.diag([.7, .7, .7, 1]))
            elif nm == "hand":
                pv = prop("hand")[1]; ps = q["pose"]; h = list(shots.keyed([(k, POSE[w]) for k, w in ps], u)) if isinstance(ps, list) else [POSE[ps[0]][i] + (POSE[ps[1]][i] - POSE[ps[0]][i]) * e for i in range(4)]; sink = shots.keyed(q["sink"], u) if "sink" in q else 0; h[2] += (q.get("thumb", (0, 0))[1]) * -e; N = turn(pv["near"], h[0]); TH = turn(pv["thumb"], h[2]); place("hand", M, {"near": N, "far": N @ turn(pv["far"], h[1]), "thumb": TH, "thumbtip": TH})
                if q.get("card"): sz = shots.keyed(q["size"], u) if "size" in q else 1; card(M @ T(-.02, -.8 + sink, .142) @ R("X", -2) @ R("X", -90) @ R("Y", 90 if q["rot"][0] != "lens" else 180) @ np.diag([sz, sz, sz, 1]))
                if q.get("cuff"): keep(mesh("cuff", [("box", sized(M @ T(.05, 1.5, 0), (.98, 1.7, .8)))], LOOK["Boy"][0]))
            elif nm == "sandbags": keep(mesh("sb", [("ball", sized(M @ T(-1.1 + (i % 3) * 1.0 + (i > 2) * .5, 0, .45 + (i > 2) * .75), (1.6, 1.3, 1.0))) for i in range(5)], (166, 150, 118)))
            elif nm == "mat": keep(mesh("mat", [("box", sized(M, (2.6, 1.5, .1)))], (120, 96, 84)))
            else:
                pv = prop(nm)[1]; parts = {}
                if "leaf" in q: lf = shots.keyed(q["leaf"], u) if isinstance(q["leaf"], list) else q["leaf"][0] + (q["leaf"][1] - q["leaf"][0]) * e; parts["leaf"] = turn(pv["leaf"], -lf); parts["sign"] = parts["leaf"]
                if "spin" in q: parts[q["spin"][0]] = turn(pv[q["spin"][0]], q["spin"][1] * t)
                if "swing" in q: parts[q["swing"][0]] = turn(pv[q["swing"][0]], q["swing"][1] * math.sin(t * 5 + .6))
                place(nm, M, parts); I = np.eye(4)
                if nm == "gate": keep(text("HILL HOUSE", M @ T(-4.5, -.87, 5), 1.3, 1.0, (30, 50, 40))); [keep(text("WINNERS ONLY", M @ parts["leaf"] @ T(1.75, y, 5.25) @ R("Z", z), 2.6, .9, (150, 30, 30))) for y, z in ((-.32, 0),)]
                if nm == "board": [keep(text(w, M @ parts["plate"] @ T(.05, 0, z) @ R("Z", 180 if q.get("back") else 0) @ T(0, -.09, 0), 3.1, hh, ink)) for w, z, hh, ink in (("SOLD", 5.35, 1.3, (250, 246, 236)), ("RIVER VIEW!", 4.17, .8, (30, 60, 48)))]
                if nm == "numbers": [keep(text(c, M @ parts.get("cards", I) @ T(x, -.2, 4.35), 1.7, 3.0, (30, 28, 34))) for c, x in (("4", -.96), ("2", .96))]
            if q.get("beam"): keep(mesh("beam", [("cyl", sized(M @ T(0, -5.5, 0) @ R("X", 90), (.35, .35, 9)))], (255, 244, 206), 1.0, .3))
        bpy.context.view_layer.update(); sc.render.filepath = str(out / f"s{s['n']:02d}_{int(u * 100):02d}.png"); bpy.ops.render.render(write_still=True)
        for o in TMP: bpy.data.objects.remove(o)
        TMP.clear()
    print("shot", s["n"], flush=True)

"""Candles: do the holes and the blue candle read on a phone? Plain test pictures from the plan's own lenses. NOT the look: Studio makes the picture.
blender -b -P projects/candles/studio/cake_test.py -- <out folder> [names]"""
import bpy, sys, math, json
import numpy as np
from pathlib import Path
from mathutils import Matrix, Vector
root = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(root / "scripts/blender/props"))
from candles_kit import spots, BOARD, RAD
a = sys.argv[sys.argv.index("--") + 1:]; out = Path(a[0]).resolve(); out.mkdir(parents=True, exist_ok=True); want = a[1:]
TABLE = 2.0; TOP = TABLE + BOARD + RAD
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; T = Matrix.Translation; R = lambda ax, d: Matrix.Rotation(math.radians(d), 4, ax)
def mat(c, em=0.0, al=1):
    m = bpy.data.materials.new("m"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; q = (*[(v / 255) ** 2.2 for v in c], 1); b.inputs["Base Color"].default_value = q; b.inputs["Roughness"].default_value = .6
    if em: b.inputs["Emission Color"].default_value = q; b.inputs["Emission Strength"].default_value = em
    return m
G = {}
def prop(n, M):
    if n not in G:
        d = root / "library/props" / n; old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=str(d / f"{n}_parts.glb")); js = json.load(open(d / f"{n}_parts.json"))["meshes"]; G[n] = []
        for o in set(bpy.data.objects) - old:
            if o.type == "MESH": me = o.data; me.transform(o.matrix_world); me.materials.clear(); rm, rgb, _ = js[o.name.split(".")[0]]; me.materials.append(mat(rgb, 3 if rm == "Neon" else 0)); G[n].append(me)
            bpy.data.objects.remove(o)
    for me in G[n]: o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); o.matrix_world = M; TMP.append(o)
def box(M, s, c, em=0, ball=False, bev=.05):
    if ball: bpy.ops.mesh.primitive_uv_sphere_add(radius=.5, segments=32, ring_count=16)
    else: bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.active_object; o.matrix_world = M @ Matrix.Diagonal((*s, 1)); o.data.materials.append(mat(c, em)); TMP.append(o)
    if ball: bpy.ops.object.shade_smooth()
    return o
def light(kind, loc, e, c, size=.1, aim=None, spot=40):
    L = bpy.data.lights.new("l", kind); L.energy = e; L.color = c; o = bpy.data.objects.new("l", L); sc.collection.objects.link(o); o.location = loc; TMP.append(o)
    if kind == "SPOT": L.spot_size = math.radians(spot); L.spot_blend = .5
    if kind != "SUN": L.shadow_soft_size = size
    if kind == "AREA": L.size = size
    if aim is not None: o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
def person(x, y, floor, k, shirt, face, lean=0, down=0, legs=(60, 66, 84), hair=(92, 62, 42)):
    H = T((x, y, floor + 2 * k)) @ R("X", lean); B = lambda M, *s: H @ M  # hips; faces -Y; lean > 0 = toward the lens
    box(H @ T((0, 0, k)), (2 * k, k, 2 * k), shirt)
    for s in (-1, 1): box(H @ T((s * 1.5 * k, 0, k)), (.96 * k, .96 * k, 2 * k), shirt); box(T((x + s * .5 * k, y, floor + k)), (.96 * k, .96 * k, 2 * k), legs)
    h = H @ T((0, 0, 2.62 * k)) @ R("X", down); box(h, (1.24 * k, 1.24 * k, 1.24 * k), (240, 200, 168), ball=True); box(h @ T((0, .18 * k, .24 * k)), (1.46 * k, 1.36 * k, 1.2 * k), hair, ball=True)
    dk = (30, 26, 26); f = .60 * k
    for s in (-1, 1): box(h @ T((s * .24 * k, -f + .03, .02 * k)), (.17 * k, .08, (.30 if face == "o" else .24) * k), dk, ball=True); box(h @ T((s * .25 * k, -f + .05, .27 * k)) @ R("Y", s * (12 if face == "o" else -8)), (.26 * k, .05, .05 * k), dk)
    box(h @ T((0, -f + .05, -.27 * k)), ((.16, .08, .20) if face == "o" else (.30, .06, .06)) if k == 1 else ((.13, .08, .16) if face == "o" else (.22, .06, .045)), dk, ball=face == "o")
def cake(kind, lit=False, tissue=False, fallen=False):
    base = T((0, 0, TABLE)); prop("ca_cake" if kind in ("one", "forty") else "ca_cake_holes", base)
    if kind != "forty":
        if not tissue: prop("ca_candle_blue", T((0, 0, TOP - .03)))
        if lit: prop("ca_flame", T((0, 0, TOP + .52 + .04)))
    else:
        for p in spots(): prop("ca_candle_yellow", base @ T((p[0], p[1], p[2] - .04))); prop("ca_flame", base @ T((p[0], p[1], p[2] + .46)))
    if tissue: prop("ca_tissue", T((0, 0, TOP)))
    if fallen: prop("ca_stub", base @ T((.44, -1.30, .145)) @ R("Y", 88) @ R("X", -8))
def room(night, sunny=False):
    c = (72, 84, 110) if night else (232, 190, 140) if not sunny else (244, 222, 186)
    box(T((0, 9, 5)), (30, .3, 14), c); box(T((0, 0, -.1)), (30, 30, .2), (120, 92, 70)); box(T((0, 0, TABLE - .1)), (5.2 if night else 6.5, 3.2, .2), (150, 116, 84) if night else (236, 232, 224)); box(T((0, 0, TABLE / 2 - .1)), (4.4, 2.4, TABLE - .2), (96, 110, 128) if night else (206, 200, 190))
    for i in range(9): box(T((-7 + i * 1.75, 8.8, 6.6 + .35 * math.cos(i))), (.9, .1, .6), [(210, 90, 90), (120, 170, 120), (240, 236, 224)][i % 3]) if not night else None
def look(p, l, vfov):
    p, l = Vector(p), Vector(l); d = l - p; tilt = math.degrees(math.atan2(d.z, math.hypot(d.x, d.y))); assert abs(tilt) <= 6.01, f"tilt {tilt:.1f}"
    cam.location = p; cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); cam.data.angle = math.radians(vfov)
WARM, COOL = (1, .78, .5), (.55, .68, 1)
def torch(x, y, z, aim, e=260): light("SPOT", (x, y, z), e, (1, .86, .62), .04, aim, 50)
def s2(): room(0); cake("one", lit=True); person(0, 1.75, 1.2, .75, (186, 52, 52), "-", 14, -4); light("POINT", (0, -.12, TOP + .75), 14, WARM, .05); light("AREA", (-4, -4, 8), 260, WARM, 3, (0, 1, 3)); look((0, -2.9, 3.35), (0, 1, 3.75), 40)
def s14(): room(0); cake("forty"); person(0, 2.4, 0, 1, (240, 196, 60), "-", 8); light("POINT", (0, -.4, TOP + .9), 90, WARM, .4); light("AREA", (-4, -4, 8), 120, WARM, 3, (0, 1, 3)); look((0, -4.2, 3.35), (0, 1, 3.55), 44)
def s24(): room(1); cake("mum", tissue=True); person(.62, 1.75, 1.2, .75, (150, 170, 205), "-", 14, -6); torch(-2.3, -1.9, 2.75, (.25, -.4, 2.8)); light("AREA", (6, 3, 8), 130, COOL, 3, (0, 0, 3)); light("AREA", (0, -6, 6), 40, COOL, 4, (0, 0, 3)); look((0, -3.6, 3.0), (.12, 1, 3.4), 42)
def s25(): room(1); cake("mum", tissue=True); person(.75, 1.75, 1.2, .75, (150, 170, 205), "-", 14, -6); torch(1.9, -1.2, 3.7, (.1, -.3, 2.9)); light("AREA", (6, 3, 8), 130, COOL, 3, (0, 0, 3)); light("AREA", (0, -6, 6), 40, COOL, 4, (0, 0, 3)); look((-.6, -4.6, 3.75), (.1, 1, 3.6), 40)
def s28(): room(1); cake("mum"); person(0, 1.75, 1.2, .75, (150, 170, 205), "o", 14, -4); torch(-1.9, -1.5, 3.6, (0, .3, 3.6), 200); light("AREA", (6, 3, 8), 130, COOL, 3, (0, 0, 3)); light("AREA", (0, -6, 6), 40, COOL, 4, (0, 0, 3)); look((0, -2.9, 3.35), (0, 1, 3.75), 40)
def s36(): room(0, True); cake("mum", fallen=True); person(0, 1.9, 1.2, .75, (150, 170, 205), "-", 0, 6); person(-2.6, 6, 0, 1, (240, 196, 60), "-", 0, 0, (120, 90, 110), (74, 48, 36)); box(T((.45, 1.35, 3.5)), (.6, .4, .75), (196, 160, 116)); [prop("ca_stub", T((.28 + .11 * i, 1.35, 3.78 + .03 * (i % 2))) @ R("Y", i * 9 - 14)) for i in range(4)]; light("SUN", (0, 0, 9), 2.2, (1, .93, .8), aim=(3, 5, 0)); light("AREA", (0, -6, 7), 200, (1, .97, .92), 4, (0, 0, 3)); look((0, -5.2, 3.75), (0, 1, 3.4), 46)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_fit = "VERTICAL"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]
sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x, sc.render.resolution_y = 540, 960; sc.eevee.taa_render_samples = 24; sc.view_settings.view_transform = "Standard"
for n, f in (("s2", s2), ("s14", s14), ("s24", s24), ("s25", s25), ("s28", s28), ("s36", s36)):
    if want and n not in want: continue
    TMP = []; night = n in ("s24", "s25", "s28"); bg.inputs[0].default_value = (.10, .13, .22, 1) if night else (.5, .42, .34, 1); bg.inputs[1].default_value = .5 if night else .6
    f(); sc.render.filepath = str(out / f"{n}.png"); bpy.ops.render.render(write_still=True); print("[test]", n, flush=True)
    for o in TMP: bpy.data.objects.remove(o)

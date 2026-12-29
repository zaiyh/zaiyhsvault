"""Pie: grey stills of the risky shots, R6 blocks at true size with the real props. Judges staging only: who is hidden, what fits a tall frame. NOT the look.
blender -b -P projects/pie/studio/grey.py -- [shots]     -> out/pie/grey/<shot>.png and sheet.png
Heading 0 = +Y (fridge), 90 = +X (street door), 180 = stairs, 270 = window. yaw = the way a person faces, same scale."""
import bpy, sys, math, json
import numpy as np
from pathlib import Path
from mathutils import Matrix, Vector
root = Path(__file__).resolve().parents[3]; out = root / "out/pie/grey"; out.mkdir(parents=True, exist_ok=True)
want = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; T = lambda *p: Matrix.Translation(p); R = lambda ax, d: Matrix.Rotation(math.radians(d), 4, ax)
W, H = 405, 720; sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.view_settings.view_transform = "Standard"
sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; BG = sc.world.node_tree.nodes["Background"]
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_fit = "VERTICAL"
sun = bpy.data.objects.new("s", bpy.data.lights.new("s", "SUN")); sc.collection.objects.link(sun); sun.data.energy = 2.6; sun.data.angle = .2
bpy.ops.mesh.primitive_cube_add(size=1); CUBE = bpy.context.active_object.data; bpy.data.objects.remove(bpy.context.active_object); CUBE.materials.append(None)
TMP, MT, PR = [], {}, {}
def mat(c, em=0):
    if (c, em) not in MT:
        m = bpy.data.materials.new("m"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; q = (*[(v / 255) ** 2.2 for v in c], 1); b.inputs["Base Color"].default_value = q; b.inputs["Roughness"].default_value = .7
        if em: b.inputs["Emission Color"].default_value = q; b.inputs["Emission Strength"].default_value = em
        MT[(c, em)] = m
    return MT[(c, em)]
def box(M, s, c, em=0): o = bpy.data.objects.new("b", CUBE); sc.collection.objects.link(o); o.matrix_world = M @ Matrix.Diagonal((*s, 1)); o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = mat(c, em); TMP.append(o)
def prop(n, M, tint=None):
    if n not in PR:
        d = root / "library/props" / n; g = next(d.glob("*.glb")); js = json.load(open(next(d.glob("*.json")))); js = js.get("meshes", js); old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=str(g)); PR[n] = []
        for o in set(bpy.data.objects) - old:
            if o.type == "MESH": me = o.data; me.transform(o.matrix_world); me.materials.clear(); me.materials.append(mat(tuple(js[o.name.split(".")[0]][1]))); PR[n].append(me)
            bpy.data.objects.remove(o)
    for me in PR[n]:
        o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); o.matrix_world = M; TMP.append(o)
        if tint: o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = mat(tint)
SKIN = (234, 190, 150)
def person(at, yaw, top, s=1.0, hair=(110, 74, 48), arms=(None, None), look=0, mood=0, legs=(60, 70, 100), nod=0, sit=False, legrot=(0, 0), bend=0):
    """arms = (left, right) directions in the person's own frame (x right, y forward, z up); returns the two arm ends in the world"""
    B = T(*at) @ R("Z", -yaw) @ Matrix.Scale(s, 4); ends = []
    for x, g in zip((-.5, .5), legrot): box(B @ (T(x, .5, 1.5) if sit else T(x, 0, 2) @ R("X", g) @ T(0, 0, -1)), (.98, 2, 1) if sit else (.98, 1, 2), legs)
    B = B @ T(0, 0, 2) @ R("X", -bend) @ T(0, 0, -2)
    box(B @ T(0, 0, 3), (2, 1, 2), top)
    for x, d in zip((-1.5, 1.5), arms):
        d = Vector(d or (0, 0, -1)).normalized(); Q = d.to_track_quat("-Z", "Y").to_matrix().to_4x4(); A = B @ T(x, 0, 3.5) @ Q; box(A @ T(0, 0, -.2), (1, 1, 1.4), top); box(A @ T(0, 0, -1.2), (.98, .98, .6), SKIN); ends.append((A @ T(0, 0, -1.5), A))
    N = B @ T(0, 0, 4.0) @ R("Z", -look) @ R("X", -nod); box(N @ T(0, 0, .6), (1.2, 1.2, 1.2), SKIN); box(N @ T(0, -.12, 1.12), (1.36, 1.3, .5), hair); box(N @ T(0, -.5, .7), (1.36, .5, 1.0), hair)
    for x in (-.27, .27): box(N @ T(x, .61, .66), (.17, .04, .3), (25, 22, 28)); box(N @ T(x, .62, .93) @ R("Y", (18 if x < 0 else -18) * -abs(mood)), (.3, .04, .07), (60, 40, 30))
    box(N @ T(0, .61, .25), (.3, .04, .07) if mood >= 0 else (.24, .04, .2), (120, 40, 40))
    if sum(hair) >= 440: [box(N @ T(x, .1, .62), (.16, .7, .62), (244, 244, 246)) for x in (-.68, .68)]; [box(N @ T(x, .66, .4) @ R("Y", 24 if x > 0 else -24), (.4, .12, .13), (150, 150, 156)) for x in (-.17, .17)]       # Mr. Finch: white side tufts and moustache, in every shot
    return ends
def shoot(name, at, aim, fov, roll=0):
    cam.location = at; d = Vector(aim) - Vector(at); cam.rotation_euler = (d.to_track_quat("-Z", "Y").to_matrix() @ Matrix.Rotation(math.radians(roll), 3, "Z")).to_euler(); cam.data.angle = math.radians(fov); sun.rotation_euler = (d.to_track_quat("-Z", "Y") @ Matrix.Rotation(math.radians(-38), 3, "X").to_quaternion()).to_euler()
    sc.render.filepath = str(out / f"{name}.png"); bpy.ops.render.render(write_still=True); print(f"[grey] {name} heading {math.degrees(math.atan2(d.x, d.y)) % 360:.0f} dist {d.length:.1f}")
    for o in TMP: bpy.data.objects.remove(o)
    TMP.clear()
BLUE, GREEN, GREY = (150, 190, 226), (92, 128, 96), (120, 122, 130)
def kitchen():
    BG.inputs[0].default_value = (.62, .55, .42, 1); BG.inputs[1].default_value = .75; Y = (240, 214, 140); box(T(0, 0, -.1), (22, 18, .2), (206, 178, 130)); box(T(0, 9, 6), (22, .4, 12), Y); box(T(0, -9, 6), (22, .4, 12), Y); box(T(-11, 0, 6), (.4, 18, 12), Y)
    box(T(11, 5.6, 6), (.4, 6.8, 12), Y); box(T(11, -5.6, 6), (.4, 6.8, 12), Y); box(T(11, 0, 10), (.4, 4.6, 4), Y); box(T(46, 0, 8), (.2, 90, 30), (255, 250, 226), 1.2); box(T(28, 0, -.1), (34, 60, .2), (214, 206, 170))       # street door at 90
    box(T(-10.7, 0, 6.2), (.2, 5, 4.4), (230, 246, 255), 1.2); prop("mint_fridge", T(3.5, 7.4, 0)); box(T(-3, 7.8, 1.7), (8, 2, 3.4), (150, 206, 190))
def table(): box(T(0, 0, 2.3), (3.4, 5, .25), (168, 116, 74)); [box(T(x, y, 1.1), (.3, .3, 2.2), (120, 80, 52)) for x in (-1.4, 1.4) for y in (-2.2, 2.2)]
napkin = lambda at, yaw, s: box(T(*at) @ R("Z", -yaw) @ Matrix.Scale(s, 4) @ T(0, .56, 3.55), (1.3, .08, .8), (250, 250, 246))
def boy(at, yaw, **k): napkin(at, yaw, .8); return person(at, yaw, BLUE, .8, **k)
TOP = 2.43
def s1():
    kitchen(); table(); boy((-2.7, 0, .7), 90, arms=((.2, .85, .42), None), mood=-1); prop("pie_cut", T(-.45, 1.05, TOP + .05) @ R("Z", 150)); prop("pie_tin", T(-.45, 1.05, TOP + .05), (186, 96, 60)); prop("pie_slice", T(-2.22, -.02, 3.66) @ R("Z", 156) @ Matrix.Scale(.85, 4)); shoot("s1", (2.05, -2.4, 4.7), (-2.05, .16, 3.95), 52, 12)
def s6():
    kitchen(); table(); boy((-3.0, 1.62, .7), 90); person((3.0, -.5, 0), 270, GREY, 1.08, hair=(150, 150, 150), arms=((.8, .5, -.35), (-.8, .5, -.35)), mood=1); box(T(1.4, -.5, 3.75) @ R("Y", -38), (1.15, 1.3, .3), (166, 136, 94)); box(T(.92, -.5, 3.3) @ R("Y", -38), (.4, .95, .1), (92, 70, 46))
    prop("pie_cut", T(-.35, -.6, TOP + .05) @ R("Z", -80)); prop("pie_tin", T(-.35, -.6, TOP + .05), (186, 96, 60)); shoot("s6", (-7.2, -.35, 5.4), (0, -.35, 3.6), 44)
def s11():
    kitchen(); table(); boy((-2.9, 0, .7), 296, mood=1, nod=6); person((15.5, -2.4, 0), 75, GREY, 1.08, hair=(150, 150, 150), arms=((-.7, .3, .5), (.7, .3, .5)))
    P = [Vector(q) for q in ((-.9, 1.0, 5.35), (-1.3, .95, 5.05), (-1.7, .95, 5.1), (-2.1, .85, 4.75), (-2.75, .35, 4.45))]
    for a, b in zip(P, P[1:]): d = b - a; box(Matrix.Translation((a + b) / 2) @ d.to_track_quat("X", "Z").to_matrix().to_4x4(), (d.length + .04, .07, .07), (220, 20, 30), 1)
    shoot("s11", (-8.74, 2.85, 4.7), (-3.55, 1.0, 4.35), 49)
def s13():
    kitchen(); table(); boy((-2.7, 0, .7), 90, arms=(None, (-.5, .85, .12)), mood=0); prop("pie_whole", T(-1.74, -.42, 4.03) @ Matrix.Scale(.22, 4)); prop("pie_tin", T(-.75, .55, TOP + .03) @ Matrix.Diagonal((1.0, 1.0, .35, 1)), (206, 200, 186)); shoot("s13", (.5, 4.3, 5.9), (-2.12, .0, 3.6), 48)
def s21():
    BG.inputs[0].default_value = (.5, .52, .55, 1); BG.inputs[1].default_value = .8; box(T(0, 0, -.1), (120, 120, .2), (112, 128, 96)); r, f, z = Vector((.5, .866, 0)), Vector((.866, -.5, 0)), Vector((0, 0, 1)); box(T(*(f * -24)) @ R("Z", -30), (.4, 80, 7), (134, 120, 104))
    boy(tuple(r * -2.45 + f * .6), 120, mood=1); box(T(*(r * .9 - f * .2 + z * .55)) @ R("Z", -30), (3.4, 2.0, 1.1), (150, 146, 140)); E = person(tuple(r * .9 + z * 1.1), 120, GREEN, 1.0, arms=(None, (.32, .55, -.72)), look=-58, hair=(84, 58, 40))
    prop("gold_watch", E[1][1] @ T(0, 0, -1.12) @ R("Z", 180)); shoot("s21", tuple(f * 9 + z * 5.1), tuple(r * -.68 + z * 3.9), 65)
def s35():
    kitchen(); table(); boy((0, -3.0, .7), 0, arms=(None, (-.35, .9, -.5)), mood=-1); person((-1.05, 3.9, 0), 180, GREEN, 1.0, hair=(84, 58, 40), arms=((.1, .85, -.5), None)); prop("pie_cut", T(.15, -.7, TOP + .05) @ R("Z", 80)); prop("pie_tin", T(.15, -.7, TOP + .05))
    a, b = Vector((.0, 2.35, 3.2)), Vector((.3, -.3, 3.3)); q = (a - b).to_track_quat("Y", "Z").to_matrix().to_4x4(); prop("big_fork", Matrix.Translation(b) @ q @ Matrix.Scale(1.35, 4) @ T(0, 1.08, 0)); shoot("s35", (1.0, 8.7, 6.4), (-.12, -2.0, 2.75), 37)
def thread(P, w=.07):
    P = [Vector(q) for q in P]
    for a, b in zip(P, P[1:]): d = b - a; box(Matrix.Translation((a + b) / 2) @ d.to_track_quat("X", "Z").to_matrix().to_4x4(), (d.length + .04, w, w), (220, 20, 30), 1)
def s10():      # snapped: a stub at his temple, the cut end hanging free beside his cheek
    kitchen(); person((5.5, -1.6, 0), 240, GREY, 1.08, hair=(150, 150, 150)); h, r = Vector((5.5, -1.6, 0)), Vector((.5, -.866, 0)); q = lambda a, z, n=.75: h + r * a + Vector((-.866, -.5, 0)) * n + Vector((0, 0, z))
    thread([q(.5, 5.35), q(.78, 5.42), q(.9, 5.3)], .09); thread([q(1.0, 4.72), q(1.12, 4.95), q(1.05, 5.2), q(1.22, 5.5), q(1.15, 5.8), q(1.4, 6.2), q(1.7, 6.5)], .09); shoot("s10", (.6, -4.4, 5.1), tuple(h + r * .28 + Vector((0, 0, 5.05))), 46)
def s12():
    kitchen(); table(); boy((-2.9, 0, .7), 85)
    for i, (x, y) in enumerate(((3.4, .2), (6.2, -.3), (9.0, .1), (12.2, -.2), (15.4, .4), (18.8, 1.2), (22.4, 2.4), (26, 4))): person((x, y, 0), 270, ((206, 170, 90), (176, 150, 190), (190, 120, 90), (110, 140, 160))[i % 4], 1.0 if i % 3 else .92, arms=((.35, .9, -.1), (-.35, .9, -.1)), mood=1); prop("pie_whole", T(x - 1.75, y, 3.6) @ Matrix.Scale(.75, 4))
    shoot("s12", (-10.2, -4.0, 8.2), (2.0, .6, 3.6), 60)
def s20():
    BG.inputs[0].default_value = (.5, .52, .55, 1); BG.inputs[1].default_value = .8; box(T(0, 0, -.1), (120, 120, .2), (112, 128, 96)); box(T(3.8, -4, 5), (16, 5, 10), (196, 186, 168)); box(T(1.3, -1.45, 3.7), (2.6, .1, 6), (104, 78, 60)); box(T(.8, 0, .35), (3.2, 3, .7), (150, 146, 140)); box(T(0, -30, 2.5), (90, .4, 5), (134, 120, 104)); box(T(-6, -16, 3), (.8, .8, 6), (92, 70, 54))
    box(T(-3.0, -1.44, 1.0), (1.15, .1, 1.7), (244, 240, 228)); box(T(-3.0, -1.38, .95), (.85, .1, 1.35), (84, 64, 50)); [box(T(-3.5 + .22 * i, -1.1 + .13 * (i % 3), .06) @ R("Z", 40 * i), (.5, .36, .07), (190, 112, 50)) for i in range(6)]
    B = T(.7, .2, -.1) @ R("Z", -15) @ Matrix.Scale(.8, 4); lead = [(-.95, 1.0, 2.5), (-.72, 1.25, 2.3), (-.3, 1.42, 2.1), (.3, 1.42, 2.1), (.72, 1.25, 2.3), (.95, 1.0, 2.5), (.8, 1.5, 2.2), (.78, 1.64, 1.9), (.78, 1.64, .75)]; loop = [(-.7 + .4 * math.sin(a), 1.6, 1.42 + .55 * math.cos(a)) for a in [i / 12 * math.tau for i in range(13)]]; loop = [(-.95, 1.0, 2.5), (-.72, 1.5, 2.1)] + loop
    for P in (lead, loop):
        for a, b in zip(P, P[1:]): a, b = B @ Vector(a), B @ Vector(b); d = b - a; box(Matrix.Translation((a + b) / 2) @ d.to_track_quat("X", "Z").to_matrix().to_4x4(), (d.length + .05, .16, .16), (206, 138, 70))
    box(B @ T(.78, 1.64, .55), (.26, .14, .4), (226, 230, 236)); box(B @ T(.78, 1.72, .5), (.1, .06, .2), (90, 94, 102))
    held = boy((.7, .2, -.1), 15, mood=1, sit=True, arms=((.62, .9, -1.45), (-.62, .9, -1.45))); [box(A @ T(0, 0, -1.28), (1.07, 1.07, .2), (206, 138, 70)) for _, A in held]; d, r = Vector((-.342, -.94, 0)), Vector((-.94, .342, 0)); C = Vector((6.2, 12.6, 4.3)); L = C + d * 5.2 - r * .95; Q = R("Z", -176); prop("oms_car", T(0, 0, 0)); lamp = [v.co for me in PR["oms_car"] for v in me.vertices if me.name.split(".")[0] == "body__lamp" and v.co.y < -6 and v.co.x > 0]
    for o in TMP[-len(PR["oms_car"]):]: bpy.data.objects.remove(o)
    del TMP[-len(PR["oms_car"]):]; lo, hi = [Vector([g(v[i] for v in lamp) for i in range(3)]) for g in (min, max)]; c = (lo + hi) / 2; print("lamp", lo, hi); M = T(L.x, L.y, 0) @ Q @ T(-c.x, -c.y, 0); prop("oms_car", M); w, h = hi.x - lo.x, hi.z - lo.z
    for x, y, a, l in ((0, 0, 35, .9), (.1, .02, -40, .8), (-.12, 0, 80, .7), (.22, -.05, 8, .45)): box(M @ T(c.x + x * w, lo.y - .03, c.z + y * h) @ R("Y", a), (l * h, .03, .045), (24, 26, 30))
    shoot("s20", tuple(C), tuple(C + d * 10 + r * .6 + Vector((0, 0, -2.1))), 56)
for f in (s1, s6, s10, s11, s12, s13, s20, s21, s35):
    if not want or f.__name__ in want: f()

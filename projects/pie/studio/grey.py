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
def prop(n, M):
    if n not in PR:
        d = root / "library/props" / n; g = next(d.glob("*.glb")); js = json.load(open(next(d.glob("*.json")))); js = js.get("meshes", js); old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=str(g)); PR[n] = []
        for o in set(bpy.data.objects) - old:
            if o.type == "MESH": me = o.data; me.transform(o.matrix_world); me.materials.clear(); me.materials.append(mat(tuple(js[o.name.split(".")[0]][1]))); PR[n].append(me)
            bpy.data.objects.remove(o)
    for me in PR[n]: o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); o.matrix_world = M; TMP.append(o)
SKIN = (234, 190, 150)
def person(at, yaw, top, s=1.0, hair=(110, 74, 48), arms=(None, None), look=0, mood=0, legs=(60, 70, 100), nod=0):
    """arms = (left, right) directions in the person's own frame (x right, y forward, z up); returns the two arm ends in the world"""
    B = T(*at) @ R("Z", -yaw) @ Matrix.Scale(s, 4); ends = []
    for x in (-.5, .5): box(B @ T(x, 0, 1), (.98, 1, 2), legs)
    box(B @ T(0, 0, 3), (2, 1, 2), top)
    for x, d in zip((-1.5, 1.5), arms):
        d = Vector(d or (0, 0, -1)).normalized(); Q = d.to_track_quat("-Z", "Y").to_matrix().to_4x4(); A = B @ T(x, 0, 3.5) @ Q; box(A @ T(0, 0, -.2), (1, 1, 1.4), top); box(A @ T(0, 0, -1.2), (.98, .98, .6), SKIN); ends.append((A @ T(0, 0, -1.5), A))
    N = B @ T(0, 0, 4.0) @ R("Z", -look) @ R("X", -nod); box(N @ T(0, 0, .6), (1.2, 1.2, 1.2), SKIN); box(N @ T(0, -.12, 1.12), (1.36, 1.3, .5), hair); box(N @ T(0, -.5, .7), (1.36, .5, 1.0), hair)
    for x in (-.27, .27): box(N @ T(x, .61, .66), (.17, .04, .3), (25, 22, 28)); box(N @ T(x, .62, .93) @ R("Y", (18 if x < 0 else -18) * -abs(mood)), (.3, .04, .07), (60, 40, 30))
    box(N @ T(0, .61, .25), (.3, .04, .07) if mood >= 0 else (.24, .04, .2), (120, 40, 40)); return ends
def shoot(name, at, aim, fov):
    cam.location = at; d = Vector(aim) - Vector(at); cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); cam.data.angle = math.radians(fov); sun.rotation_euler = (d.to_track_quat("-Z", "Y") @ Matrix.Rotation(math.radians(-38), 3, "X").to_quaternion()).to_euler()
    sc.render.filepath = str(out / f"{name}.png"); bpy.ops.render.render(write_still=True); print(f"[grey] {name} heading {math.degrees(math.atan2(d.x, d.y)) % 360:.0f} dist {d.length:.1f}")
    for o in TMP: bpy.data.objects.remove(o)
    TMP.clear()
BLUE, GREEN, GREY = (150, 190, 226), (92, 128, 96), (120, 122, 130)
def kitchen():
    BG.inputs[0].default_value = (.62, .55, .42, 1); BG.inputs[1].default_value = .75; Y = (240, 214, 140); box(T(0, 0, -.1), (22, 18, .2), (206, 178, 130)); box(T(0, 9, 6), (22, .4, 12), Y); box(T(0, -9, 6), (22, .4, 12), Y); box(T(-11, 0, 6), (.4, 18, 12), Y)
    box(T(11, 5.6, 6), (.4, 6.8, 12), Y); box(T(11, -5.6, 6), (.4, 6.8, 12), Y); box(T(11, 0, 10), (.4, 4.6, 4), Y); box(T(17, 0, 4), (.2, 14, 12), (255, 250, 226), 1.2)       # street door at 90
    box(T(-10.7, 0, 6.2), (.2, 5, 4.4), (230, 246, 255), 1.2); box(T(3.5, 7.6, 4.2), (3.4, 2.6, 8.4), (150, 206, 190)); box(T(-3, 7.8, 1.7), (8, 2, 3.4), (150, 206, 190))
def table(): box(T(0, 0, 2.3), (3.4, 5, .25), (168, 116, 74)); [box(T(x, y, 1.1), (.3, .3, 2.2), (120, 80, 52)) for x in (-1.4, 1.4) for y in (-2.2, 2.2)]
napkin = lambda at, yaw, s: box(T(*at) @ R("Z", -yaw) @ Matrix.Scale(s, 4) @ T(0, .56, 3.55), (1.3, .08, .8), (250, 250, 246))
def boy(at, yaw, **k): napkin(at, yaw, .8); return person(at, yaw, BLUE, .8, **k)
TOP = 2.43
def s1():
    kitchen(); table(); e = boy((-2.7, 0, .7), 90, arms=(None, (-.62, .72, .52)), mood=-1); box(T(-2.7, 0, .35), (1.8, 1.8, .7), (120, 80, 52))
    prop("pie_cut", T(-.3, .9, TOP + .05)); prop("pie_slice", T(-1.72, .0, 3.92) @ R("Z", 90) @ R("X", 6)); shoot("s1", (1.15, -2.0, 4.6), (-2.3, 0, 4.15), 40)
def s6():
    kitchen(); table(); boy((-3.0, 1.62, .7), 90); person((3.0, -.5, 0), 270, GREY, 1.08, hair=(150, 150, 150), arms=((.55, .8, .1), (-.55, .8, .1)), mood=1); prop("pie_cut", T(-.35, -.6, TOP + .05) @ R("Z", -80)); prop("pie_tin", T(-.35, -.6, TOP + .05)); shoot("s6", (-7.2, -.35, 5.4), (0, -.35, 3.6), 44)
def s11():
    kitchen(); table(); boy((-2.9, 0, .7), 292, mood=1, nod=6); person((10.3, -1.4, .4), 75, GREY, 1.08, hair=(150, 150, 150), arms=((-.7, .3, .5), (.7, .3, .5)))
    P = [Vector(q) for q in ((10.0, -1.2, 5.6), (5, -.6, 5.5), (1, .1, 5.0), (-1.4, .5, 4.6), (-2.62, .56, 4.42))]
    for a, b in zip(P, P[1:]): d = b - a; w = .1 if b.x > 0 else .06; box(Matrix.Translation((a + b) / 2) @ d.to_track_quat("X", "Z").to_matrix().to_4x4(), (d.length + .03, w, w), (220, 20, 30), 1)
    shoot("s11", (-7.84, 2.41, 4.7), (-3.13, .74, 4.3), 44)
def s13():
    kitchen(); table(); boy((-2.7, 0, .7), 90, arms=(None, (-.62, .75, .40)), mood=0); prop("pie_whole", T(-1.72, -.28, 4.0) @ Matrix.Scale(.21, 4)); box(T(-.75, .1, TOP), (2.3, 2.6, .1), (246, 246, 240)); shoot("s13", (1.0, 2.35, 4.7), (-2.1, .02, 3.85), 40)
def s21():
    BG.inputs[0].default_value = (.5, .52, .55, 1); BG.inputs[1].default_value = .8; box(T(0, 0, -.1), (120, 120, .2), (112, 128, 96)); r, f, z = Vector((.5, .866, 0)), Vector((.866, -.5, 0)), Vector((0, 0, 1)); box(T(*(f * -24)) @ R("Z", -30), (.4, 80, 7), (134, 120, 104))
    boy(tuple(r * -1.2 + f * .7), 120, mood=1); box(T(*(r * 1.4 - f * .3 + z * .35)) @ R("Z", -30), (2.4, 2.0, .7), (150, 146, 140)); E = person(tuple(r * 1.4 + z * .7), 120, GREEN, 1.0, arms=(None, (.1, .8, -.6)), look=-58, hair=(84, 58, 40)); A = E[1][1]
    box(A @ T(0, 0, -1.02), (1.12, 1.12, .3), (214, 162, 40)); box(A @ T(0, .58, -1.02), (.66, .1, .66), (250, 214, 90)); box(A @ T(0, -.58, -1.02), (.66, .1, .66), (250, 214, 90))
    prop("oms_car", T(*(f * -13 - r * 3.2)) @ R("Z", 60)); shoot("s21", tuple(f * 9 + z * 5.1), tuple(r * .36 + z * 3.9), 47)
def s35():
    kitchen(); table(); boy((0, -3.0, .7), 0, arms=((.35, .9, -.55), None), mood=-1); person((-1.45, 3.9, 0), 180, GREEN, 1.0, hair=(84, 58, 40)); prop("pie_cut", T(.15, .2, TOP + .05) @ R("Z", 165)); prop("pie_tin", T(.15, .2, TOP + .05)); prop("big_fork", T(1.0, 2.0, 3.75) @ R("Z", -14) @ R("X", 22) @ Matrix.Scale(1.5, 4)); shoot("s35", (.75, 6.4, 5.3), (.12, -2.0, 3.55), 36)
for f in (s1, s6, s11, s13, s21, s35):
    if not want or f.__name__ in want: f()

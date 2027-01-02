"""Pictures of the Asleep First props as they were EXPORTED (glb + json colours), from the lens side of their shot card, in Blender light that stands in for the set's. Not the Studio look.
  blender -b -P scripts/blender/props/asleep_look.py -- <scene> ...      -> out/asleep-first/props/<scene>.jpg"""
import bpy, sys, json, math, numpy as np; from pathlib import Path; from mathutils import Vector as V, Matrix
sys.path.insert(0, str(Path(__file__).parent)); ROOT = Path(__file__).resolve().parents[3]; LIB = ROOT / "library/props"; OUT = ROOT / "out/asleep-first/props"
T = Matrix.Translation; R = lambda a, d: Matrix.Rotation(math.radians(d), 4, a); S = lambda s: Matrix.Scale(s, 4); CLEAR = {"ice": .35, "icewater": .15}
lin = lambda c: [(x / 255) ** 2.2 for x in c]
MOOD = dict(night=dict(amb=(70, 58, 130), a=.55, key=(214, 255, 240), ke=1.0, rim=(150, 120, 255), ground=(52, 62, 84)), day=dict(amb=(190, 180, 160), a=.7, key=(255, 240, 205), ke=1.1, rim=(200, 214, 255), ground=(150, 132, 112)), room=dict(amb=(70, 84, 112), a=.6, key=(244, 255, 250), ke=1.1, rim=(150, 190, 220), ground=(84, 84, 98)), plain=dict(amb=(160, 160, 170), a=.7, key=(255, 250, 242), ke=1.0, rim=(220, 226, 255), ground=(120, 120, 128)))
def mat(name, rm, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*lin(rgb), 1); b.inputs["Roughness"].default_value = {"Metal": .32, "Fabric": .9, "Wood": .6}.get(rm, .45); b.inputs["Metallic"].default_value = .55 if rm == "Metal" else 0
    if rm == "Neon": b.inputs["Emission Color"].default_value = (*lin(rgb), 1); b.inputs["Emission Strength"].default_value = 1.6
    c = CLEAR.get(name.split("__")[-1].split(".")[0])
    if c: b.inputs["Alpha"].default_value = 1 - c; b.inputs["Roughness"].default_value = .15
    if c: m.surface_render_method = "BLENDED"
    return m
def load(n, M=Matrix(), tint=None):
    if not any((LIB / n).glob("*.*")): print("MISSING", n); return
    d = LIB / n; g = next(iter([*d.glob("*_rbx.glb"), *d.glob("*_parts.glb")]), None); before = set(bpy.data.objects)
    if g:
        bpy.ops.import_scene.gltf(filepath=str(g)); j = json.loads(g.with_suffix(".json").read_text()); j = j.get("meshes", j)
        for o in set(bpy.data.objects) - before:
            if o.type != "MESH": continue
            key = o.name.split(".")[0]; rm, rgb = j[key][:2]; o.data.materials.clear(); o.data.materials.append(mat(key, rm, (tint or {}).get(key, rgb))); o.matrix_world = M @ o.matrix_world
    else:
        z = np.load(next(d.glob("*_vc.npz"))); mt = bpy.data.materials.new("vc"); mt.use_nodes = True; b = mt.node_tree.nodes["Principled BSDF"]; a = mt.node_tree.nodes.new("ShaderNodeAttribute"); a.attribute_name = "Col"; mt.node_tree.links.new(a.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .6; bk = lambda q: np.stack([q[:, 0], -q[:, 2], q[:, 1]], 1)
        for f in [q for q in z if q.endswith("_f")]:
            m = f[:-2]; v, n_, c = bk(z[m + "_v"]), bk(z[m + "_n"]), z[m + "_c"] / 255; me = bpy.data.meshes.new(m); me.from_pydata(v.tolist(), [], z[f].astype(int).tolist()); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[c ** 2.2, np.ones(len(c))].astype("f4").ravel()); me.shade_smooth(); me.normals_split_custom_set_from_vertices(n_.tolist()); me.materials.append(mt); o = bpy.data.objects.new(m, me); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
def man(M=Matrix(), k=1, sit=False, c=(150, 150, 160)):
    """a grey R6 figure, for size only"""
    L = [((2, 1, 2), (0, 0, 3)), ((1.2, 1.2, 1.2), (0, 0, 4.6)), ((1, 1, 2), (1.5, 0, 3)), ((1, 1, 2), (-1.5, 0, 3))] + [((1, 2, 1) if sit else (1, 1, 2), (s * .5, -1 if sit else 0, 2.5 if sit else 1)) for s in (-1, 1)]
    for s, p in L: bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.matrix_world = M @ S(k) @ T(p) @ Matrix.Diagonal((*s, 1)); o.data.materials.append(mat("man", "SmoothPlastic", c)); o.modifiers.new("b", "BEVEL").width = .03
def shot(name, put, at, dist, yaw=0, pitch=10, mood="plain", size=(720, 900), fov=38, key=(-.7, -.8, .9)):
    """yaw: the lens stands that many degrees to the right of the front (-Y)"""
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; q = MOOD[mood]; put(); A = V(at); D = dist; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (*lin(q["amb"]), 1); w.node_tree.nodes["Background"].inputs[1].default_value = q["a"]
    def area(d, e, s, col): l = bpy.data.lights.new("l", "AREA"); l.energy = e * D * D * 14; l.size = s * D; l.color = lin(col); o = bpy.data.objects.new("l", l); o.location = A + V(d) * D; o.rotation_euler = (-V(d)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(o)
    y, p = math.radians(yaw), math.radians(pitch); rot = R("Z", yaw).to_3x3(); area(rot @ V(key), q["ke"], .25, q["key"]); area(rot @ V((.5, .9, .7)), .9, .3, q["rim"]); area(rot @ V((.9, -.5, .25)), .16, .5, q["key"])
    bpy.ops.mesh.primitive_plane_add(size=300); g = bpy.context.object; g.data.materials.append(mat("g", "Fabric", q["ground"]))
    cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.location = A + D * V((math.sin(y) * math.cos(p), -math.cos(y) * math.cos(p), math.sin(p))); cam.location.z = max(.15, cam.location.z); cam.rotation_euler = (A - cam.location).to_track_quat("-Z", "Y").to_euler(); cam.data.sensor_fit = "VERTICAL"; cam.data.angle = math.radians(fov)
    sc.render.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 32; sc.eevee.use_raytracing = True; sc.eevee.use_shadows = True; sc.render.resolution_x, sc.render.resolution_y = size; sc.view_settings.view_transform = "Standard"; sc.render.threads_mode = "FIXED"; sc.render.threads = 5
    OUT.mkdir(parents=True, exist_ok=True); sc.render.filepath = str(OUT / f"{name}.jpg"); sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92; bpy.ops.render.render(write_still=True); print("[look]", name, flush=True)
SC = {}
def scene(**k): return lambda f: SC.__setitem__(f.__name__, (f, k)) or f
@scene(at=(0, 0, 1.6), dist=10.5, yaw=35, pitch=12, mood="night")
def s6_tub(): load("af_tub"); load("af_ice"); load("af_ice_spill")
@scene(at=(0, 0, 1.3), dist=8.5, yaw=10, pitch=32, mood="plain")
def tub_plain(): load("af_tub"); load("af_ice"); load("af_ice_spill")
@scene(at=(1.6, 1, 3.3), dist=19, yaw=-40, pitch=18, mood="night", size=(900, 900))
def s8_drums(): K = R("Z", -28); load("af_drumkit", K); M = K @ T((0, 4.0, 0)); load("af_throne", M); load("af_stick", K @ T((-1.15, 3.2, 6.6)) @ R("X", 60)); load("af_stick", K @ T((1.15, 3.2, 6.3)) @ R("X", 75)); load("af_lawn_lamp", T((-5.6, 1.5, 0)) @ R("Z", 60)); N = T((7.6, .8, 0)); load("af_tub", N); load("af_ice", N); man(M @ T((0, 0, 3.35)), .75, True)
@scene(at=(0, 0, 4), dist=15, yaw=-18, pitch=8, mood="plain", size=(900, 800))
def drums_plain(): load("af_drumkit")
@scene(at=(0, -.2, 1.2), dist=6.2, yaw=52, pitch=8, mood="room", size=(900, 760))
def s11_dog(): load("af_dog")
@scene(at=(0, -1.2, 1.45), dist=4.6, yaw=12, pitch=4, mood="plain", size=(760, 760), fov=30)
def dog_face(): load("af_dog")
@scene(at=(0, 0, 3.4), dist=7.5, yaw=14, pitch=0, mood="room", size=(540, 720))
def badge_on(): man(); load("af_badge", T((0, -.6, 3.1)))
@scene(at=(0, 0, 1), dist=4, yaw=-16, pitch=6, mood="plain", size=(900, 760))
def badge_close(): load("af_badge", T((0, 0, 1)))

def wall(y=0, c=(30, 32, 40)): bpy.ops.mesh.primitive_plane_add(size=40, location=(0, y, 0), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(mat("w", "SmoothPlastic", c))
def table_top(z, c=(214, 192, 160)): bpy.ops.mesh.primitive_cylinder_add(radius=3, depth=.1, location=(0, 0, z - .05), vertices=64); bpy.context.object.data.materials.append(mat("t", "SmoothPlastic", c))
@scene(at=(.6, 0, 3.0), dist=10, yaw=-30, pitch=-10, mood="night", size=(900, 900))
def s1_street(): load("af_mailbox", T((-1.6, -2.5, 0)) @ R("Z", 15)); D = T((1.4, 2, 0)) @ R("Z", -10); load("af_deckchair", D); load("af_trash_can", T((4.6, 3.5, 0))); load("af_cup", T((2.9, .4, 2.0)))
@scene(at=(0, 0, 3.3), dist=6.5, yaw=-35, pitch=8, size=(900, 900))
def mailbox_plain(): load("af_mailbox")
@scene(at=(0, .1, 2.0), dist=8.5, yaw=35, pitch=12, size=(900, 900))
def deckchair_plain(): load("af_deckchair")
@scene(at=(0, 0, 1.6), dist=7.5, yaw=25, pitch=20, size=(900, 900), mood="night")
def s3_can(): load("af_trash_can"); wall(1.4, (96, 82, 130)); load("af_porch_light", T((1.9, 1.38, 2.9)))
@scene(at=(0, 0, .6), dist=5.2, yaw=30, pitch=22, size=(1000, 700), mood="night")
def s6_small(): load("af_slipper", T((-1.15, 0, 0)) @ R("Z", 14)); load("af_slipper", T((-.2, .1, 0)) @ R("Z", -12)); load("af_alarm_clock", T((1.0, .2, 0))); load("af_ice_cube", T((.55, -.9, .24))); load("af_drip", T((1.95, 0, .9)))
@scene(at=(0, 0, .5), dist=3.6, yaw=-12, pitch=34, size=(1000, 640))
def mugs(): load("af_star_mug", T((-.7, 0, 0)) @ R("Z", 12)); load("af_cup", T((.7, 0, 0)) @ R("Z", 20))
@scene(at=(0, -.4, 2.5), dist=14, yaw=40, pitch=3, mood="room", size=(1000, 800))
def s2_sofa(): load("af_sofa"); load("af_lap_blanket"); load("af_telly", T((-3.5, -7.5, 0)) @ R("Z", 155)); man(T((0, .35, .05)), 1, True); [man(T((q * 2.02, .0, .82)), .62, True, (170, 160, 150)) for q in (-1, 1)]
@scene(at=(0, 0, 3.15), dist=7.6, yaw=-8, pitch=7, mood="day", size=(1000, 760))
def s4_table(): load("af_table"); load("af_toaster", T((.1, .35, 2.7)) @ R("Z", 8)); load("af_cereal_box", T((-1.15, .2, 2.7)) @ R("Z", 18)); load("af_bowl", T((.35, -1.0, 2.7))); load("af_chair", T((3.0, 1.0, 0)) @ R("Z", -70)); load("af_cup", T((1.35, -.35, 2.7)))
@scene(at=(0, 0, 1.25), dist=6, yaw=20, pitch=10, mood="day", size=(900, 860))
def s9_bag(): load("af_nurse_bag"); load("af_keys", T((1.9, -.3, 1.7)) @ S(1.3)); load("af_fob_watch", T((-1.75, -.3, 1.7)) @ S(1.4)); load("af_hooks", T((0, 1.6, 3.0)))
@scene(at=(0, .5, 2.6), dist=17, yaw=10, pitch=8, mood="room", size=(1100, 850))
def s11_living(): load("af_rug"); load("af_lamp", T((0, 4.5, 0))); load("af_dog_bed", T((4.8, 2.6, 0)) @ R("Z", -25)); F = T((-5.6, 3.6, 0)) @ R("Z", 20); load("af_fort", F); load("af_fort_blanket", F); load("af_dog", T((1.1, 1, 0)) @ R("Z", 20)); load("af_bowl", T((-3.1, -.6, .1)))
@scene(at=(0, 0, 1.9), dist=12, yaw=-28, pitch=12, size=(1000, 800))
def fort_plain(): load("af_fort"); load("af_fort_blanket")
@scene(at=(0, 0, .5), dist=7, yaw=20, pitch=28, size=(1000, 700))
def dogbed_plain(): load("af_dog_bed")
@scene(at=(0, 0, 3.6), dist=10.5, yaw=30, pitch=0, mood="room", size=(900, 900))
def s12_wall(): wall(); load("af_chalk_max", T((-.6, -.01, 6.0))); [load("af_tally_" + "abcd"[(i * 3 + j) % 4], T((-3 + i * 1.15, -.01, 4.3 - j * 1.3))) for i in range(6) for j in range(2)]; load("af_tally_four", T((3.9, -.01, 4.3))); load("af_stroke", T((3.9, -.01, 3.0))); load("af_chalk_ledge", T((.3, 0, 1.6))); load("af_chalk", T((3.6, -.25, 3.5)) @ R("Y", 50) @ S(1.4))
@scene(at=(0, 0, 3.6), dist=8.5, yaw=-15, pitch=0, mood="room", size=(900, 900))
def s14_zero(): wall(); load("af_chalk_gus", T((0, -.01, 5.6))); load("af_chalk_zero", T((.2, -.01, 2.9)))
@scene(at=(0, 0, 1), dist=4.2, yaw=10, pitch=-6, size=(900, 760))
def badge_open(): load("af_badge", T((0, 0, 1))); [setattr(o, "matrix_world", T((0, 0, 1)) @ T((0, -.03, .67)) @ R("X", -70) @ T((0, .03, -.67)) @ T((0, 0, -1)) @ o.matrix_world) for o in bpy.data.objects if o.name.startswith("flap")]

@scene(at=(0, 0, 2.6), dist=12, yaw=-20, pitch=5, mood="room", size=(900, 760))
def s2_telly(): load("af_telly", T((-1.6, 0, 0))); load("af_porch_light", T((2.6, 0, 3.4)) @ S(1.6)); load("af_lamp", T((4.6, 1, 0)))

@scene(at=(0, 0, 4.2), dist=7, yaw=65, pitch=0, mood="room", size=(720, 900))
def s13_steep(): wall(); load("af_chalk_max", T((0, -.01, 6.6))); [load("af_tally_" + "abcd"[(i * 3 + j) % 4], T((-5 + i * 1.15, -.01, 5.0 - j * 1.25))) for i in range(10) for j in range(4)]
@scene(at=(0, 0, 1.7), dist=13, yaw=0, pitch=2, mood="room", size=(900, 900))
def s11_floor(): load("af_rug"); load("af_lamp", T((0, 3.5, 0))); load("af_dog_bed", T((5.2, 4, 0)) @ R("Z", -25)); F = T((-5, 6, 0)) @ R("Z", 15); load("af_fort", F); load("af_fort_blanket", F); load("af_dog", T((0, 1.6, 0))); man(T((-2.6, 0, -1.4)) @ R("Z", 90), .9, True); man(T((2.6, 0, -.8)) @ R("Z", -90), .55, True)

@scene(at=(0, -.1, 1.1), dist=5.4, yaw=0, pitch=6, size=(760, 900), fov=30)
def cat_front(): load("af_cat")
@scene(at=(0, .05, 1.1), dist=5.6, yaw=90, pitch=4, size=(1000, 860), fov=30)
def cat_side(): load("af_cat")
@scene(at=(0, .05, 1.0), dist=6, yaw=-35, pitch=32, mood="night", size=(900, 900), fov=30)
def cat_s8(): load("af_cat")
@scene(at=(0, -1.1, 1.5), dist=3.2, yaw=-18, pitch=12, size=(900, 800), fov=26)
def cat_face(): load("af_cat")

@scene(at=(12, 1.3, 4.9), dist=15.77, yaw=232, pitch=18, mood="night", size=(540, 960), fov=62)
def cat_lens0(): load("af_cat", T((10.4, 4.0, 0)) @ R("Z", 200))                 # s8's own lens, first and last frame, the cat where PROPS.md puts it
@scene(at=(12, .6, 5.2), dist=20.9, yaw=232, pitch=18, mood="night", size=(540, 960), fov=62)
def cat_lens1(): load("af_cat", T((9.4, 6.3, 0)) @ R("Z", 200))

def dogsit(M=Matrix(), pitch=45, hip=.50, nod=0, tail=0, jaw=0):
    """the dog sitting: body tipped up on its hips, front legs upright, thighs forward and feet flat. Same joints and order as the pose in Studio"""
    load("af_dog"); J = {k: V((x, -z, y)) for k, (x, y, z) in json.loads((LIB / "af_dog/joints.json").read_text()).items()}; turn = lambda j, a, d=0: T(J[j]) @ R("Z", d) @ R("X", a) @ T(-J[j])
    B = T((0, 0, hip - J["hips"].z)) @ turn("hips", -pitch); H = B @ turn("head", pitch + nod); P = {"body": B, "head": H, "earL": H, "earR": H, "jaw": H @ turn("jaw", jaw), "hips": B, "tail": B @ turn("tail", 18, tail)}; P["tip"] = P["tail"] @ turn("tip", 10)
    for s in "LR": F = B @ turn("legF" + s, pitch); P["legF" + s] = P["pawF" + s] = F; h = B @ turn("legB" + s, pitch - 62); P["legB" + s] = h; P["pawB" + s] = h @ turn("pawB" + s, 62)
    for o in bpy.data.objects:
        k = o.name.rsplit("_", 1)[0]
        if k in P: o.matrix_world = M @ P[k] @ o.matrix_world
@scene(at=(0, -.2, 1.15), dist=6, yaw=0, pitch=4, mood="room", size=(760, 900))
def sit_front(): dogsit(); load("af_badge", T((0, -1.28, 1.0)) @ R("X", -8) @ S(.55))
@scene(at=(0, -.1, 1.1), dist=6, yaw=75, pitch=6, mood="plain", size=(900, 800))
def sit_side(): dogsit(tail=25); load("af_badge", T((0, -1.28, 1.0)) @ R("X", -8) @ S(.55))

def swing(name, j, axis, deg):    # opens one moving part of what was loaded last
    for o in bpy.data.objects:
        if o.name.startswith(name + "__") and not o.get("sw"): o.matrix_world = T(j) @ R(axis, deg) @ T(-V(j)) @ o.matrix_world; o["sw"] = 1
@scene(at=(0, 0, 3.7), dist=14, yaw=-28, pitch=3, mood="day", size=(1100, 900))
def lockers(): load("af_locker_b", T((0, 0, 0))); swing("door", (-.925, -1.3, 0), "Z", -105); load("af_locker_a", T((-1.94, 0, 0))); load("af_locker_c", T((1.94, 0, 0))); load("af_locker_a", T((3.88, 0, 0))); [o.__setitem__("sw", 1) for o in bpy.data.objects]; load("af_mop_bucket", T((-4.6, -1.6, 0)) @ R("Z", 30)); load("af_mop", T((-4.9, -1.2, 5.9)) @ R("X", -6)); man(T((1.6, -3.2, 0)) @ R("Z", 200), .85)
@scene(at=(0, 0, 2.0), dist=7.5, yaw=-35, pitch=14, size=(900, 900))
def bucket_near(): load("af_mop_bucket")
@scene(at=(0, 0, 4.6), dist=23, yaw=12, pitch=0, mood="day", size=(1100, 1000))
def school_end(): wall(.3, (214, 222, 228)); load("af_school_door"); load("af_banner", T((0, -4, 10.6))); load("af_notice_board", T((-7.4, .1, 5))); load("af_school_window", T((7.2, 0, 3))); load("af_radiator", T((7.2, .1, 0))); load("af_paper_plane", T((2.5, -6, 7)) @ R("Z", 60) @ R("X", 10)); man(T((-2, -3, 0)))
@scene(at=(0, 0, 4), dist=8.5, yaw=-10, pitch=2, size=(1100, 800))
def board_near(): load("af_notice_board", T((0, 0, 4)))
@scene(at=(0, -.2, 2.5), dist=14, yaw=-18, pitch=26, mood="day", size=(900, 1100))
def bath_all(): load("af_bath"); load("af_foam"); load("af_bath_taps", T((2.9, 2.4, 0)) @ R("Z", -90)); load("af_foam_slide", T((-2.2, -1.6, 2.86))); load("af_bath_rack", T((0, -2.3, 2.9))); load("af_rubber_duck", T((.9, -.5, 2.85)) @ R("Z", 25)); load("af_rubber_duck", T((-1.0, .4, 2.8)) @ R("Z", -40) @ S(.75)); man(T((0, 1.9, .1)), 1, True); load("af_foam_hat", T((0, 1.9, 5.2)))
@scene(at=(0, 0, .5), dist=4, yaw=-25, pitch=14, size=(900, 700))
def bath_small(): load("af_rubber_duck", T((-.8, 0, 0))); load("af_foam_hat", T((.5, 0, 0)))
@scene(at=(0, 5, 1.0), dist=19, yaw=-24, pitch=14, mood="day", size=(1100, 900))
def bridge(): [(load("af_bridge_rail", T((2.5, 5.9 * i, 0))), load("af_bridge_rail", T((-2.5, 5.9 * i, 0))), load("af_bridge_deck", T((0, 6 * i, 0)))) for i in range(-1, 3)]; load("af_reeds", T((6, 2, -3))); load("af_lake_rocks", T((-7, 3, -3.2))); load("af_mallard", T((5, -3, -3)) @ R("Z", 60)); man(T((0, 1, 0)))
@scene(at=(0, 0, 0), dist=9.0, yaw=-30, pitch=12, mood="day", size=(1200, 800))
def lake_near(): load("af_mallard", T((-2.4, -1, -.1)) @ R("Z", -40)); load("af_lake_rocks", T((1.6, 1.4, -.6))); load("af_reeds", T((-1.8, 4, -.8))); load("af_maple_leaf", T((.2, -2.4, .5)) @ R("X", 65))
@scene(at=(0, 0, 2.2), dist=5, yaw=-16, pitch=4, size=(900, 900), fov=34)
def badge_tuft(): load("af_badge", T((0, 0, 2))); load("af_wool_tuft", T((0, 0, 2)))
@scene(at=(0, 0, 2.2), dist=5, yaw=150, pitch=4, size=(900, 900), fov=34)
def badge_back(): load("af_badge", T((0, 0, 2))); load("af_wool_tuft", T((0, 0, 2)))
@scene(at=(0, 0, 3.6), dist=8, yaw=-30, pitch=4, size=(800, 1000))
def max_hood(): man(T((0, 0, 0)), 1, False, (232, 196, 160)); load("af_hood_up", T((0, 0, 4.6))); load("af_school_pack", T((0, 0, 3))); load("af_wool_tear", T((0, -.52, 3.2)))
@scene(at=(0, 0, 3.6), dist=8, yaw=150, pitch=8, size=(800, 1000))
def max_pack(): man(T((0, 0, 0)), 1, False, (232, 196, 160)); load("af_hood_up", T((0, 0, 4.6))); load("af_school_pack", T((0, 0, 3)))
@scene(at=(0, 0, .5), dist=6.6, yaw=10, pitch=24, size=(1000, 800), mood="room")
def bed_cord(): load("af_dog_bed_cord")

if __name__ == "__main__":
    for n in sys.argv[sys.argv.index("--") + 1:] or list(SC): f, k = SC[n]; shot(n, f, **k)

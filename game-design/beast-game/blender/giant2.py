# The real giant for the beast-train game (look: refs/beast-01-skull-walker-highway.jpg; move: refs/beast-video-01).
# An original creature: skull head with fangs, hunched ribby torso, 4 legs + 2 clawed arms, every limb wrapped in
# ropey tendon strands. Rigid parts (custom animation would block publishing), so Verse poses them.
# Run: blender.exe -b -P giant2.py -- <out_dir> [--fast]
# Writes SM_Beast_<Part>.fbx with baked textures (T_Beast_<Part>_C/_R/_N.png) and preview_night.png.
# Units: metres (UEFN: 1 m = 100 cm). X forward, Z up. Pivots (each part's origin):
#   Torso: body centre.  Head: neck base, reaches +X.
#   Thigh/UpperArm: hip/shoulder, reach +X to the knee/elbow.  Shin/Forearm: knee/elbow, hang -Z to the ground.
import bpy, bmesh, math, os, random, sys
from mathutils import Vector, Matrix, noise

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = ARGS[0] if ARGS else os.path.join(os.path.dirname(__file__), "out2")
FAST = "--fast" in ARGS
os.makedirs(OUT, exist_ok=True)
random.seed(7)

THIGH, SHIN = 3.2, 7.0          # leg: hip->knee, knee->foot
UPARM, FOREARM = 3.0, 5.6       # arm: shoulder->elbow, elbow->hand
NECK = 1.5                      # neck base -> skull centre
TEX = 512 if FAST else 2048
TORSO_PITCH = Matrix.Rotation(math.radians(-28), 3, "Y")   # chest raised: the hunched stance of the reference
# attach points in the torso's frame (after the pitch); also written to attach.json for the Verse walker
SOCKETS = {k: TORSO_PITCH @ Vector(v) for k, v in {
    "neck": (1.75, 0, 0.35),
    "arm_l": (0.9, 0.75, -0.05), "arm_r": (0.9, -0.75, -0.05),
    "leg_fl": (-0.6, 0.85, -0.1), "leg_fr": (-0.6, -0.85, -0.1),
    "leg_bl": (-1.5, 0.75, 0.0), "leg_br": (-1.5, -0.75, 0.0)}.items()}

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.samples = 8 if FAST else 32
try:
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for kind in ("OPTIX", "CUDA", "HIP"):
        try:
            prefs.compute_device_type = kind
            prefs.get_devices()
            if any(d.type == kind for d in prefs.devices):
                for d in prefs.devices:
                    d.use = d.type == kind
                sc.cycles.device = "GPU"
                print("BAKE_DEVICE", kind)
                break
        except Exception:
            pass
except Exception as e:
    print("BAKE_DEVICE CPU", e)

# ---------------------------------------------------------------- geometry helpers
def new_obj(name):
    me = bpy.data.meshes.new(name)
    o = bpy.data.objects.new(name, me)
    sc.collection.objects.link(o)
    return o

def bm_ellipsoid(bm, c, r, segs=24, rings=14, rot=None):
    res = bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=1.0)
    vs = res["verts"]
    bmesh.ops.scale(bm, vec=Vector(r), verts=vs)
    if rot is not None:
        bmesh.ops.rotate(bm, cent=Vector((0, 0, 0)), matrix=rot, verts=vs)
    bmesh.ops.translate(bm, vec=Vector(c), verts=vs)
    return vs

def bm_tube(bm, pts, radii, sides=10):
    """A tube through pts with per-point radius (a bone, tendon, fang...). Caps both ends."""
    rings = []
    for i, p in enumerate(pts):
        p = Vector(p)
        t = (Vector(pts[min(i + 1, len(pts) - 1)]) - Vector(pts[max(i - 1, 0)])).normalized()
        a = t.orthogonal().normalized()
        b = t.cross(a)
        ring = [bm.verts.new(p + radii[i] * (math.cos(k * 2 * math.pi / sides) * a + math.sin(k * 2 * math.pi / sides) * b))
                for k in range(sides)]
        rings.append(ring)
    for r0, r1 in zip(rings, rings[1:]):
        for k in range(sides):
            bm.faces.new((r0[k], r0[(k + 1) % sides], r1[(k + 1) % sides], r1[k]))
    for ring, flip in ((rings[0], True), (rings[-1], False)):
        c = bm.verts.new(sum((v.co for v in ring), Vector()) / sides)
        for k in range(sides):
            f = (ring[k], ring[(k + 1) % sides], c)
            bm.faces.new(f[::-1] if flip else f)

def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)

def limb(bm, a, b, r0, r1, strands=11, knob=None, seed=0):
    """Bony core from a to b plus twisting ropey tendon strands (the stringy look of the reference)."""
    a, b = Vector(a), Vector(b)
    d = (b - a)
    axis = d.normalized()
    u = axis.orthogonal().normalized()
    v = axis.cross(u)
    n = 28
    core = [a + d * (i / (n - 1)) for i in range(n)]
    bm_tube(bm, core, [r0 + (r1 - r0) * (i / (n - 1)) for i in range(n)], 12)
    rnd = random.Random(seed)
    for s in range(strands):
        ang0 = s * 2 * math.pi / strands + rnd.uniform(-0.2, 0.2)
        twist = rnd.uniform(0.6, 1.6) * (1 if s % 2 else -1)
        th = r0 * rnd.uniform(0.14, 0.28)
        pts, rads = [], []
        for i in range(n):
            t = i / (n - 1)
            ang = ang0 + twist * t * math.pi
            rr = (r0 + (r1 - r0) * t) * (1.0 + 0.25 * math.sin(t * 9 + s) + 0.15 * noise.noise(Vector((s, t * 6, 0))))
            p = a + d * t + rr * (math.cos(ang) * u + math.sin(ang) * v)
            pts.append(p)
            rads.append(th * (0.6 + 0.6 * math.sin(math.pi * t)))
        bm_tube(bm, pts, rads, 6)
    if knob:
        bm_ellipsoid(bm, b, (knob, knob, knob), 16, 10)

def claw(bm, base, toward, n=4, length=0.9, spread=70, seed=1):
    """Long hooked claws/toes fanning out from base, pointing roughly along `toward` (flat)."""
    rnd = random.Random(seed)
    toward = Vector(toward).normalized()
    side = Vector((-toward.y, toward.x, 0))
    for k in range(n):
        ang = math.radians(-spread / 2 + spread * k / max(1, n - 1))
        dirv = (toward * math.cos(ang) + side * math.sin(ang)).normalized()
        L = length * rnd.uniform(0.85, 1.15)
        pts = [Vector(base) + dirv * L * t + Vector((0, 0, -0.25 * math.sin(math.pi * t * 0.9) - 0.05 * t)) for t in (0, .25, .5, .75, 1)]
        bm_tube(bm, pts, [0.09, 0.08, 0.06, 0.035, 0.004], 6)

def jitter(obj, amount, scale):
    """Organic lumpiness: push vertices along their normals by noise."""
    me = obj.data
    me.update()
    for vtx in me.vertices:
        n = noise.noise(vtx.co * scale)
        vtx.co += vtx.normal * n * amount

# ---------------------------------------------------------------- parts
def torso():
    o = new_obj("SM_Beast_Torso"); bm = bmesh.new()
    bm_ellipsoid(bm, (0, 0, 0), (1.75, 0.95, 0.8), 32, 18)                     # chest/belly
    bm_ellipsoid(bm, (-1.6, 0, 0.15), (0.9, 0.75, 0.62), 24, 14)               # haunch
    for i in range(9):                                                         # ribs that stand proud
        x = -1.0 + i * 0.32
        ry = 1.0 - abs(i - 4) * 0.04
        pts = [Vector((x, 0, 0.75))]
        for k in range(1, 9):
            a = k / 8 * math.pi * 0.95
            pts.append(Vector((x + 0.05 * math.sin(a), ry * math.sin(a), 0.78 * math.cos(a))))
        bm_tube(bm, pts, [0.07] * len(pts), 8)
        bm_tube(bm, [Vector((p.x, -p.y, p.z)) for p in pts], [0.07] * len(pts), 8)
    spine = [Vector((-2.4 + i * 0.25, 0, 0.82 + 0.12 * math.sin(i * 0.45))) for i in range(18)]
    for i, p in enumerate(spine):                                              # vertebra spikes
        bm_ellipsoid(bm, p, (0.13, 0.11, 0.1), 10, 6)
        if i % 2 == 0:
            bm_tube(bm, [p, p + Vector((-0.08, 0, 0.32))], [0.07, 0.005], 6)
    for s in range(14):                                                        # tendons draped over the back
        y = -0.8 + s * 0.12
        pts = [Vector((-2.2 + t * 4.0, y * (1 - 0.3 * math.sin(t * math.pi)), 0.55 + 0.25 * math.sin(t * math.pi))) for t in [i / 15 for i in range(16)]]
        bm_tube(bm, pts, [0.035 + 0.02 * math.sin(i) for i in range(16)], 6)
    for p in ((0.9, 0.75, -0.05), (0.9, -0.75, -0.05), (-0.6, 0.85, -0.1), (-0.6, -0.85, -0.1), (-1.5, 0.75, 0.0), (-1.5, -0.75, 0.0)):
        bm_ellipsoid(bm, p, (0.42, 0.38, 0.38), 14, 8)                          # joint sockets
    bmesh.ops.rotate(bm, cent=Vector((0, 0, 0)), matrix=TORSO_PITCH, verts=bm.verts)
    bm.to_mesh(o.data); bm.free()
    jitter(o, 0.035, 3.0)
    return o

def head():
    """Tall skull on a ropey neck (refs/beast-01): deep sockets, brow, cheekbones, jaw hanging open, long fangs.
    Pivot = neck base; the neck reaches forward and up."""
    o = new_obj("SM_Beast_Head"); bm = bmesh.new()
    top = Vector((NECK * 0.8, 0, NECK * 0.6))
    limb(bm, (0, 0, 0), top, 0.22, 0.17, strands=9, seed=11)
    c = top + Vector((0.3, 0, 0.55))
    bm_ellipsoid(bm, c, (0.62, 0.6, 0.78), 28, 18)                                         # tall cranium
    for y in (0.42, -0.42):
        bm_ellipsoid(bm, c + Vector((0.38, y, -0.28)), (0.26, 0.14, 0.15), 14, 8)          # cheekbones
        bm_tube(bm, [c + Vector((0.05, y, -0.4)), c + Vector((0.3, y * 0.95, -0.8)), c + Vector((0.45, y * 0.85, -1.15))],
                [0.09, 0.08, 0.07], 8)                                                     # jaw hinges, hanging open
    bm_tube(bm, [c + Vector((0.5 - 0.12 * abs(t), t * 0.5, 0.24 + 0.06 * (1 - abs(t)))) for t in [i / 6 - 1 for i in range(13)]],
            [0.09] * 13, 8)                                                                # brow ridge
    bm_ellipsoid(bm, c + Vector((0.4, 0, -0.42)), (0.33, 0.43, 0.22), 22, 12)              # upper jaw
    bm_ellipsoid(bm, c + Vector((0.38, 0, -1.18)), (0.3, 0.42, 0.11), 22, 10)              # lower jaw
    rnd = random.Random(12)
    for k in range(11):
        a = math.radians(-80 + k * 16)
        base = c + Vector((0.42 + 0.3 * math.cos(a), 0.41 * math.sin(a), -0.58))
        L = rnd.uniform(0.2, 0.8) * (1.25 if k in (2, 8) else 1.0)
        lean = Vector((rnd.uniform(-0.05, 0.12), rnd.uniform(-0.08, 0.08), 0))
        bm_tube(bm, [base, base + lean * 0.4 + Vector((0, 0, -L * 0.55)), base + lean + Vector((0, 0, -L))], [rnd.uniform(0.04, 0.07), 0.035, 0.003], 6)
        lb = c + Vector((0.4 + 0.27 * math.cos(a), 0.39 * math.sin(a), -1.1))
        L = rnd.uniform(0.12, 0.5)
        bm_tube(bm, [lb, lb + Vector((0.02, 0, L * 0.55)), lb + Vector((0.05, 0, L))], [0.045, 0.03, 0.003], 6)
    bm.to_mesh(o.data); bm.free()
    jitter(o, 0.018, 4.0)
    bm = bmesh.new()                                                                       # dark slot: sockets, nose, throat
    for y in (0.26, -0.26):
        bm_ellipsoid(bm, c + Vector((0.43, y, 0.0)), (0.17, 0.2, 0.26), 16, 10)
    bm_ellipsoid(bm, c + Vector((0.66, 0, -0.22)), (0.05, 0.11, 0.1), 10, 6)
    bm_ellipsoid(bm, c + Vector((0.2, 0, -0.82)), (0.33, 0.35, 0.3), 16, 10)
    d = new_obj("dark"); bm.to_mesh(d.data); bm.free()
    return o, d

def thigh():
    o = new_obj("SM_Beast_Thigh"); bm = bmesh.new()
    limb(bm, (0, 0, 0), (THIGH, 0, 0), 0.22, 0.15, strands=10, knob=0.25, seed=21)
    bm.to_mesh(o.data); bm.free(); jitter(o, 0.02, 3.0); return o

def shin():
    o = new_obj("SM_Beast_Shin"); bm = bmesh.new()
    limb(bm, (0, 0, 0), (0, 0, -SHIN + 0.3), 0.17, 0.07, strands=9, seed=31)
    claw(bm, (0, 0, -SHIN + 0.3), (1, 0, 0), n=3, length=0.7, spread=90, seed=3)
    bm.to_mesh(o.data); bm.free(); jitter(o, 0.015, 3.0); return o

def uparm():
    o = new_obj("SM_Beast_UpperArm"); bm = bmesh.new()
    limb(bm, (0, 0, 0), (UPARM, 0, 0), 0.2, 0.13, strands=9, knob=0.22, seed=41)
    bm.to_mesh(o.data); bm.free(); jitter(o, 0.02, 3.0); return o

def forearm():
    o = new_obj("SM_Beast_Forearm"); bm = bmesh.new()
    limb(bm, (0, 0, 0), (0, 0, -FOREARM + 0.45), 0.15, 0.07, strands=8, seed=51)
    bm_ellipsoid(bm, (0.1, 0, -FOREARM + 0.42), (0.22, 0.17, 0.1), 14, 8)  # palm
    claw(bm, (0.2, 0, -FOREARM + 0.4), (1, 0, 0), n=5, length=1.0, spread=80, seed=5)  # long fingers
    bm.to_mesh(o.data); bm.free(); jitter(o, 0.015, 3.0); return o

# ---------------------------------------------------------------- material + bake
def proc_material(name):
    """Pale blue-grey bone, darker grime in the grooves, wet-ish sheen, fine cracks (the bake source)."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; Ls = nt.links
    bsdf = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord")
    n1 = N.new("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 3.0; n1.inputs["Detail"].default_value = 8
    n2 = N.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 18.0; n2.inputs["Detail"].default_value = 6
    vor = N.new("ShaderNodeTexVoronoi"); vor.feature = "DISTANCE_TO_EDGE"; vor.inputs["Scale"].default_value = 9.0
    for t in (n1, n2, vor):
        Ls.new(tc.outputs["Object"], t.inputs["Vector"])
    ramp = N.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.30, 0.34, 0.40, 1)   # cold grey-blue in the dips
    ramp.color_ramp.elements[1].color = (0.70, 0.73, 0.78, 1)   # pale bone on the high spots
    Ls.new(n1.outputs["Fac"], ramp.inputs["Fac"])
    crack = N.new("ShaderNodeMath"); crack.operation = "LESS_THAN"; crack.inputs[1].default_value = 0.03
    Ls.new(vor.outputs["Distance"], crack.inputs[0])
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
    Ls.new(crack.outputs[0], mix.inputs["Factor"])
    Ls.new(ramp.outputs["Color"], mix.inputs[6])
    mix.inputs[7].default_value = (0.25, 0.25, 0.28, 1)
    Ls.new(mix.outputs[2], bsdf.inputs["Base Color"])
    rr = N.new("ShaderNodeMapRange"); rr.inputs["To Min"].default_value = 0.25; rr.inputs["To Max"].default_value = 0.6
    Ls.new(n2.outputs["Fac"], rr.inputs["Value"]); Ls.new(rr.outputs["Result"], bsdf.inputs["Roughness"])
    bump = N.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.6; bump.inputs["Distance"].default_value = 0.02
    hb = N.new("ShaderNodeMath"); hb.operation = "ADD"
    Ls.new(n2.outputs["Fac"], hb.inputs[0]); Ls.new(crack.outputs[0], hb.inputs[1])
    Ls.new(hb.outputs[0], bump.inputs["Height"]); Ls.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return m

DARK = bpy.data.materials.new("M_Beast_Dark"); DARK.use_nodes = True
DARK.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.01, 0.008, 0.01, 1)
DARK.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.35

def select_only(o):
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o

def bake_part(o, size):
    """UV-unwrap, bake colour (x AO), roughness and normal from the procedural material into PNGs, then swap
    the material for one that only uses those textures (what UEFN imports)."""
    part = o.name.replace("SM_Beast_", "")
    select_only(o)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.004)
    bpy.ops.object.mode_set(mode="OBJECT")
    for p in o.data.polygons:
        p.use_smooth = True
    src = proc_material("src_" + part)
    o.data.materials.clear(); o.data.materials.append(src)
    imgs = {}
    for key, btype, cs in (("C", "DIFFUSE", "sRGB"), ("AO", "AO", "Non-Color"), ("R", "ROUGHNESS", "Non-Color"), ("N", "NORMAL", "Non-Color")):
        img = bpy.data.images.new("T_Beast_%s_%s" % (part, key), size, size)
        img.colorspace_settings.name = cs
        node = src.node_tree.nodes.new("ShaderNodeTexImage"); node.image = img
        src.node_tree.nodes.active = node
        if btype == "DIFFUSE":
            bpy.ops.object.bake(type="DIFFUSE", pass_filter={"COLOR"}, margin=8)
        else:
            bpy.ops.object.bake(type=btype, margin=8)
        src.node_tree.nodes.remove(node)
        imgs[key] = img
    # colour x ambient occlusion, so the strands and ribs read at night
    c = list(imgs["C"].pixels); ao = list(imgs["AO"].pixels)
    for i in range(0, len(c), 4):
        k = 0.35 + 0.65 * ao[i]
        c[i] *= k; c[i + 1] *= k; c[i + 2] *= k
    imgs["C"].pixels = c
    for key in ("C", "R", "N"):
        imgs[key].filepath_raw = os.path.join(OUT, imgs[key].name + ".png"); imgs[key].file_format = "PNG"; imgs[key].save()
    m = bpy.data.materials.new("M_Beast_" + part); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    def tex(key):
        n = nt.nodes.new("ShaderNodeTexImage"); n.image = imgs[key]; return n
    nt.links.new(tex("C").outputs["Color"], b.inputs["Base Color"])
    nt.links.new(tex("R").outputs["Color"], b.inputs["Roughness"])
    nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(tex("N").outputs["Color"], nm.inputs["Color"])
    nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
    o.data.materials.clear(); o.data.materials.append(m)
    return m

def attach_dark(o, d):
    """Join the dark socket mesh into o as material slot 2 (after the bake, so it isn't baked)."""
    d.data.materials.append(DARK)
    o.data.materials.append(DARK)
    for p in d.data.polygons:
        p.material_index = 0
    select_only(o); d.select_set(True)
    bpy.ops.object.join()
    for p in o.data.polygons:
        pass
    # polygons from d kept index 0 of d's list -> remap: faces whose material is DARK in d now point to slot of DARK
    return o

def export(o):
    select_only(o)
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, o.name + ".fbx"), use_selection=True, apply_unit_scale=True,
                             apply_scale_options="FBX_SCALE_UNITS", axis_forward="X", axis_up="Z", bake_space_transform=True,
                             object_types={"MESH"}, mesh_smooth_type="FACE", add_leaf_bones=False,
                             path_mode="COPY", embed_textures=True)

parts = [torso(), thigh(), shin(), uparm(), forearm()]
hd, dark = head()
for o in parts + [hd]:
    bake_part(o, TEX if o.name in ("SM_Beast_Torso", "SM_Beast_Head") else TEX // 2)
# head: add the dark sockets as a second material
dark.data.materials.append(DARK)
select_only(hd); dark.select_set(True); bpy.context.view_layer.objects.active = hd
bpy.ops.object.join()
for o in parts + [hd]:
    export(o)
    tris = sum(len(p.vertices) - 2 for p in o.data.polygons)
    print("PART", o.name, "tris", tris)

# ---------------------------------------------------------------- night preview, posed the way Verse will pose it
BODY_Z = 4.2
import json
json.dump({"units": "m", "body_z": BODY_Z, "thigh": THIGH, "shin": SHIN, "uparm": UPARM, "forearm": FOREARM,
           "sockets": {k: [round(x, 4) for x in v] for k, v in SOCKETS.items()}}, open(os.path.join(OUT, "attach.json"), "w"), indent=1)
def place_limb(upper, lower, L_up, L_low, hip, yaw_deg):
    hip = Vector(hip)
    lift = math.asin(max(-0.95, min(0.95, (L_low - 0.3 - hip.z) / L_up)))
    u = upper.copy(); u.data = upper.data; sc.collection.objects.link(u)
    l = lower.copy(); l.data = lower.data; sc.collection.objects.link(l)
    yaw = math.radians(yaw_deg)
    u.location = hip; u.rotation_euler = (0, -lift, yaw)
    l.location = hip + Matrix.Rotation(yaw, 3, "Z") @ Matrix.Rotation(-lift, 3, "Y") @ Vector((L_up, 0, 0)); l.rotation_euler = (0, 0, yaw)
torso_o, thigh_o, shin_o, uparm_o, fore_o = parts
up = Vector((0, 0, BODY_Z))
torso_o.location = up
hd.location = up + SOCKETS["neck"]; hd.rotation_euler = (0, math.radians(12), 0)       # head tipped down, peering
for k, yw in (("leg_fl", 70), ("leg_fr", -70), ("leg_bl", 125), ("leg_br", -125)):
    place_limb(thigh_o, shin_o, THIGH, SHIN, up + SOCKETS[k], yw)
for k, yw in (("arm_l", 40), ("arm_r", -40)):
    place_limb(uparm_o, fore_o, UPARM, FOREARM, up + SOCKETS[k], yw)
for o in (thigh_o, shin_o, uparm_o, fore_o):
    o.hide_render = True
bpy.ops.mesh.primitive_cylinder_add(radius=0.3, depth=1.9, location=(7, 2.5, 0.95))         # 1.9 m player
bpy.ops.mesh.primitive_plane_add(size=120)
w = bpy.data.worlds.new("Night"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.004, 0.006, 0.014, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
moon = bpy.data.objects.new("Moon", bpy.data.lights.new("Moon", "SUN"))
moon.data.energy = 0.6; moon.data.color = (0.62, 0.72, 1.0); moon.rotation_euler = (math.radians(55), 0, math.radians(140))
sc.collection.objects.link(moon)
rim = bpy.data.objects.new("Rim", bpy.data.lights.new("Rim", "SUN"))
rim.data.energy = 0.25; rim.data.color = (0.5, 0.6, 0.9); rim.rotation_euler = (math.radians(70), 0, math.radians(-30))
sc.collection.objects.link(rim)
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam)
cam.data.lens = 26
cam.location = (16, 4, 1.4)
cam.rotation_euler = (Vector((0, 0, 4.6)) - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = cam
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
sc.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in sc.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
sc.render.filepath = os.path.join(OUT, "preview_night.png")
bpy.ops.render.render(write_still=True)
cam.location = (5, 17, 2.0)
cam.rotation_euler = (Vector((0, 0, 4.4)) - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.render.filepath = os.path.join(OUT, "preview_night_side.png")
bpy.ops.render.render(write_still=True)
print("GIANT2_OK", OUT)

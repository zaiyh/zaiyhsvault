"""Wooden wheelbarrow prop for Roblox Studio, built in Blender (Old Souls style: bevelled, painted, baked shading).

    blender -b -P scripts/blender/props/wheelbarrow.py -- library/props/wheelbarrow

Writes into the out dir:
  preview.png           Eevee look-check
  wheelbarrow.glb       mesh + baked texture (base colour x ambient occlusion). INTO STUDIO: File > Import,
                        tick Anchored, Import; it uploads to zaiyh's account and comes in at the right size in studs.
  wheelbarrow.mesh.bin / .tex.bin  RMSH v2 / RTEX for the no-upload EditableMesh route. That route is BLOCKED from
                        the Studio Assistant MCP (127.0.0.1 is not on its HTTP allowlist, 2026-12-11), so use the .glb.
Units are studs (1 Blender unit = 1 stud). Character is about 5 studs tall.
"""
import bpy, bmesh, math, random, struct, sys
import numpy as np
from mathutils import Vector, Matrix, noise
from pathlib import Path

OUT = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
OUT.mkdir(parents=True, exist_ok=True)
NAME = "wheelbarrow"
TEX = 1024
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
PIECES = []


def T(x, y, z): return Matrix.Translation((x, y, z))
def R(axis, deg): return Matrix.Rotation(math.radians(deg), 4, axis)


# ---------- materials (procedural, baked later) ----------
def node_mat(name, build):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; bsdf = nt.nodes["Principled BSDF"]
    build(nt, bsdf); return m

def attr(nt, n, kind="Vector"):
    a = nt.nodes.new("ShaderNodeAttribute"); a.attribute_name = n; return a.outputs[kind]

def ramp(nt, fac, c0, c1):
    r = nt.nodes.new("ShaderNodeValToRGB")
    r.color_ramp.elements[0].color = (*c0, 1); r.color_ramp.elements[1].color = (*c1, 1)
    nt.links.new(fac, r.inputs[0]); return r.outputs[0]

def noise_tex(nt, vec, scale, detail=6, stretch=(1, 1, 1)):
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = stretch
    nt.links.new(vec, mp.inputs[0])
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale
    n.inputs["Detail"].default_value = detail
    nt.links.new(mp.outputs[0], n.inputs["Vector"]); return n.outputs["Fac"]

def mix(nt, a, b, fac, mode="MIX"):
    m = nt.nodes.new("ShaderNodeMix"); m.data_type = "RGBA"; m.blend_type = mode
    if isinstance(fac, float): m.inputs[0].default_value = fac
    else: nt.links.new(fac, m.inputs[0])
    for i, v in ((6, a), (7, b)):
        if isinstance(v, tuple): m.inputs[i].default_value = (*v, 1)
        else: nt.links.new(v, m.inputs[i])
    return m.outputs[2]

def wood(nt, bsdf):
    v = attr(nt, "lco")
    grain = noise_tex(nt, v, 1.4, 8, (0.35, 7.0, 7.0))          # long streaks along the plank
    blotch = noise_tex(nt, v, 0.6, 3)
    base = ramp(nt, grain, (0.16, 0.075, 0.032), (0.40, 0.21, 0.10))
    base = mix(nt, base, (0.30, 0.15, 0.07), blotch, "MULTIPLY")
    tint = nt.nodes.new("ShaderNodeMapRange"); nt.links.new(attr(nt, "rnd", "Fac"), tint.inputs[0])
    tint.inputs[3].default_value, tint.inputs[4].default_value = 0.8, 1.15
    gray = nt.nodes.new("ShaderNodeCombineColor")
    for i in range(3): nt.links.new(tint.outputs[0], gray.inputs[i])
    base = mix(nt, base, gray.outputs[0], 1.0, "MULTIPLY")
    edge = nt.nodes.new("ShaderNodeMapRange")                     # worn, lighter edges
    nt.links.new(nt.nodes.new("ShaderNodeNewGeometry").outputs["Pointiness"], edge.inputs[0])
    edge.inputs[1].default_value, edge.inputs[2].default_value = 0.52, 0.62
    edge.inputs[3].default_value, edge.inputs[4].default_value = 0.0, 0.45
    base = mix(nt, base, (0.55, 0.36, 0.20), edge.outputs[0])
    nt.links.new(base, bsdf.inputs["Base Color"])

def metal(nt, bsdf):
    v = attr(nt, "lco")
    base = ramp(nt, noise_tex(nt, v, 5, 6), (0.018, 0.018, 0.02), (0.06, 0.055, 0.05))
    rust = nt.nodes.new("ShaderNodeMapRange"); nt.links.new(noise_tex(nt, v, 2.5, 4), rust.inputs[0])
    rust.inputs[1].default_value, rust.inputs[2].default_value = 0.55, 0.72
    nt.links.new(mix(nt, base, (0.16, 0.055, 0.02), rust.outputs[0]), bsdf.inputs["Base Color"])

def flat(c0, c1, scale):
    def b(nt, bsdf):
        nt.links.new(ramp(nt, noise_tex(nt, attr(nt, "lco"), scale, 6), c0, c1), bsdf.inputs["Base Color"])
    return b

MATS = {"wood": node_mat("wood", wood), "metal": node_mat("metal", metal),
        "leather": node_mat("leather", flat((0.03, 0.014, 0.008), (0.075, 0.038, 0.02), 4)),
        "dirt": node_mat("dirt", flat((0.045, 0.026, 0.014), (0.12, 0.07, 0.035), 7)),
        "stone": node_mat("stone", flat((0.09, 0.085, 0.08), (0.24, 0.22, 0.2), 6))}


# ---------- pieces ----------
def finish(ob, mat, M, bevel, seg, grain):
    if bevel:
        b = ob.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = seg
        b.limit_method = "ANGLE"; b.angle_limit = math.radians(40); b.harden_normals = True
    ob.data.shade_smooth()
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
    ob.modifiers.clear(); ob.data = me
    n = len(me.vertices); co = np.empty(n * 3); me.vertices.foreach_get("co", co)
    lco = co.reshape(n, 3)[:, {"X": [0, 1, 2], "Y": [1, 0, 2], "Z": [2, 0, 1]}[grain]] + random.random() * 9
    me.attributes.new("lco", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", lco.ravel())
    me.attributes.new("rnd", "FLOAT", "POINT").data.foreach_set("value", [random.random()] * n)
    me.materials.append(MATS[mat]); ob.matrix_world = M
    PIECES.append(ob); return ob

def obj_from(name, bm):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); return ob

def box(name, size, mat, M, bevel=0.045, seg=3, grain="X"):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    return finish(obj_from(name, bm), mat, M, bevel, seg, grain)

def cyl(name, r, depth, mat, M, segs=24, bevel=0.03, grain="Z"):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=r, radius2=r, depth=depth)
    return finish(obj_from(name, bm), mat, M, bevel, 2, grain)

def ball(name, r, mat, M, sub=2, squash=(1, 1, 1), bumps=0.0):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    for v in bm.verts:
        v.co += v.co.normalized() * bumps * noise.noise(v.co * 3.1)
        v.co = Vector((v.co.x * squash[0], v.co.y * squash[1], v.co.z * squash[2]))
    return finish(obj_from(name, bm), mat, M, 0, 0, "X")

def frame(p0, p1):
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0
    return Matrix.Translation((p0 + p1) / 2) @ d.to_track_quat("X", "Z").to_matrix().to_4x4(), d.length

def beam(name, p0, p1, w, h, mat, **k):
    M, L = frame(p0, p1); return box(name, (L, w, h), mat, M, **k)

def rod(name, p0, p1, r, mat, **k):
    M, L = frame(p0, p1); return cyl(name, r, L, mat, M @ R("Y", 90), **k)

def nail(p): ball("nail", 0.045, "metal", T(*p), sub=1)


# ---------- the wheelbarrow (Blender: +Y is the wheel end, Z up, ground at 0) ----------
F = 1.19                                    # top of the tray floor
H0, H1 = Vector((0, 2.2, 0.62)), Vector((0, -3.3, 1.5))   # handle line, front to back
def handle_pt(s, y):
    t = (H0.y - y) / (H0.y - H1.y); x = s * (0.75 + 0.03 * t)
    return Vector((x, y, H0.z + (H1.z - H0.z) * t + 0.11))

for i, x in enumerate((-0.8, 0.0, 0.8)):   # floor planks, grain front to back
    box("floor", (2.9, 0.78, 0.12), "wood", T(x, 0.05, F - 0.06) @ R("Z", 90))

TS, TF, TB = 14, 28, 12                     # splay of sides, front, back (degrees)
for s in (-1, 1):
    for zc in (0.19, 0.56):
        L = 3.0 + zc * 0.5
        x = s * (1.26 + zc * math.tan(math.radians(TS)))
        M = T(x, 0.05, F + zc) @ R("Y", s * TS) @ R("Z", 90)
        box("side", (L, 0.12, 0.36), "wood", M)
        for e in (-1, 1): nail(M @ Vector((e * (L / 2 - 0.22), -s * 0.07, 0)))
for t, ang in ((1, TF), (-1, TB)):
    for zc in (0.19, 0.56):
        yc = t * (1.5 + zc * math.tan(math.radians(ang)))
        M = T(0, yc + 0.05, F + zc) @ R("X", -t * ang)
        box("end", (2.6 + zc * 0.5, 0.12, 0.36), "wood", M)
        for e in (-1, 1): nail(M @ Vector((e * (1.1 + zc * 0.2), t * 0.07, 0)))
for s in (-1, 1):                            # iron corner straps and a rim band on each side
    for t in (-1, 1):
        box("strap", (0.08, 0.34, 0.8), "metal", T(s * 1.4, t * 1.58 + 0.05, F + 0.38) @ R("Z", s * t * 45), bevel=0.02, seg=2)
    box("band", (3.3, 0.05, 0.1), "metal", T(s * (1.26 + 0.74 * math.tan(math.radians(TS))), 0.05, F + 0.74) @ R("Y", s * TS) @ R("Z", 90), bevel=0.02, seg=2)

for s in (-1, 1):
    beam("handle", handle_pt(s, H0.y) - Vector((0, 0, 0.11)), handle_pt(s, H1.y) - Vector((0, 0, 0.11)), 0.2, 0.2, "wood")
    rod("grip", handle_pt(s, -2.6) - Vector((0, 0, 0.11)), handle_pt(s, -3.36) - Vector((0, 0, 0.11)), 0.13, "leather", bevel=0.04)
    top = handle_pt(s, -1.45) - Vector((0, 0, 0.2))
    beam("leg", (s * 0.86, -1.62, 0.0), top, 0.17, 0.17, "wood", bevel=0.035)
    beam("brace", (s * 0.81, -1.54, 0.5), handle_pt(s, -0.45) - Vector((0, 0, 0.18)), 0.1, 0.1, "wood", bevel=0.025, seg=2)
    box("foot", (0.24, 0.24, 0.08), "metal", T(s * 0.86, -1.62, 0.04), bevel=0.02, seg=2)

C = Vector((0, 2.1, 0.55))                   # wheel
W = T(*C) @ R("Y", 90)
cyl("wheel", 0.47, 0.18, "wood", W, segs=32, grain="X")
bpy.ops.mesh.primitive_torus_add(major_radius=0.5, minor_radius=0.065, major_segments=40, minor_segments=10)
tyre = bpy.context.active_object; finish(tyre, "metal", W, 0, 0, "X")
cyl("hub", 0.14, 0.32, "metal", W, segs=16, bevel=0.02)
rod("axle", (-0.82, C.y, C.z), (0.82, C.y, C.z), 0.05, "metal", bevel=0.01)
for a in range(4):
    th = math.radians(a * 90 + 45)
    for sx in (-1, 1): nail((sx * 0.1, C.y + 0.3 * math.cos(th), C.z + 0.3 * math.sin(th)))

ball("dirt", 1.0, "dirt", T(0, 0.05, F + 0.33), sub=4, squash=(1.12, 1.38, 0.42), bumps=0.09)
for i in range(7):                           # pebbles resting on the heap
    x, y = random.uniform(-0.75, 0.75), random.uniform(-0.95, 0.95)
    z = F + 0.33 + 0.42 * math.sqrt(max(0, 1 - (x / 1.12) ** 2 - (y / 1.38) ** 2))
    ball("pebble", random.uniform(0.07, 0.13), "stone", T(x, y, z) @ R("Z", random.uniform(0, 90)), sub=1, squash=(1, 0.8, 0.6), bumps=0.2)

p0, p1 = Vector((0.4, -0.15, F + 0.55)), Vector((0.78, -1.75, 3.25))   # shovel stuck in the dirt
rod("shovel", p0, p1, 0.055, "wood", bevel=0.015)
Mh, _ = frame(p0, p1); rot = Mh.to_3x3().to_4x4(); dirv = (p1 - p0).normalized()
box("blade", (0.62, 0.48, 0.05), "metal", Matrix.Translation(p0 - dirv * 0.28) @ rot, bevel=0.02, seg=2)
box("dgrip", (0.1, 0.38, 0.1), "wood", Matrix.Translation(p1) @ rot, bevel=0.03)


# ---------- join, unwrap, bake ----------
for o in bpy.context.view_layer.objects: o.select_set(o in PIECES)
bpy.context.view_layer.objects.active = PIECES[0]
bpy.ops.object.join()
ob = bpy.context.active_object; ob.name = NAME
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.004)
bpy.ops.object.mode_set(mode="OBJECT")

bpy.ops.mesh.primitive_plane_add(size=14)    # ground, only so the bake gets contact shading
ground = bpy.context.active_object
for o in bpy.context.view_layer.objects: o.select_set(o == ob)
bpy.context.view_layer.objects.active = ob

def bake_img(name, kind, samples, colorspace):
    img = bpy.data.images.new(name, TEX, TEX, float_buffer=True)
    img.colorspace_settings.name = colorspace
    for m in ob.data.materials:
        n = m.node_tree.nodes.new("ShaderNodeTexImage"); n.image = img; m.node_tree.nodes.active = n
    sc.cycles.samples = samples
    if kind == "DIFFUSE": bpy.ops.object.bake(type="DIFFUSE", pass_filter={"COLOR"}, margin=6)
    else: bpy.ops.object.bake(type="AO", margin=6)
    return np.array(img.pixels[:], np.float32).reshape(TEX, TEX, 4)

sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
sc.world = bpy.data.worlds.new("w"); sc.world.light_settings.distance = 0.9
col = bake_img("col", "DIFFUSE", 4, "Linear Rec.709")
ao = bake_img("ao", "AO", 48, "Non-Color")[:, :, :1]
px = col.copy(); px[:, :, :3] = col[:, :, :3] * (0.4 + 0.6 * ao); px[:, :, 3] = 1.0
bpy.data.objects.remove(ground)

def srgb(c):
    c = np.clip(c, 0, 1); return np.where(c <= 0.0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - 0.055)


# ---------- export for Studio (rows and UV v NOT flipped: see roblox-3d-model skill) ----------
me = ob.data; me.calc_loop_triangles()
mw = np.array(ob.matrix_world)
nv = len(me.vertices); co = np.empty(nv * 3); me.vertices.foreach_get("co", co)
co = co.reshape(nv, 3) @ mw[:3, :3].T + mw[:3, 3]
pos = np.stack([co[:, 0], co[:, 2], -co[:, 1]], 1); pos -= (pos.min(0) + pos.max(0)) / 2
nl = len(me.loops)
uv = np.empty(nl * 2); me.uv_layers.active.data.foreach_get("uv", uv); uv = uv.reshape(nl, 2)
nrm = np.empty(nl * 3); me.corner_normals.foreach_get("vector", nrm); nrm = nrm.reshape(nl, 3) @ mw[:3, :3].T
nrm = np.stack([nrm[:, 0], nrm[:, 2], -nrm[:, 1]], 1); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)
nt = len(me.loop_triangles)
tv = np.empty(nt * 3, np.int32); tl = np.empty(nt * 3, np.int32)
me.loop_triangles.foreach_get("vertices", tv); me.loop_triangles.foreach_get("loops", tl)

def dedupe(a, q):
    _, first, inv = np.unique(np.round(a * q).astype(np.int64), axis=0, return_index=True, return_inverse=True)
    return a[first], inv.ravel()
uu, uinv = dedupe(uv, 65535); nn, ninv = dedupe(nrm, 4096)
assert nt <= 20000 and nv <= 60000, (nt, nv)   # EditableMesh limits
blob = struct.pack("<4sIIIII", b"RMSH", 2, nv, len(uu), len(nn), nt)
blob += pos.astype("<f4").tobytes() + uu.astype("<f4").tobytes() + nn.astype("<f4").tobytes()
blob += tv.astype("<u4").tobytes() + uinv[tl].astype("<u4").tobytes() + ninv[tl].astype("<u4").tobytes()
(OUT / f"{NAME}.mesh.bin").write_bytes(blob)
rgba = np.concatenate([(srgb(px[:, :, :3]) * 255).round(), np.full((TEX, TEX, 1), 255)], 2).astype(np.uint8)
(OUT / f"{NAME}.tex.bin").write_bytes(struct.pack("<4sI", b"RTEX", TEX) + rgba.tobytes())
print(f"[prop] {nv} verts, {nt} tris, {len(uu)} uvs, {len(nn)} normals, size studs {np.round(pos.max(0) - pos.min(0), 2)}")


# ---------- preview render ----------
img = bpy.data.images.new("baked", TEX, TEX, float_buffer=True); img.pixels.foreach_set(px.ravel())
bm_ = bpy.data.materials.new("baked"); bm_.use_nodes = True
n = bm_.node_tree.nodes.new("ShaderNodeTexImage"); n.image = img
b = bm_.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.75
bm_.node_tree.links.new(n.outputs[0], b.inputs["Base Color"])
me.materials.clear(); me.materials.append(bm_)
bpy.ops.mesh.primitive_plane_add(size=30)
gm = bpy.data.materials.new("g"); gm.diffuse_color = (0.12, 0.09, 0.07, 1); bpy.context.active_object.data.materials.append(gm)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (6.5, -5.5, 4.4); cam.data.lens = 50
cam.rotation_euler = (Vector((0, -0.3, 1.2)) - cam.location).to_track_quat("-Z", "Y").to_euler()
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy = 3.5; sun.data.color = (1, 0.9, 0.78); sun.rotation_euler = (math.radians(50), 0, math.radians(35))
sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.35, 0.33, 0.32, 1)
sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = sc.render.resolution_y = 640
sc.render.filepath = str(OUT / "preview.png"); bpy.ops.render.render(write_still=True)


# ---------- .glb for Studio's File > Import 3D (permanent; set the import unit to Stud) ----------
import zlib
def write_png(path, a):                      # a: HxWx4 uint8, row 0 = top
    raw = b"".join(b"\x00" + a[r].tobytes() for r in range(a.shape[0]))
    def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", a.shape[1], a.shape[0], 8, 6, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
write_png(OUT / f"{NAME}_color.png", rgba[::-1])   # Blender rows run bottom-up, PNG top-down
n.image = bpy.data.images.load(str(OUT / f"{NAME}_color.png"))
for o in bpy.context.view_layer.objects: o.select_set(o == ob)
bpy.ops.export_scene.gltf(filepath=str(OUT / f"{NAME}.glb"), export_format="GLB", use_selection=True)

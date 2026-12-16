# Greybox giant for the beast-train proof test, built from rigid parts so Verse can swing the legs.
# Run: blender.exe -b -P giant.py -- <out_dir>
# Writes SM_Giant_Body.fbx, SM_Giant_Thigh.fbx, SM_Giant_Shin.fbx and preview.png.
# Units are metres (UEFN imports 1 m = 100 cm). X = forward, Z = up. Each part's origin is its joint:
#   Body: origin at body centre. Thigh: origin at hip, reaches along +X (outward), ends at the knee.
#   Shin: origin at knee, hangs along -Z to the foot claw.
import bpy, bmesh, math, sys, os
from mathutils import Vector, Matrix

OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else os.path.dirname(__file__)
os.makedirs(OUT, exist_ok=True)
THIGH_LEN = 3.6   # hip to knee
SHIN_LEN = 7.2    # knee to foot: body ends up ~6.5 m up, the whole giant ~7.8 m (about 4x a 1.9 m player)

bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name, rgb, rough=0.8):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1.0)
    b.inputs["Roughness"].default_value = rough
    return m

BONE = mat("M_Giant_Bone", (0.62, 0.60, 0.55))
SKIN = mat("M_Giant_Skin", (0.30, 0.31, 0.33))
DARK = mat("M_Giant_Dark", (0.03, 0.02, 0.02))

def obj_from_bm(name, bm, mats):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    for m in mats:
        me.materials.append(m)
    return o

def add_ellipsoid(bm, centre, radii, mat_index=0, segs=16, rings=10):
    r = bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=1.0)
    vs = r["verts"]
    bmesh.ops.scale(bm, vec=Vector(radii), verts=vs)
    bmesh.ops.translate(bm, vec=Vector(centre), verts=vs)
    for f in {f for v in vs for f in v.link_faces}:
        f.material_index = mat_index

def add_cone(bm, base, tip, r1, r2, mat_index=0, segs=10):
    base, tip = Vector(base), Vector(tip)
    d = tip - base
    r = bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=r1, radius2=r2, depth=d.length)
    vs = r["verts"]
    # create_cone is centred on the origin along Z: rotate Z onto d, then move its centre to the midpoint
    rot = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=rot, verts=vs)
    bmesh.ops.translate(bm, vec=(base + tip) / 2, verts=vs)
    for f in {f for v in vs for f in v.link_faces}:
        f.material_index = mat_index

# Body: hunched torso with rib bumps, skull head in front with an open toothy jaw and dark eye holes.
bm = bmesh.new()
add_ellipsoid(bm, (0, 0, 0), (1.7, 1.0, 0.85), 1)                       # torso (skin)
for i in range(5):                                                       # ribs
    x = -0.9 + i * 0.45
    add_ellipsoid(bm, (x, 0, -0.15), (0.12, 1.02, 0.72), 0, 10, 6)
add_ellipsoid(bm, (-1.5, 0, 0.25), (0.6, 0.55, 0.45), 1)                # hump at the back
add_ellipsoid(bm, (2.15, 0, 0.15), (0.85, 0.72, 0.8), 0)                # cranium (bone)
add_ellipsoid(bm, (2.75, 0.32, 0.3), (0.22, 0.2, 0.24), 2, 10, 6)       # eye holes
add_ellipsoid(bm, (2.75, -0.32, 0.3), (0.22, 0.2, 0.24), 2, 10, 6)
add_ellipsoid(bm, (2.6, 0, -0.55), (0.55, 0.5, 0.18), 0)                # lower jaw, hanging open
add_ellipsoid(bm, (2.55, 0, -0.25), (0.45, 0.42, 0.22), 2)              # mouth hole
for k in range(7):                                                       # upper and lower teeth
    a = math.radians(-60 + k * 20)
    x, y = 2.55 + 0.45 * math.cos(a), 0.42 * math.sin(a)
    add_cone(bm, (x, y, -0.05), (x + 0.05, y, -0.38), 0.06, 0.0, 0, 6)
    add_cone(bm, (x, y, -0.5), (x + 0.05, y, -0.22), 0.05, 0.0, 0, 6)
body = obj_from_bm("SM_Giant_Body", bm, [BONE, SKIN, DARK])

# Thigh: thin bony limb from the hip out to a knob at the knee.
bm = bmesh.new()
add_cone(bm, (0, 0, 0), (THIGH_LEN, 0, 0), 0.32, 0.18, 1)
add_ellipsoid(bm, (0, 0, 0), (0.38, 0.38, 0.38), 1, 10, 6)
add_ellipsoid(bm, (THIGH_LEN, 0, 0), (0.3, 0.3, 0.3), 0, 10, 6)          # knee knob (bone)
thigh = obj_from_bm("SM_Giant_Thigh", bm, [BONE, SKIN])

# Shin: long thin limb hanging from the knee, ending in three claws.
bm = bmesh.new()
add_cone(bm, (0, 0, 0), (0, 0, -SHIN_LEN + 0.4), 0.22, 0.1, 1)
for k in range(3):
    a = math.radians(-35 + k * 35)
    add_cone(bm, (0, 0, -SHIN_LEN + 0.45), (0.6 * math.cos(a), 0.6 * math.sin(a), -SHIN_LEN), 0.08, 0.0, 0, 6)
shin = obj_from_bm("SM_Giant_Shin", bm, [BONE, SKIN])

for o in (body, thigh, shin):
    me = o.data
    for p in me.polygons:
        p.use_smooth = True
    bpy.ops.object.select_all(action="DESELECT")
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, o.name + ".fbx"), use_selection=True,
                             apply_unit_scale=True, apply_scale_options="FBX_SCALE_UNITS",
                             axis_forward="X", axis_up="Z", bake_space_transform=True,
                             object_types={"MESH"}, mesh_smooth_type="FACE", add_leaf_bones=False)

# Preview: assemble the giant in its standing pose (as Verse will) and render one frame.
HIPS = [(1.0, 0.9), (1.0, -0.9), (-1.0, 0.9), (-1.0, -0.9)]
BODY_Z = SHIN_LEN - 0.9
body.location = (0, 0, BODY_Z)
for i, (hx, hy) in enumerate(HIPS):
    yaw = math.atan2(hy, hx * 0.6)
    t = thigh.copy(); t.data = thigh.data; bpy.context.scene.collection.objects.link(t)
    s = shin.copy(); s.data = shin.data; bpy.context.scene.collection.objects.link(s)
    lift = math.radians(20)                                              # thigh rises toward the knee
    t.location = (hx, hy, BODY_Z)
    t.rotation_euler = (0, -lift, yaw)
    knee = Vector((hx, hy, BODY_Z)) + Matrix.Rotation(yaw, 3, "Z") @ Matrix.Rotation(-lift, 3, "Y") @ Vector((THIGH_LEN, 0, 0))
    s.location = knee
    s.rotation_euler = (0, 0, yaw)
thigh.hide_render = True
shin.hide_render = True
# 1.9 m reference player
bpy.ops.mesh.primitive_cylinder_add(radius=0.3, depth=1.9, location=(5, 3, 0.95))
bpy.ops.mesh.primitive_plane_add(size=60)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_WORKBENCH"
sc.render.resolution_x, sc.render.resolution_y = 960, 640
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
sc.collection.objects.link(cam)
cam.location = (16, 12, 5)
cam.rotation_euler = (Vector((0, 0, 4)) - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = cam
sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN"))
sun.rotation_euler = (math.radians(50), 0, math.radians(30))
sc.collection.objects.link(sun)
sc.world = bpy.data.worlds.new("W")
sc.world.color = (0.5, 0.6, 0.7)
sc.render.filepath = os.path.join(OUT, "preview.png")
bpy.ops.render.render(write_still=True)
print("GIANT_OK", OUT)

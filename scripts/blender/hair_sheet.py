"""Contact sheet of every mesh in a Roblox Studio OBJ export (hair packs), each fitted to a grid cell and labelled.
Run:  blender -b -P scripts/blender/hair_sheet.py -- <export.obj> <out.png> [cols]"""
import bpy, sys, os, math
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; SRC, OUT = a[0], a[1]; COLS = int(a[2]) if len(a) > 2 else 10
bpy.ops.wm.read_factory_settings(use_empty=True); scn = bpy.context.scene
bpy.ops.wm.obj_import(filepath=SRC, use_split_objects=True, use_split_groups=True, forward_axis="NEGATIVE_Z", up_axis="Y")
meshes = sorted([o for o in scn.objects if o.type == "MESH"], key=lambda o: o.name)
def box(o): bb = [o.matrix_world @ Vector(c) for c in o.bound_box]; return Vector([min(v[k] for v in bb) for k in range(3)]), Vector([max(v[k] for v in bb) for k in range(3)])
# parts worn together (same rig in the export) sit at the same place: group them into one hairstyle
groups = []
for o in meshes:
    c = sum(box(o), Vector()) / 2
    for g in groups:
        if (Vector((c.x, c.y)) - Vector((g[0].x, g[0].y))).length < 1.0: g[1].append(o); break
    else: groups.append([c, [o]])
CELL = 1.0
for i, (_, objs) in enumerate(groups):
    los, his = zip(*[box(o) for o in objs]); lo = Vector([min(v[k] for v in los) for k in range(3)]); hi = Vector([max(v[k] for v in his) for k in range(3)])
    s = 0.8 * CELL / max(max(hi - lo), 1e-6); ctr = (lo + hi) / 2
    cx, cz = (i % COLS) * CELL, -(i // COLS) * CELL * 1.15
    for o in objs:
        o.location = (o.location - ctr) * s + Vector((cx, 0, cz)); o.scale = o.scale * s
    bpy.context.view_layer.update()
    bpy.ops.object.text_add(location=(cx, 0, cz - 0.5)); t = bpy.context.object; t.data.body = f"{i}:" + "+".join(o.name.replace("Part", "") for o in objs)[:22]; t.data.size = 0.06
    t.data.align_x = "CENTER"; t.rotation_euler = (math.pi / 2, 0, 0)
    m = bpy.data.materials.get("lbl") or bpy.data.materials.new("lbl"); m.diffuse_color = (0, 0, 0, 1); t.data.materials.append(m)
rows = math.ceil(len(groups) / COLS)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); scn.collection.objects.link(cam); scn.camera = cam
cam.data.type = "ORTHO"; cam.data.ortho_scale = max(COLS, rows * 1.15) * CELL
cam.location = ((COLS - 1) / 2 * CELL, -20, -(rows - 1) / 2 * CELL * 1.15); cam.rotation_euler = (math.pi / 2, 0, 0)
for loc, e in (((-5, -10, 8), 4.0), ((8, -6, 4), 2.0)):
    L = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); L.data.energy = e; scn.collection.objects.link(L)
    L.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
w = bpy.data.worlds.new("w"); scn.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.8, 0.8, 0.82, 1)
scn.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
scn.view_settings.view_transform = "Standard"
r = max(COLS, rows * 1.15); scn.render.resolution_x = int(1800 * COLS / r); scn.render.resolution_y = int(1800 * rows * 1.15 / r)
scn.render.filepath = os.path.abspath(OUT); bpy.ops.render.render(write_still=True)
print("hair_sheet:", len(meshes), "meshes in", len(groups), "hairstyles"); [print("hs", i, [o.name for o in g[1]]) for i, g in enumerate(groups)]

# Station map board + yellow seed ring (zaiyh 2026-12-18). Exports out_board/SM_Board.fbx and SM_Board_Ring.fbx and renders
# a preview with the farm map. Face = -X (players stand at -X), image right = -Y (Blender; = UE +Y after import), 1 unit = 1 m (FBX cm in UEFN).
# Panel 3.2 x 2.8 m, bottom 0.9 m up; UVs: face = top 1792/2048 of the texture, everything else = the wood strip below it.
# Run: blender.exe -b -P station_board.py
import bpy, bmesh, math, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out_board")
bpy.ops.wm.read_factory_settings(use_empty=True)
WOOD_V = (0.01, 0.115)

def box(bm, uv, x0, x1, y0, y1, z0, z1, face=False):
    v = [bm.verts.new((x, y, z)) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    quads = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]   # -X, +X, -Y, +Y, -Z, +Z
    for qi, q in enumerate(quads):
        f = bm.faces.new([v[i] for i in q])
        for l in f.loops:
            co = l.vert.co
            if face and qi == 0:                                    # the map face
                l[uv].uv = ((y1 - co.y) / (y1 - y0), 0.125 + 0.875 * (co.z - z0) / (z1 - z0))
            else:                                                   # wood grain along the longest side
                a = max(co.y - y0, co.z - z0, co.x - x0) / 4.0
                l[uv].uv = (a % 1.0, WOOD_V[0] + (WOOD_V[1] - WOOD_V[0]) * (((co.x - x0) + (co.z - z0) * .3) % 1.0))

def mesh(name, build, mat):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
    build(bm, uv); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat); return o

def board(bm, uv):
    box(bm, uv, -0.03, 0.03, -1.6, 1.6, 0.9, 3.7, face=True)       # map panel
    for y0, y1, z0, z1 in ((-1.7, 1.7, 3.7, 3.8), (-1.7, 1.7, 0.8, 0.9), (-1.7, -1.6, 0.9, 3.7), (1.6, 1.7, 0.9, 3.7)):
        box(bm, uv, -0.07, 0.04, y0, y1, z0, z1)                     # frame
    for y in (-1.45, 1.45):
        box(bm, uv, 0.04, 0.18, y - 0.07, y + 0.07, 0.0, 3.95)       # posts
    box(bm, uv, -0.32, 0.22, -1.85, 1.85, 3.95, 4.03)                # rain cap
    box(bm, uv, -0.32, 0.18, 1.62, 1.68, 3.6, 3.95)                  # lamp arm on the +Y side (also tells the import's Y sign)
    box(bm, uv, -0.36, -0.26, 1.58, 1.72, 3.42, 3.6)                 # lamp

def ring(bm, uv):                                                   # flat band in the YZ plane, 0.42..0.50 m
    n = 64; vs = []
    for i in range(n):
        a = 2 * math.pi * i / n
        vs.append([bm.verts.new((x, r * math.cos(a), r * math.sin(a))) for x in (-0.01, 0.01) for r in (0.42, 0.5)])
    for i in range(n):
        A, B = vs[i], vs[(i + 1) % n]
        for a, b in ((0, 1), (1, 3), (3, 2), (2, 0)):
            bm.faces.new((A[a], A[b], B[b], B[a]))

def mat(name, tex=None, col=(1, 1, 1), emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    if tex:
        t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(tex)
        m.node_tree.links.new(t.outputs[0], b.inputs["Base Color"]); m.node_tree.links.new(t.outputs[0], b.inputs["Emission Color"])
    else:
        b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Emission Color"].default_value = (*col, 1)
    b.inputs["Emission Strength"].default_value = emit; b.inputs["Roughness"].default_value = 0.85
    return m

B = mesh("SM_Board", board, mat("M_Board", os.path.join(OUT, "T_Board_farm.png"), emit=0.35))
R = mesh("SM_Board_Ring", ring, mat("M_Board_Ring", col=(1.0, 0.75, 0.05), emit=6.0))
for o in (B, R):
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, o.name + ".fbx"), use_selection=True, apply_unit_scale=True,
                             apply_scale_options="FBX_SCALE_UNITS", axis_forward="X", axis_up="Z", bake_space_transform=True,
                             object_types={"MESH"}, mesh_smooth_type="FACE", add_leaf_bones=False)
# preview: rings placed with the same maths as AddBoard (local -0.05, left = -right)
import random; rnd = random.Random(3)
for i in range(7):
    c = R.copy(); bpy.context.scene.collection.objects.link(c)
    c.location = (-0.05, rnd.uniform(-1.3, 1.3), 2.422 + rnd.uniform(-0.8, 0.8)); c.scale = (1, 0.52, 0.52)
R.hide_render = True
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = 48; sc.render.resolution_x, sc.render.resolution_y = 1280, 960
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.01, 0.012, 0.015, 1)
bpy.ops.mesh.primitive_plane_add(size=30); g = bpy.context.object; g.data.materials.append(mat("Ground", col=(0.05, 0.05, 0.045)))
bpy.ops.object.light_add(type="AREA", location=(-4, -2, 6)); bpy.context.object.data.energy = 500
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (-5.2, -1.6, 1.75); cam.rotation_euler = (math.radians(84), 0, math.radians(-73)); cam.data.lens = 26
sc.render.filepath = os.path.join(OUT, "board_preview.png"); bpy.ops.render.render(write_still=True)
print("BOARD_OK")

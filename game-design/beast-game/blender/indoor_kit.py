"""Indoor building kit for the indoor stop maps (mansion, hospital, insane ward). CC0 photo textures from indoor_src/ (Poly Haven).
Storeys are 7 m tall because the beast is ~6.5 m (5 m crouched).
blender -b -P indoor_kit.py -- <out dir>   -> SM_In_<theme>_{Wall,Door,Floor}.fbx
  Wall : 400 long (x, centred), 20 thick (y, centred), 700 tall (z from 0)
  Door : same, with a 300 x 600 opening from x -160 to +140 (off-centre: you can't see through two in a row)
  Floor: 400 x 400 (centred), 20 thick, top at z 0; floor texture on top, ceiling texture underneath"""
import bpy, bmesh, os, sys
OUT = sys.argv[sys.argv.index("--") + 1]; SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "indoor_src")
L, T, H, DW, DH, D0 = 400.0, 20.0, 700.0, 300.0, 600.0, -160.0
REP = {"wall": 250.0, "floor": 200.0, "ceiling": 300.0, "tile": 120.0}                    # cm per texture repeat
os.makedirs(OUT, exist_ok=True)

def mat(name, key):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    def tex(k, cs="sRGB"):
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.join(SRC, f"{key}_{k}.jpg")); t.image.colorspace_settings.name = cs; return t
    nt.links.new(tex("diff").outputs[0], b.inputs["Base Color"]); nt.links.new(tex("rough", "Non-Color").outputs[0], b.inputs["Roughness"])
    nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(tex("nor", "Non-Color").outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    return m

COLL = []    # every box is also a UCX_ collision box: the render mesh alone gave no player collision in game (2026-12-17)
def ucx(name, boxes):
    objs = []
    for k, (x0, y0, z0, x1, y1, z1) in enumerate(boxes):
        me = bpy.data.meshes.new(f"UCX_{name}_{k:02d}"); bm = bmesh.new()
        v = [bm.verts.new((x, y, z)) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
        for idx in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)): bm.faces.new([v[i] for i in idx])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); objs.append(o)
    return objs
def box(bm, x0, y0, z0, x1, y1, z1, mi_side, mi_top=None, mi_bot=None):
    """Axis box; faces get world-scaled UVs (box projection) and a material index by side."""
    COLL.append((x0, y0, z0, x1, y1, z1))
    uv = bm.loops.layers.uv.verify()
    v = [bm.verts.new((x, y, z)) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
    F = [((0, 1, 3, 2), "bot"), ((4, 6, 7, 5), "top"), ((0, 4, 5, 1), "y"), ((2, 3, 7, 6), "y"), ((0, 2, 6, 4), "x"), ((1, 5, 7, 3), "x")]
    for idx, ax in F:
        f = bm.faces.new([v[i] for i in idx])
        f.material_index = mi_top if ax == "top" and mi_top is not None else mi_bot if ax == "bot" and mi_bot is not None else mi_side
        rep = REP["floor"] if f.material_index == 1 else REP["ceiling"] if f.material_index == 2 else REP["tile"] if f.material_index == 3 else REP["wall"]
        for l in f.loops:
            c = l.vert.co * 100                                                      # metres -> cm
            l[uv].uv = (c.x / rep, c.y / rep) if ax in ("top", "bot") else (c.y / rep, c.z / rep) if ax == "x" else (c.x / rep, c.z / rep)

def piece(name, theme, build):
    bpy.ops.wm.read_factory_settings(use_empty=True); COLL.clear()
    me = bpy.data.meshes.new(name); bm = bmesh.new(); build(bm); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    ms = (mat(f"M_In_{theme}_Wall2", f"{theme}_wall2"), mat(f"M_In_{theme}_Floor", f"{theme}_floor"), mat("M_In_Ceiling", "ceiling"), mat(f"M_In_{theme}_Tile", f"{theme}_tile")) \
        if theme == "hospital" and "Floor" not in name else (mat(f"M_In_{theme}_Wall", f"{theme}_wall"), mat(f"M_In_{theme}_Floor", f"{theme}_floor"), mat("M_In_Ceiling", "ceiling"))
    for m in ms: me.materials.append(m)
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    cols = ucx(name, COLL)
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); [c.select_set(True) for c in cols]; bpy.context.view_layer.objects.active = o
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, name + ".fbx"), use_selection=True, apply_unit_scale=True, apply_scale_options="FBX_SCALE_UNITS", axis_forward="X", axis_up="Z",
                             bake_space_transform=True, object_types={"MESH"}, mesh_smooth_type="FACE", add_leaf_bones=False, path_mode="COPY", embed_textures=True)
    print("KIT", name, len(me.polygons), "collision boxes", len(cols), flush=True)

S = .01   # blender metres
ONLY = sys.argv[sys.argv.index("--") + 2:]                                   # optional theme filter
for th in [t for t in ("mansion", "hospital", "ward") if not ONLY or t in ONLY]:
    def wall(bm, x0, x1):
        if th != "hospital": box(bm, x0*S, -T/2*S, 0, x1*S, T/2*S, H*S, 0); return
        box(bm, x0*S, -(T/2+1)*S, 0, x1*S, (T/2+1)*S, 120*S, 3)              # waist-high tile (2026-12-18)
        box(bm, x0*S, -(T/2+2.5)*S, 118*S, x1*S, (T/2+2.5)*S, 126*S, 3)      # rail
        box(bm, x0*S, -T/2*S, 120*S, x1*S, T/2*S, H*S, 0)                    # stained paint above
    piece(f"SM_In_{th}_Wall", th, lambda bm: wall(bm, -L/2, L/2))
    def door(bm):
        wall(bm, -L/2, D0)                                                   # left of the opening
        wall(bm, D0+DW, L/2)                                                 # right
        box(bm, D0*S, -T/2*S, DH*S, (D0+DW)*S, T/2*S, H*S, 0)                # lintel
    piece(f"SM_In_{th}_Door", th, door)
    piece(f"SM_In_{th}_Floor", th, lambda bm: box(bm, -L/2*S, -L/2*S, -T*S, L/2*S, L/2*S, 0, 0, mi_top=1, mi_bot=2))

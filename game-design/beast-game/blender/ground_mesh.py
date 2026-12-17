"""Sharp ground for the 3x stop maps: one flat plane per ground type with CC0 photo textures (ground_src/, Poly Haven) repeating every TILE m.
blender -b -P ground_mesh.py -- <out dir>          -> SM_Ground_<type>.fbx (local map coords: x -26..86 m, y -84..84 m, top at z 0)"""
import bpy, bmesh, os, sys
OUT = sys.argv[sys.argv.index("--") + 1]; SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ground_src")
X0, X1, Y0, Y1, TILE, STEP = -26.0, 86.0, -84.0, 84.0, 4.0, 8.0          # metres; STEP = quad size (keeps the mesh light)
os.makedirs(OUT, exist_ok=True)
for kind in ("grass", "dirt", "snow", "asphalt", "concrete"):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    me = bpy.data.meshes.new(f"SM_Ground_{kind}"); bm = bmesh.new(); uv = bm.loops.layers.uv.new("UV")
    nx, ny = int((X1 - X0) / STEP), int((Y1 - Y0) / STEP)
    V = [[bm.verts.new((X0 + i * STEP, Y0 + j * STEP, 0)) for j in range(ny + 1)] for i in range(nx + 1)]
    for i in range(nx):
        for j in range(ny):
            f = bm.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1]))
            for l in f.loops: l[uv].uv = (l.vert.co.x / TILE, l.vert.co.y / TILE)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o)
    m = bpy.data.materials.new(f"M_Ground_{kind}"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    def tex(k, cs="sRGB"):
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.join(SRC, f"{kind}_{k}.jpg")); t.image.colorspace_settings.name = cs; return t
    nt.links.new(tex("diff").outputs[0], b.inputs["Base Color"]); nt.links.new(tex("rough", "Non-Color").outputs[0], b.inputs["Roughness"])
    nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(tex("nor", "Non-Color").outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    me.materials.append(m)
    cm = bpy.data.meshes.new(f"UCX_{me.name}_00"); cb = bmesh.new()           # a 1 m slab under the top: the player stands on this, not the render plane
    v = [cb.verts.new((x, y, z)) for z in (-1.0, 0.0) for y in (Y0, Y1) for x in (X0, X1)]
    for idx in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)): cb.faces.new([v[i] for i in idx])
    bmesh.ops.recalc_face_normals(cb, faces=cb.faces); cb.to_mesh(cm); cb.free()
    co = bpy.data.objects.new(cm.name, cm); bpy.context.scene.collection.objects.link(co)
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); co.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, o.name + ".fbx"), use_selection=True, apply_unit_scale=True, apply_scale_options="FBX_SCALE_UNITS", axis_forward="X", axis_up="Z",
                             bake_space_transform=True, object_types={"MESH"}, mesh_smooth_type="FACE", add_leaf_bones=False, path_mode="COPY", embed_textures=True)
    print("GROUND", kind, len(me.polygons), "faces", flush=True)

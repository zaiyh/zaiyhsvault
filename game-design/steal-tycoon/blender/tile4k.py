"""4K colour for a big prop in UEFN, which ships textures at 2048 at most: cuts the prop's 4096 picture into 2x2 pictures of
2048 (8 px of overlap so no seams show) and the mesh along the same two lines, one material slot (T0..T3) per quarter.
blender.exe -b -P tile4k.py -- <mesh.fbx> <retex4k dir> <raw name> <SM_Name> <out dir> [cut x z radius minz: removes a loose part, m]"""
import bpy, bmesh, sys, os, math, numpy as np
A = sys.argv[sys.argv.index('--') + 1:]; FBX, TEX, RAW, NAME, OUT = A[:5]; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=FBX)
o = [x for x in bpy.data.objects if x.type == 'MESH'][0]; bpy.context.view_layer.objects.active = o; o.select_set(True)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
if o.data.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
b = bmesh.new(); b.from_mesh(o.data); n0 = len(b.faces)
if len(A) > 5:
    x, z, r, mz = map(float, A[6:10]) if A[5] == 'cut' else map(float, A[5:9])
    d = [v for v in b.verts if math.hypot(v.co.x - x, v.co.z - z) < r and v.co.z > mz]; bmesh.ops.delete(b, geom=d, context='VERTS'); print('REMOVED verts', len(d))
uv = b.loops.layers.uv.active; E = 1e-6
for ax in (0, 1):
    todo = []
    for e in b.edges:                                      # every edge that crosses the line in either face's picture coords
        for l in e.link_loops:
            p, q = l[uv].uv[ax] - .5, l.link_loop_next[uv].uv[ax] - .5
            if min(p, q) < -E and max(p, q) > E: todo.append((e, l.vert, p / (p - q))); break
    for e, v, t in todo: bmesh.utils.edge_split(e, v, t)
    for _ in range(3):                                     # an edge on a picture seam can cross again in its other face
        more = [(e, l.vert, l) for e in b.edges for l in e.link_loops if min(l[uv].uv[ax], l.link_loop_next[uv].uv[ax]) < .5 - 1e-4 and max(l[uv].uv[ax], l.link_loop_next[uv].uv[ax]) > .5 + 1e-4]
        done = set()
        for e, v, l in more:
            if e in done: continue
            done.add(e); p, q = l[uv].uv[ax] - .5, l.link_loop_next[uv].uv[ax] - .5; bmesh.utils.edge_split(e, v, p / (p - q))
        if not more: break
    for f in list(b.faces):
        s = [l[uv].uv[ax] - .5 for l in f.loops]
        if min(s) > -1e-4 or max(s) < 1e-4: continue
        on = [l.vert for l, k in zip(f.loops, s) if abs(k) <= 1e-4]
        if len(on) >= 2:
            try: bmesh.utils.face_split(f, on[0], on[-1])
            except ValueError: pass
bmesh.ops.triangulate(b, faces=b.faces[:])
G = 8; F = 2048 / (2048 + 2 * G); bad = 0
for f in b.faces:
    c = [sum(l[uv].uv[k] for l in f.loops) / 3 for k in (0, 1)]; i, j = int(c[0] >= .5), int(c[1] >= .5); f.material_index = i + 2 * j; f.smooth = True
    for l in f.loops:
        w = l[uv].uv; a = [(w[k] - .5 * (i, j)[k]) * 2 for k in (0, 1)]; bad += max(-min(a), max(a) - 1) > .003
        l[uv].uv = [min(max((k * 2048 + G) / (2048 + 2 * G), 0), 1) for k in a]
print('TILE4K', NAME, 'tris', n0, '->', len(b.faces), 'corners outside their quarter', bad, 'per quarter', np.bincount([f.material_index for f in b.faces], minlength=4).tolist())
o.data.materials.clear()                                   # slots first: clearing them later would put every face back in slot 0
for k in range(4): o.data.materials.append(bpy.data.materials.new(f'T{k}'))
b.to_mesh(o.data); b.free(); assert len({p.material_index for p in o.data.polygons}) == 4
o.name = NAME
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, NAME + '.fbx'), use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='STRIP')

"""The costume head as the boy wears it: lower jaw off, open front, sits back on his hair so his whole face shows. blender -b out/monster-dad/look/suit.blend -P projects/monster-dad/studio/hood.py -> hood.blend (object: hood, same coordinates as the suit head)"""
import bpy, bmesh, numpy as np; from pathlib import Path
Z = 5.15; o = bpy.data.objects["head"]; o.name = "hood"; bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); seen = set(); kill = []
for v in bm.verts:                                                            # loose pieces: teeth, horns, stitches, eyes, and the big shell
    if v.index in seen: continue
    st, isl = [v], []; seen.add(v.index)
    while st:
        a = st.pop(); isl.append(a)
        for e in a.link_edges:
            b = e.other_vert(a)
            if b.index not in seen: seen.add(b.index); st.append(b)
    c = np.mean([list(x.co) for x in isl], 0); keep = lambda p: p[2] > Z - .2 - 1.15 * max(0, p[1] + .15)
    if len(isl) > 1500: kill += [x for x in isl if not keep(x.co)]
    elif c[2] < Z - .44 and c[1] < 0 or (c[1] >= 0 and not keep(c)): kill += isl
bmesh.ops.delete(bm, geom=list(set(kill)), context="VERTS")
big = [f for f in bm.faces]; n0 = len(big); L = bm.verts.layers.float_color["Col"]   # a dark lining: Roblox does not draw the back of a face
new = bmesh.ops.duplicate(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:]); F = [g for g in new["geom"] if isinstance(g, bmesh.types.BMFace)]; W = {v for f in F for v in f.verts}
bmesh.ops.reverse_faces(bm, faces=F); C = np.array((0, .05, 5.2))
for v in W: v.co = [C[i] + (v.co[i] - C[i]) * .965 for i in range(3)]; v[L] = (.035, .012, .05, 1)
bm.to_mesh(o.data); print("[hood] faces", n0, "->", len(o.data.polygons)); bpy.ops.wm.save_as_mainfile(filepath=str(Path(bpy.data.filepath).with_name("hood.blend")))

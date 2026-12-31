"""Painted meshes out of a .blend for Studio, with their vertex colours. blender -b <file.blend> -P scripts/blender/props/to_studio.py -- <out.json> <object> [object ...]
"Nrm" (animal_kit.py) wins over Blender's own normals. One entry per object and material: positions, normals, colours and faces, in Roblox axes (a model that faces -Y in Blender faces -Z in Roblox). Load with library/mesh/PaintedMesh.luau."""
import bpy, sys, json, base64
import numpy as np
A = sys.argv[sys.argv.index("--") + 1:]; res = {}; dg = bpy.context.evaluated_depsgraph_get()
srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055)
for name in A[1:]:
    o = bpy.data.objects[name]; me = o.evaluated_get(dg).to_mesh(); me.calc_loop_triangles(); n = len(me.vertices); T = len(me.loop_triangles); M = np.array(o.matrix_world)
    get = lambda c, k, w, d=np.float32: (lambda b: (c.foreach_get(k, b), b.reshape(-1, w))[1])(np.empty(len(c) * w, d))
    co = get(me.vertices, "co", 3) @ M[:3, :3].T + M[:3, 3]; no = (get(me.attributes["Nrm"].data, "vector", 3) if "Nrm" in me.attributes else get(me.vertices, "normal", 3)) @ M[:3, :3].T; no /= np.linalg.norm(no, axis=1, keepdims=True) + 1e-9
    col = get(me.color_attributes["Col"].data, "color", 4)[:, :3]; tri = get(me.loop_triangles, "vertices", 3, np.int32); mi = get(me.loop_triangles, "material_index", 1, np.int32)[:, 0]
    co, no = [np.c_[-a[:, 0], a[:, 2], a[:, 1]] for a in (co, no)]; res[name] = []
    for m, j in ((m, j) for m in np.unique(mi) for j in range(-(-int((mi == m).sum()) // 19500))):
        t = tri[mi == m]; J = -(-len(t) // 19500); t = t[np.argsort(co[t].mean(1)[:, 1])][j * len(t) // J:(j + 1) * len(t) // J]           # over 20,000: sliced by height, shared normals hide the cut
        t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]; use, t = np.unique(t, return_inverse=True); t = t.reshape(-1, 3); assert len(t) <= 20000 and len(use) < 60000, (name, len(t))
        p = co[use]; lo, hi = p.min(0), p.max(0); k = float((hi - lo).max()) / 65535; r = np.zeros(len(use), [("p", "<u2", 3), ("n", "i1", 3), ("c", "u1", 3)])
        r["p"] = np.round((p - lo) / k); r["n"] = np.round(no[use] * 127); r["c"] = np.round(np.clip(srgb(col[use]), 0, 1) * 255); mat = me.materials[m].name + (str(j) if j else "")
        res[name].append(dict(mat=mat, vn=len(use), fn=len(t), lo=lo.tolist(), k=k, mid=((lo + hi) / 2).tolist(), b64=base64.b64encode(r.tobytes() + t.astype("<u2").tobytes()).decode())); print("[mesh]", name, mat, len(use), "verts", len(t), "tris")
json.dump(res, open(A[0], "w"))

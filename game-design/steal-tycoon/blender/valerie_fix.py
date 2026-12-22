"""Two Valerie-only repairs (2026-12-22). blender.exe -b -P valerie_fix.py -- fangs|weights
fangs: paints two small fangs onto the raw Meshy texture (Meshy left them out). Run before batch_new9.sh; keeps valerie_nofangs.png.
weights: Meshy's rig ties the long hair to the left arm. Moves hair to Head/Spine and wings to Spine in Valerie_Meshy_Walk.fbx."""
import bpy, os, shutil, sys
import numpy as np
from mathutils import Vector
from mathutils.geometry import barycentric_transform
M = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'meshy').replace('\\', '/'); MODE = sys.argv[sys.argv.index('--') + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)


def box(o):
    p = np.empty(len(o.data.vertices) * 3, 'f4'); o.data.vertices.foreach_get('co', p); w = np.array(o.matrix_world); p = p.reshape(-1, 3) @ w[:3, :3].T + w[:3, 3]
    return p, p.min(0), p.max(0)


if MODE == 'fangs':
    R = f'{M}/raw/valerie/valerie'
    if not os.path.exists(R + '_nofangs.png'): shutil.copy(R + '.png', R + '_nofangs.png')
    bpy.ops.import_scene.fbx(filepath=R + '.fbx'); o = [o for o in bpy.data.objects if o.type == 'MESH'][0]; bpy.context.view_layer.update()
    _, lo, hi = box(o); H = hi[2] - lo[2]; T = Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2] + H * .832)); d = Vector((0, -1, .1)).normalized(); up = Vector((0, .1, 1)).normalized()
    img = bpy.data.images.load(R + '_nofangs.png'); W, Hh = img.size; px = np.empty(W * Hh * 4, 'f4'); img.pixels.foreach_get(px); px = px.reshape(Hh, W, 4)
    iw = o.matrix_world.inverted(); uv = o.data.uv_layers.active.data; n = 0
    # places in the 400 px picture of the mouth (0.09 of her height across): x of the fang, y of the lip line there
    for cx, cy in ((118, 202), (226, 194)):
        for shape, col, gx, gl in (('edge', (.36, .13, .12), 13, 31), ('tooth', (.97, .96, .93), 9.5, 26)):
            for v in np.linspace(0, 1, 120):
                for u in np.linspace(-1, 1, 90):
                    X = cx + u * gx * (1 - v) ** .75; Y = cy - (2 if shape == 'edge' else 0) + v * gl
                    P = T + Vector((1, 0, 0)) * ((X / 400 - .5) * .09 * H) + up * ((.5 - Y / 400) * .09 * H) + d * H * 3
                    ok, loc, _, f = o.ray_cast(iw @ P, (iw.to_3x3() @ -d).normalized())
                    if not ok: continue
                    p = o.data.polygons[f]; a = [o.data.vertices[i].co for i in p.vertices][:3]; q = [Vector((*uv[i].uv, 0)) for i in list(p.loop_indices)[:3]]; t = barycentric_transform(loc, *a, *q)
                    x, y = int(t.x % 1 * W), int(t.y % 1 * Hh); px[max(y - 1, 0):y + 2, max(x - 1, 0):x + 2, :3] = col; n += 1
    img.pixels.foreach_set(px.ravel()); img.filepath_raw = R + '.png'; img.file_format = 'PNG'; img.save(); print('FANGS painted', n)
else:
    F = f'{M}/sharp/valerie/Valerie_Meshy'; bpy.ops.import_scene.fbx(filepath=F + '_Walk.fbx'); o = [o for o in bpy.data.objects if o.type == 'MESH'][0]; A = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
    A.data.pose_position = 'REST'; bpy.context.view_layer.update(); p, lo, hi = box(o); H = hi[2] - lo[2]; z = (p[:, 2] - lo[2]) / H; y = p[:, 1] / H
    # every re-bake makes a new texture layout, so take it from the standing model (same faces, matched by where they are)
    old = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=F + '.fbx'); b = [x for x in bpy.data.objects if x not in old and x.type == 'MESH'][0]; bpy.context.view_layer.update(); bp, l2, h2 = box(b)
    from mathutils.kdtree import KDTree
    n1, n2 = (p - lo) / H, (bp - l2) / (h2[2] - l2[2]); f2 = np.array([q.vertices[:] for q in b.data.polygons]); f1 = np.array([q.vertices[:] for q in o.data.polygons]); kd = KDTree(len(f2)); [kd.insert(c, i) for i, c in enumerate(n2[f2].mean(1))]; kd.balance()
    u2 = np.empty(len(b.data.loops) * 2, 'f4'); b.data.uv_layers.active.data.foreach_get('uv', u2); u2 = u2.reshape(-1, 3, 2); u1 = np.empty((len(f1), 3, 2), 'f4'); worst = 0
    for i, f in enumerate(f1):
        _, j, _ = kd.find(n1[f].mean(0)); dist = np.linalg.norm(n1[f][:, None] - n2[f2[j]][None], axis=2); worst = max(worst, dist.min(1).max()); u1[i] = u2[j][dist.argmin(1)]
    o.data.uv_layers.active.data.foreach_set('uv', u1.ravel()); print('UV moved, worst match', round(float(worst), 5)); assert worst < .002
    bpy.ops.object.select_all(action='DESELECT')
    img = bpy.data.images.load(F + '_color.png'); W, Hh = img.size; px = np.empty(W * Hh * 4, 'f4'); img.pixels.foreach_get(px); px = px.reshape(Hh, W, 4)[..., :3]
    L = len(o.data.loops); uv = np.empty(L * 2, 'f4'); o.data.uv_layers.active.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2) % 1; vi = np.empty(L, 'i4'); o.data.loops.foreach_get('vertex_index', vi)
    c = px[(uv[:, 1] * (Hh - 1)).astype(int), (uv[:, 0] * (W - 1)).astype(int)]; cs = np.zeros((len(p), 3)); np.add.at(cs, vi, c); cs /= np.maximum(np.bincount(vi, minlength=len(p)), 1)[:, None]
    val, sat = cs.max(1), (cs.max(1) - cs.min(1)) / np.maximum(cs.max(1), 1e-4); back = y > np.median(y[z > .4])
    hair = (sat < .15) & (val > .6) & (z > .38) & ((z > .8) | back); wing = (val < .22) & (z > .5) & (z < .8) & (back | (abs(p[:, 0]) > .2 * H))
    e = np.array([q.vertices[:] for q in o.data.edges]); co, inv = np.unique(p.round(5), axis=0, return_inverse=True); inv = inv.ravel(); e = inv[e]; deg = np.maximum(np.bincount(e.ravel(), minlength=len(co)), 1)
    def even(m):   # fill holes and drop lone vertices, so no single vertex is left behind to stretch
        w = np.bincount(inv, m, len(co)) / np.bincount(inv, minlength=len(co)) > .5
        for _ in range(4): t = np.bincount(e[:, 0], w[e[:, 1]], len(co)) + np.bincount(e[:, 1], w[e[:, 0]], len(co)); r = t / deg; w = np.where(r > .6, True, np.where(r < .4, False, w))
        return w[inv]
    hair, wing = even(hair), even(wing); denim = even((cs[:, 2] > cs[:, 0] * 1.35) & (z > .2) & (z < .8))
    for _ in range(2): t = np.zeros(len(co), bool); m = np.bincount(inv, wing, len(co)) > 0; t[e[:, 0]] |= m[e[:, 1]]; t[e[:, 1]] |= m[e[:, 0]]; wing = wing | (t[inv] & ~hair & ~denim)   # two rings of sweater behind the wing root
    # torso: follows the spine by height; only the sleeves follow the arms. Below the waist the legs keep Meshy's weights.
    names = {v.index: v.name for v in o.vertex_groups}; dx = abs(p[:, 0] - (lo[0] + hi[0]) / 2) / H; ramp = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1)
    body = ramp(z, .5, .57) * np.where(denim, 1, (1 - ramp(dx, .07, .1)) * (1 - ramp(z, .73, .77))); body[hair | wing] = 0; CH = (('Hips', .55), ('Spine02', .62), ('Spine01', .68), ('Spine', .74))
    for i in np.nonzero(body > 0)[0]:
        i = int(i); k = float(body[i]); w = {names[x.group]: x.weight * (1 - k) for x in o.data.vertices[i].groups}; t = float(np.interp(z[i], [c[1] for c in CH], range(4)))
        for n, (b, _) in enumerate(CH): w[b] = w.get(b, 0) + k * max(0, 1 - abs(t - n))
        for b, v in w.items(): o.vertex_groups[b].add([i], v, 'REPLACE') if v > .001 else o.vertex_groups[b].remove([i])
    # Meshy left a brown smudge in her long hair: anything not white on hair below the shoulders is painted hair white
    full = np.empty(W * Hh * 4, 'f4'); img.pixels.foreach_get(full); full = full.reshape(Hh, W, 4); smudge = 0
    for q, f in enumerate(f1):
        if not hair[f].all() or z[f].max() > .7: continue
        t = u1[q] * (W, Hh) - .5; x0, y0 = np.maximum(np.floor(t.min(0)).astype(int) - 1, 0); x1, y1 = np.ceil(t.max(0)).astype(int) + 1; X, Y = np.meshgrid(np.arange(x0, min(x1, W - 1) + 1), np.arange(y0, min(y1, Hh - 1) + 1))
        w = np.stack([X.ravel(), Y.ravel(), np.ones(X.size)], 1) @ np.linalg.inv(np.c_[t, np.ones(3)] + np.eye(3) * 1e-9); k = w.min(1) > -.05; X, Y = X.ravel()[k], Y.ravel()[k]; v = full[Y, X, :3]; m = (v.min(1) < .62); full[Y[m], X[m], :3] = (.9, .9, .9); smudge += int(m.sum())
    img.pixels.foreach_set(full.ravel()); img.filepath_raw = F + '_color.png'; img.file_format = 'PNG'; img.save(); print('SMUDGE texels painted', smudge)
    # soft glow: only the red of her eyes (a colour rule alone would also light the red sweater)
    em = np.zeros((Hh, W, 4), 'f4'); em[..., 3] = 1; eye = 0
    for q, f in enumerate(f1):
        if not (.845 < z[f].mean() < .915 and y[f].mean() < np.median(y)): continue
        t = u1[q] * (W, Hh) - .5; x0, y0 = np.maximum(np.floor(t.min(0)).astype(int), 0); x1, y1 = np.ceil(t.max(0)).astype(int); X, Y = np.meshgrid(np.arange(x0, min(x1, W - 1) + 1), np.arange(y0, min(y1, Hh - 1) + 1))
        w = np.stack([X.ravel(), Y.ravel(), np.ones(X.size)], 1) @ np.linalg.inv(np.c_[t, np.ones(3)] + np.eye(3) * 1e-9); k = w.min(1) > -.02; X, Y = X.ravel()[k], Y.ravel()[k]; v = full[Y, X, :3]; m = (v[:, 0] > .3) & (v[:, 1] < v[:, 0] * .45); em[Y[m], X[m], :3] = v[m]; eye += int(m.sum())
    ei = bpy.data.images.new('em', W, Hh); ei.pixels.foreach_set(em.ravel()); ei.filepath_raw = F + '_emissive.png'; ei.file_format = 'PNG'; ei.save(); print('EYE texels', eye)
    g = {b: o.vertex_groups.get(b) or o.vertex_groups.new(name=b) for b in ('Head', 'Spine')}
    for i in np.nonzero(hair | wing)[0]:
        i = int(i)
        for v in o.vertex_groups: v.remove([i])
        k = float(np.clip((z[i] - .62) / .16, 0, 1)) if hair[i] else 0.0
        if k > 0: g['Head'].add([i], k, 'REPLACE')
        if k < 1: g['Spine'].add([i], 1 - k, 'REPLACE')
    A.data.pose_position = 'POSE'; o.select_set(True); A.select_set(True); print('WEIGHTS hair', int(hair.sum()), 'wing', int(wing.sum()), 'denim', int(denim.sum()), 'of', len(p))
    fr = A.animation_data.action.frame_range; bpy.context.scene.frame_start, bpy.context.scene.frame_end = int(fr[0]), int(fr[1])
    bpy.ops.export_scene.fbx(filepath=F + '_Walk.fbx', use_selection=True, apply_unit_scale=True, object_types={'ARMATURE', 'MESH'}, add_leaf_bones=False, bake_anim=True,
                             bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, path_mode='STRIP')

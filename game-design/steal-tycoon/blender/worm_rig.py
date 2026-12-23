"""Idle + slither for a monster with no legs (Gutterling): the body is straightened behind the head, then a chain of bones along its
centre line carries a wave from the head to the tail. Writes the idle AND the walk on one skeleton, like leg_rig.py.
blender.exe -b -P worm_rig.py -- <Cap> [preview]     reads and overwrites meshy/sharp/<cap>/<Cap>_Meshy.fbx (+ _Walk.fbx)
Run it on a fresh rebake_sharp.py model: a second run would straighten again. Points are in model heights (floor z 0, front = -Y)."""
import bpy, math, os, sys
import numpy as np
from mathutils import Matrix, Quaternion, Vector
a = sys.argv[sys.argv.index('--') + 1:]; CAP = a[0]
D = f'{os.path.dirname(os.path.dirname(os.path.abspath(__file__)))}/meshy/sharp/{CAP.lower()}'.replace('\\', '/')
CFG = {   # line: centre of the body from mouth to tail (x, y, z); wave: sideways swing at the tail; neck: how far along the head stays stiff
    'Gutterling': dict(frames=30, wave=.16, waves=1.15, neck=.30, line=[(-.43, -1.04, .80), (-.42, -.9, .79), (-.38, -.7, .66), (-.33, -.5, .47),
        (-.27, -.3, .30), (-.2, -.1, .19), (-.08, .1, .22), (.04, .3, .30), (.16, .5, .28), (.28, .7, .15), (.45, .88, .12), (.61, 1.03, .04)]),
}[CAP]
B = 12
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.fps = 30
bpy.ops.import_scene.fbx(filepath=f'{D}/{CAP}_Meshy.fbx')
me = [o for o in bpy.data.objects if o.type == 'MESH'][0]
w = me.matrix_world.copy(); me.modifiers.clear(); me.parent = None; me.matrix_world = Matrix(); me.data.transform(w); me.vertex_groups.clear()
for o in [o for o in bpy.data.objects if o is not me]: bpy.data.objects.remove(o)
for x in list(bpy.data.actions): bpy.data.actions.remove(x)
n = len(me.data.vertices); V = np.empty(n * 3, 'f4'); me.data.vertices.foreach_get('co', V); V = V.reshape(-1, 3).astype(float); H = V[:, 2].max()
E = np.empty(len(me.data.edges) * 2, 'i4'); me.data.edges.foreach_get('vertices', E); E = E.reshape(-1, 2)
# smooth centre line, 200 points
P = np.array(CFG['line']) * H; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; u = np.linspace(0, L[-1], 200); ker = np.ones(25) / 25
C = np.stack([np.convolve(np.pad(np.interp(u, L, P[:, i]), 12, 'reflect', reflect_type='odd'), ker, 'valid') for i in range(3)], 1)
sv = np.concatenate([((C[None] - q[:, None]) ** 2).sum(2).argmin(1) for q in np.array_split(V, 40)]).astype(float)
for _ in range(10): acc = sv.copy(); cnt = np.ones(n); np.add.at(acc, E[:, 0], sv[E[:, 1]]); np.add.at(acc, E[:, 1], sv[E[:, 0]]); np.add.at(cnt, E[:, 0], 1); np.add.at(cnt, E[:, 1], 1); sv = acc / cnt
# straighten in plan view: the head keeps its direction, the body runs straight back (+Y) behind it
xy = C[:, :2]; th = np.unwrap(np.arctan2(*np.gradient(xy, axis=0).T[::-1])); ph = np.interp(u, [0, L[-1] * CFG['neck'], L[-1] * .55], [math.radians(CFG.get('head', math.degrees(th[0])))] * 2 + [math.radians(90)])
st = np.linalg.norm(np.diff(xy, axis=0), axis=1); mid = (ph[1:] + ph[:-1]) / 2; N = xy[0] + np.r_[[[0, 0]], np.cumsum(np.c_[np.cos(mid) * st, np.sin(mid) * st], axis=0)]
f = lambda q: np.interp(sv, np.arange(200.0), q); da = f(ph - th); q = V[:, :2] - np.c_[f(xy[:, 0]), f(xy[:, 1])]; co, si = np.cos(da), np.sin(da)
V[:, 0] = f(N[:, 0]) + q[:, 0] * co - q[:, 1] * si; V[:, 1] = f(N[:, 1]) + q[:, 0] * si + q[:, 1] * co
mv = (V[:, :2].min(0) + V[:, :2].max(0)) / 2; V[:, :2] -= mv; C = np.c_[N - mv, C[:, 2]]
cn = np.empty(len(me.data.loops) * 3, 'f4'); me.data.corner_normals.foreach_get('vector', cn); cn = cn.reshape(-1, 3); lv = np.empty(len(me.data.loops), 'i4'); me.data.loops.foreach_get('vertex_index', lv)
x = cn.copy(); cn[:, 0] = x[:, 0] * co[lv] - x[:, 1] * si[lv]; cn[:, 1] = x[:, 0] * si[lv] + x[:, 1] * co[lv]
me.data.vertices.foreach_set('co', V.astype('f4').ravel()); me.data.update(); me.data.normals_split_custom_set(cn.tolist()); print('SIZE', (np.ptp(V, axis=0) / H).round(2), 'min', (V.min(0) / H).round(2))

arm = bpy.data.objects.new('Armature', bpy.data.armatures.new('Armature')); S.collection.objects.link(arm); bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode='EDIT'); eb = arm.data.edit_bones; root = eb.new('root'); root.head, root.tail = (0, 0, 0), (0, 0, .05 * H)
K = np.linspace(0, 199, B)
for i, k in enumerate(K):
    b = eb.new(f'seg_{i}'); c = Vector(C[int(k)]); b.head, b.tail, b.parent = c, c + Vector((0, 0, .1 * H)), root   # upright bones: local X = world X
bpy.ops.object.mode_set(mode='OBJECT')
g = sv / 199 * (B - 1); lo = np.floor(g).clip(0, B - 2).astype(int); t = g - lo
G = [me.vertex_groups.new(name=f'seg_{i}') for i in range(B)]
for i in range(n): G[lo[i]].add([i], float(1 - t[i]), 'REPLACE'); G[lo[i] + 1].add([i], float(t[i]), 'ADD')
me.parent = arm; me.modifiers.new('arm', 'ARMATURE').object = arm
mat = bpy.data.materials.new('Mon'); mat.use_nodes = True; tx = mat.node_tree.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(f'{D}/{CAP}_Meshy_color.png')
mat.node_tree.links.new(tx.outputs['Color'], mat.node_tree.nodes['Principled BSDF'].inputs['Base Color']); me.data.materials.clear(); me.data.materials.append(mat)
pb = arm.pose.bones
for p in pb: p.rotation_mode = 'QUATERNION'
ys = C[K.astype(int), 1]


def act(kind, F):
    arm.animation_data_clear()
    for p in pb: p.matrix_basis = Matrix()
    for fr in range(F + 1):
        v = 2 * math.pi * fr / F; s = np.linspace(0, 1, B); A = CFG['wave'] * H * (.10 + .90 * s ** 1.1) * (1 if kind == 'Walk' else .22); fz = 2 * math.pi * CFG['waves']
        dx = A * np.sin(v - fz * s); dz = (.02 if kind == 'Walk' else .015) * H * np.sin((2 if kind == 'Walk' else 1) * v - 2 * s) * np.clip(1 - s * 1.6, 0, 1); yaw = -np.arctan(np.gradient(dx, ys))
        for i in range(B):
            p = pb[f'seg_{i}']; R = arm.data.bones[p.name].matrix_local.to_3x3()
            pit = math.radians(3) * math.sin(v) * max(0, 1 - s[i] * 4)
            p.location = R.inverted() @ Vector((dx[i], 0, max(0, dz[i]) if s[i] > .5 else dz[i])); Q = Quaternion((0, 0, 1), yaw[i]) @ Quaternion((1, 0, 0), pit)
            p.rotation_quaternion = (R.inverted() @ Q.to_matrix() @ R).to_quaternion(); p.keyframe_insert('location', frame=fr + 1); p.keyframe_insert('rotation_quaternion', frame=fr + 1)
    S.frame_start, S.frame_end = 1, F; arm.animation_data.action.name = kind
    bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); me.select_set(True)
    bpy.ops.export_scene.fbx(filepath=f'{D}/{CAP}_Meshy{"_Walk" if kind == "Walk" else ""}.fbx', use_selection=True, apply_unit_scale=True, object_types={'ARMATURE', 'MESH'},
                             add_leaf_bones=False, bake_anim=True, bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, path_mode='STRIP')


act('Idle', 60); act('Walk', CFG['frames']); print('DONE', CAP)
if len(a) > 1:   # 6 frames of the walk: side, front corner, top
    S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; S.world.node_tree.nodes['Background'].inputs['Color'].default_value = (.75, .77, .82, 1)
    sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sun.data.energy = 3; sun.rotation_euler = (math.radians(50), 0, math.radians(-30)); S.collection.objects.link(sun)
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); cam.data.type = 'ORTHO'; cam.data.ortho_scale = 1.15 * np.ptp(V, axis=0).max(); S.collection.objects.link(cam); S.camera = cam
    S.render.engine = 'BLENDER_EEVEE'; S.render.resolution_x, S.render.resolution_y = 330, 300
    for i in range(6):
        S.frame_set(1 + round(i * CFG['frames'] / 6))
        for v, (loc, ro) in enumerate((((H * 4, 0, H * .5), (90, 0, 90)), ((H * 1.6, -H * 3.2, H * 1.6), (72, 0, 26.5)), ((0, 0, H * 4), (0, 0, 0)))):
            cam.location = loc; cam.rotation_euler = [math.radians(x) for x in ro]; S.render.filepath = f'{a[1]}_{v}{i}.png'; bpy.ops.render.render(write_still=True)

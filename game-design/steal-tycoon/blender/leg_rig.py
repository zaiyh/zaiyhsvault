"""Real leg rig for monsters with many legs (Meshy only rigs humans, quad_walk.py only 4 corner legs): spider, crab, tripod, centipede.
Each leg is found by walking the mesh surface from its toe to the body; in the walk the toes push back along the ground and swing
forward in turn, in the idle they stay planted while the body breathes. Writes the idle AND the walk on one skeleton.
blender.exe -b -P leg_rig.py -- <Cap> [preview.jpg]     reads and overwrites meshy/sharp/<cap>/<Cap>_Meshy.fbx (+ _Walk.fbx)
Points below are in model heights (feet at z 0, front = -Y), picked from labelled pictures."""
import bpy, heapq, math, os, sys
import numpy as np
from mathutils import Matrix, Quaternion, Vector

a = sys.argv[sys.argv.index('--') + 1:]; CAP = a[0]
D = f'{os.path.dirname(os.path.dirname(os.path.abspath(__file__)))}/meshy/sharp/{CAP.lower()}'.replace('\\', '/')
CFG = {   # legs: (toe points, phase 0..1); sway: (tip points, degrees, phase); core: points on the body
    'Vialwidow': dict(frames=24, stride=.20, lift=.12, r0=.74,
        legs=[([(.29, -.76, 0)], 0), ([(.66, -.60, 0)], .5), ([(.58, -.15, 0)], 0), ([(.43, .16, 0)], .5),
              ([(-.66, -.75, .05)], .5), ([(-.69, -.35, .05)], 0), ([(-.57, .19, 0)], .5), ([(-.40, .58, 0)], 0)],
        sway=[([(-.04, -.45, .06), (-.22, -.46, .1)], 7, 0)],
        core=[(-.02, -.15, .5), (-.02, -.1, .2), (-.12, -.4, .45), (0, .45, .95), (0, .77, .4), (0, .42, .1), (.3, .45, .5), (-.32, .45, .5), (0, .1, .5)]),
    'Dreadlure': dict(frames=24, stride=.18, lift=.10, r0=.62,
        legs=[([(.53, -.18, 0)], 0), ([(.27, .05, .11)], .5), ([(.53, .37, 0)], 0), ([(-.51, -.07, 0)], .5), ([(-.29, .26, .09)], 0), ([(-.53, .34, 0)], .5)],
        sway=[([(.31, -.48, 0), (.42, -.41, .03)], 5, 0), ([(-.11, -.62, .04), (-.33, -.67, .12)], 5, .5), ([(0, -.73, .6)], 7, .25)],
        core=[(0, -.1, .85), (0, 0, .12), (0, .3, .5), (0, -.35, .3), (.25, 0, .5), (-.25, 0, .5), (0, -.35, .7), (0, .5, .5)]),
    'Chompvine': dict(frames=36, stride=.16, lift=.10, r0=.70,
        legs=[([(.39, -.16, 0), (.24, -.19, 0), (.27, -.09, 0), (.32, -.24, 0)], 0), ([(-.54, -.17, 0), (-.35, -.22, 0), (-.46, .03, 0), (-.26, -.14, 0)], .333),
              ([(.12, .23, 0), (.03, .24, 0), (.19, .28, 0), (.11, .42, 0)], .667)],
        sway=[([(.72, -.3, .4), (.74, -.2, .5)], 8, 0), ([(-.72, -.3, .35), (-.74, -.2, .45)], 8, .5)],
        core=[(0, -.2, .45), (0, .1, .3), (0, .15, .6), (0, -.1, .95), (0, -.3, .7)]),
    'Scalpede': dict(frames=24, stride=.12, lift=.08, r0=.66,   # legs down each side, the step running along the body as a wave
        legs=[([p], (i * .22 + side * .5) % 1) for side, row in enumerate((
              [(-.76, .04, 0), (-.64, .24, 0), (-.55, .38, 0), (-.39, .45, 0), (-.25, .54, 0), (-.09, .61, 0), (.07, .60, 0), (.22, .63, 0), (.39, .65, 0)],
              [(-.33, -.42, 0), (-.12, -.13, .03), (.01, -.26, 0), (.20, -.18, 0), (.44, -.06, 0), (.63, .18, 0)])) for i, p in enumerate(row)],
        sway=[([(-.32, -.6, .75)], 4, 0)],
        core=[(-.23, .06, .11), (-.09, .18, .06), (.14, .25, .08), (.47, .37, .05), (.74, .35, 0), (.69, .54, 0), (.1, .25, .4), (-.1, .2, .4), (.35, .33, .35), (.6, .45, .3), (-.3, .1, .3), (-.3, .1, .5), (-.2, 0, .3)],
        # its picture was 3/4 view, so the body trailed off sideways: centre line head -> tail, straightened to run behind the head
        spine=[(-.32, -.50), (-.36, -.30), (-.36, -.12), (-.23, .06), (-.06, .18), (.14, .25), (.47, .37), (.76, .48)]),
    # two legs + swinging arms. twist = its picture had the body turned from the face: (degrees, height where it starts, height where it ends)
    'Yetling': dict(frames=20, stride=.2, lift=.05, r0=.62, step_up=1, roll=-5, idle_sway=.3, twist=(-20, .42, .62),
        legs=[([(-.18, -.09, 0), (-.22, -.2, .02), (-.18, .04, .02)], 0), ([(.2, .05, 0), (.25, -.05, .02), (.14, .15, .02)], .5)],
        sway=[([(-.46, -.12, .12), (-.4, -.19, .1), (-.32, -.19, .18)], 16, .25), ([(.44, .01, .08), (.43, .12, .1), (.36, -.02, .16)], 16, .75)],
        core=[(0, -.24, .3), (-.12, -.24, .3), (.15, -.18, .3), (0, .25, .3), (-.15, .15, .3), (.15, .25, .3), (0, 0, .12), (0, -.25, .6), (0, .25, .6), (-.27, -.1, .62), (.3, 0, .62), (0, 0, 1)]),
}[CAP]

bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.fps = 30
bpy.ops.import_scene.fbx(filepath=f'{D}/{CAP}_Meshy.fbx')
me = [o for o in bpy.data.objects if o.type == 'MESH'][0]
w = me.matrix_world.copy(); me.modifiers.clear(); me.parent = None; me.matrix_world = Matrix(); me.data.transform(w); me.vertex_groups.clear()
for o in [o for o in bpy.data.objects if o is not me]: bpy.data.objects.remove(o)
for x in list(bpy.data.actions): bpy.data.actions.remove(x)
n = len(me.data.vertices); V = np.empty(n * 3, 'f4'); me.data.vertices.foreach_get('co', V); V = V.reshape(-1, 3).astype(float); H = V[:, 2].max()
if 'twist' in CFG:   # untwists mesh, normals and the points above; run it on a fresh rebake_sharp.py model, a second run would twist again
    dg, z0, z1 = CFG['twist']
    def turn(A, z): k = np.clip((z1 - z) / (z1 - z0), 0, 1); q = math.radians(dg) * k * k * (3 - 2 * k); return np.c_[A[:, 0] * np.cos(q) - A[:, 1] * np.sin(q), A[:, 0] * np.sin(q) + A[:, 1] * np.cos(q), A[:, 2]]
    pts = lambda l: [tuple(x) for x in turn(np.array(l, float), np.array(l, float)[:, 2])]
    CFG['legs'] = [(pts(p), f) for p, f in CFG['legs']]; CFG['sway'] = [(pts(p), k, f) for p, k, f in CFG['sway']]; CFG['core'] = pts(CFG['core'])
    cn = np.empty(len(me.data.loops) * 3, 'f4'); me.data.corner_normals.foreach_get('vector', cn); lv = np.empty(len(me.data.loops), 'i4'); me.data.loops.foreach_get('vertex_index', lv)
    cn = turn(cn.reshape(-1, 3), V[lv, 2] / H); V = turn(V, V[:, 2] / H); me.data.vertices.foreach_set('co', V.astype('f4').ravel()); me.data.update(); me.data.normals_split_custom_set(cn.tolist())

# surface distance from a set of points; pieces that touch but aren't joined are bridged by their nearest neighbours
E = np.empty(len(me.data.edges) * 2, 'i4'); me.data.edges.foreach_get('vertices', E); E = E.reshape(-1, 2)
adj = [[] for _ in range(n)]
def link(i, j, k=1.0):
    d = float(np.linalg.norm(V[i] - V[j])) * k; adj[i].append((j, d)); adj[j].append((i, d))
for i, j in E: link(i, j)
comp = -np.ones(n, int); c = 0
for s in range(n):
    if comp[s] < 0:
        st = [s]; comp[s] = c
        while st:
            for j, _ in adj[st.pop()]:
                if comp[j] < 0: comp[j] = c; st.append(j)
        c += 1
from mathutils.kdtree import KDTree
if c > 1:
    kd = KDTree(n); [kd.insert(p, i) for i, p in enumerate(V)]; kd.balance()
    for i in range(n):
        for _, j, dd in kd.find_range(V[i], .03 * H):
            if comp[j] != comp[i]: link(i, j, 1.5)
print('PIECES', c)


def dist(pts):
    d = np.full(n, 1e9); h = []
    for p in pts:
        i = int(np.linalg.norm(V - np.array(p) * H, axis=1).argmin()); d[i] = 0; h.append((0.0, i))
    while h:
        x, i = heapq.heappop(h)
        if x > d[i]: continue
        for j, l in adj[i]:
            if x + l < d[j]: d[j] = x + l; heapq.heappush(h, (d[j], j))
    return d


parts = [(f'leg_{k}', p, 'leg', ph) for k, (p, ph) in enumerate(CFG['legs'])] + [(f'sway_{k}', p, dg, ph) for k, (p, dg, ph) in enumerate(CFG['sway'])]
T = np.array([dist(p) for _, p, _, _ in parts]); dc = dist(CFG['core']); own = T.argmin(0); dt = T.min(0); r = dt / (dt + dc + 1e-9); R0 = CFG['r0']
t = np.clip((R0 + .1 - r) / .2, 0, 1); t = t * t * (3 - 2 * t)
W = np.zeros((n, len(parts) + 1)); W[np.arange(n), own] = t; W[:, -1] = 1 - t
for _ in range(4):   # soften the seams
    acc = W.copy(); cnt = np.ones(n); np.add.at(acc, E[:, 0], W[E[:, 1]]); np.add.at(acc, E[:, 1], W[E[:, 0]]); np.add.at(cnt, E[:, 0], 1); np.add.at(cnt, E[:, 1], 1); W = acc / cnt[:, None]
tips = [[int(np.linalg.norm(V - np.array(q) * H, axis=1).argmin()) for q in p] for _, p, *_x in parts]
if 'spine' in CFG:
    P = np.array(CFG['spine']) * H; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; u = np.linspace(0, L[-1], 200)
    C = np.c_[np.interp(u, L, P[:, 0]), np.interp(u, L, P[:, 1])]; ker = np.ones(31) / 31
    C = np.c_[[np.convolve(np.pad(C[:, i], 15, 'reflect', reflect_type='odd'), ker, 'valid') for i in (0, 1)]].T
    th = np.unwrap(np.arctan2(*np.gradient(C, axis=0).T[::-1])); ph = np.interp(u, [0, L[-1] * .45], [th[0], math.radians(90)])
    st = np.linalg.norm(np.diff(C, axis=0), axis=1); mid = (ph[1:] + ph[:-1]) / 2
    N = C[0] + np.r_[[[0, 0]], np.cumsum(np.c_[np.cos(mid) * st, np.sin(mid) * st], axis=0)]
    sv = np.array([((C - q) ** 2).sum(1).argmin() for q in V[:, :2]], float)
    for _ in range(12): acc = sv.copy(); cnt = np.ones(n); np.add.at(acc, E[:, 0], sv[E[:, 1]]); np.add.at(acc, E[:, 1], sv[E[:, 0]]); np.add.at(cnt, E[:, 0], 1); np.add.at(cnt, E[:, 1], 1); sv = acc / cnt
    for k in range(len(CFG['legs'])):   # a leg turns as one solid piece, with the bit of body it hangs from
        m = (own == k) & (r < R0 + .08); h = m & (r > R0 - .12); h = h if h.sum() > 3 else m & (r >= np.quantile(r[m], .85)); sv[own == k] = t[own == k] * sv[h].mean() + (1 - t[own == k]) * sv[own == k]
    I = np.arange(200.0); f = lambda a: np.interp(sv, I, a)
    da = f(ph - th); q = V[:, :2] - np.c_[f(C[:, 0]), f(C[:, 1])]; co, si = np.cos(da), np.sin(da)
    cn = np.empty(len(me.data.loops) * 3, 'f4'); me.data.corner_normals.foreach_get('vector', cn); cn = cn.reshape(-1, 3); lv = np.empty(len(me.data.loops), 'i4'); me.data.loops.foreach_get('vertex_index', lv)
    V[:, 0] = f(N[:, 0]) + q[:, 0] * co - q[:, 1] * si; V[:, 1] = f(N[:, 1]) + q[:, 0] * si + q[:, 1] * co
    V[:, :2] -= (V[:, :2].min(0) + V[:, :2].max(0)) / 2
    x = cn.copy(); cn[:, 0] = x[:, 0] * co[lv] - x[:, 1] * si[lv]; cn[:, 1] = x[:, 0] * si[lv] + x[:, 1] * co[lv]
    me.data.vertices.foreach_set('co', V.astype('f4').ravel()); me.data.update(); me.data.normals_split_custom_set(cn.tolist())
    print('STRAIGHT', (np.ptp(V, axis=0) / H).round(2))
hip = {}; toe = {}
for k, (nm, p, *_x) in enumerate(parts):
    m = (own == k) & (abs(r - R0) < .08)
    if m.sum() < 4: m = (own == k) & (r < R0 + .08); m &= r >= np.quantile(r[m], .85)   # leg hidden behind another: its own inner end
    hip[nm] = Vector(V[m].mean(0)); toe[nm] = Vector(V[tips[k]].mean(0))
    print(nm, 'verts', int((own == k).sum()), 'hip', [round(x / H, 2) for x in hip[nm]], 'toe', [round(x / H, 2) for x in toe[nm]])

arm = bpy.data.objects.new('Armature', bpy.data.armatures.new('Armature')); S.collection.objects.link(arm); bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode='EDIT'); eb = arm.data.edit_bones
root = eb.new('root'); root.head, root.tail = (0, 0, 0), (0, 0, .05 * H)
body = eb.new('body'); body.head, body.tail, body.parent = (0, 0, .05 * H), (0, 0, .6 * H), root
for nm, _, kind, _ in parts:
    b = eb.new(nm); b.head, b.tail, b.parent = hip[nm], toe[nm], root if kind == 'leg' else body
bpy.ops.object.mode_set(mode='OBJECT')
names = [p[0] for p in parts] + ['body']
for k, nm in enumerate(names):
    g = me.vertex_groups.new(name=nm)
    for i in np.nonzero(W[:, k] > .01)[0]: g.add([int(i)], float(W[i, k]), 'REPLACE')
me.parent = arm; me.modifiers.new('arm', 'ARMATURE').object = arm
mat = bpy.data.materials.new('Mon'); mat.use_nodes = True; tx = mat.node_tree.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(f'{D}/{CAP}_Meshy_color.png')
mat.node_tree.links.new(tx.outputs['Color'], mat.node_tree.nodes['Principled BSDF'].inputs['Base Color']); me.data.materials.clear(); me.data.materials.append(mat)
pb = arm.pose.bones
for p in pb: p.rotation_mode = 'QUATERNION'


def rot(nm, q, f):   # world-space rotation about the bone's head
    R = arm.data.bones[nm].matrix_local.to_3x3(); pb[nm].rotation_quaternion = (R.inverted() @ q.to_matrix() @ R).to_quaternion(); pb[nm].keyframe_insert('rotation_quaternion', frame=f)


def act(kind, N):
    arm.animation_data_clear()
    for p in pb: p.matrix_basis = Matrix()
    for f in range(N + 1):
        u = f / N; s = math.sin(2 * math.pi * u)
        for nm, _, k, ph in parts:
            if k == 'leg':
                q = Quaternion()
                if kind == 'Walk':
                    v = (u + ph) % 1; St = CFG['stride'] * H; L = toe[nm] - hip[nm]
                    if v < .6: dy, dz = St * (v / .6 - .5), 0.0                                              # on the ground: pushes back (+Y)
                    else: x = (v - .6) / .4; dy, dz = St * (.5 - x * x * (3 - 2 * x)), CFG['lift'] * H * math.sin(math.pi * x)   # in the air: forward
                    q = L.rotation_difference(L + Vector((0, dy * .4, 0) if CFG.get('step_up') else (0, dy, dz)))
                rot(nm, q, f + 1)
                if CFG.get('step_up'):   # a short leg hanging straight down: turning lifts nothing and tips the sole into the floor, so it mostly slides under the fur
                    pb[nm].location = arm.data.bones[nm].matrix_local.to_3x3().inverted() @ Vector((0, dy * .6, dz + .14 * H * math.sin(q.angle)) if kind == 'Walk' else (0, 0, 0)); pb[nm].keyframe_insert('location', frame=f + 1)
            else: rot(nm, Quaternion((1, 0, 0), math.radians(k * (CFG.get('idle_sway', 1) if kind == 'Idle' else 1)) * math.sin(2 * math.pi * (u + ph))), f + 1)
        up = .012 * H * (s if kind == 'Idle' else math.cos(4 * math.pi * u)); pb['body'].location = (0, up, 0); pb['body'].keyframe_insert('location', frame=f + 1)
        rot('body', Quaternion((1, 0, 0), math.radians(1.5) * s) if kind == 'Idle' else Quaternion((0, 1, 0), math.radians(CFG.get('roll', 2.5)) * s) @ Quaternion((0, 0, 1), math.radians(2) * s), f + 1)
    S.frame_start, S.frame_end = 1, N; arm.animation_data.action.name = kind
    bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); me.select_set(True)
    bpy.ops.export_scene.fbx(filepath=f'{D}/{CAP}_Meshy{"_Walk" if kind == "Walk" else ""}.fbx', use_selection=True, apply_unit_scale=True, object_types={'ARMATURE', 'MESH'},
                             add_leaf_bones=False, bake_anim=True, bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, path_mode='STRIP')


act('Idle', 60); act('Walk', CFG['frames'])
print('DONE', CAP)
if len(a) > 1:   # 6 frames of the walk, from the side and from the front
    S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; S.world.node_tree.nodes['Background'].inputs['Color'].default_value = (.75, .77, .82, 1)
    sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sun.data.energy = 3; sun.rotation_euler = (math.radians(50), 0, math.radians(-30)); S.collection.objects.link(sun)
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); cam.data.type = 'ORTHO'; cam.data.ortho_scale = 1.9 * H; S.collection.objects.link(cam); S.camera = cam
    S.render.engine = 'BLENDER_EEVEE'; S.render.resolution_x, S.render.resolution_y = 330, 300; px = []
    for i in range(6):
        S.frame_set(1 + round(i * CFG['frames'] / 6))
        for v, (loc, ro) in enumerate((((H * 4, 0, H * .5), (90, 0, 90)), ((H * 1.6, -H * 3.2, H * 1.6), (72, 0, 26.5)), ((0, 0, H * 4), (0, 0, 0)))):
            cam.location = loc; cam.rotation_euler = [math.radians(x) for x in ro]; S.render.filepath = f'{a[1]}_{v}{i}.png'; bpy.ops.render.render(write_still=True)

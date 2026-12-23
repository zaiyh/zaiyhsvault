"""Spiral Man's boss moves on his own walk skeleton (zaiyh 2026-12-23: "give him some new animations"). Three clips, 30 fps:
  Enter 5.0 s: crouch, leap over the wall, three-point landing (LAND), rise, roar.    Fight 12.0 s loop: hover, SLAM, hover, cloak SPIN.
  Fall 4.0 s: hit, stagger, down on his knees, bows out.       The times below are also in verse/boss_fight.verse.
blender -b -P blender/boss_anims.py [-- preview]      -> blender/out/boss/A_Boss_<clip>.fbx"""
import bpy, math, os, sys
from mathutils import Quaternion, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out', 'boss'); os.makedirs(OUT, exist_ok=True); FPS = 30
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.fps = FPS
bpy.ops.import_scene.fbx(filepath=os.path.join(HERE, '..', 'meshy', 'sharp', 'spiralord', 'Spiralord_Meshy_Walk.fbx'))
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); me = next(o for o in bpy.data.objects if o.type == 'MESH')
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
arm.animation_data_clear(); pb = arm.pose.bones; SC = arm.matrix_world.to_scale().z
for p in pb: p.rotation_mode = 'QUATERNION'; p.matrix_basis.identity()
AX = {'x': Vector((1, 0, 0)), 'y': Vector((0, 1, 0)), 'z': Vector((0, 0, 1))}
BONES = {'hip': 'Hips', 's1': 'Spine02', 's2': 'Spine01', 's3': 'Spine', 'nk': 'neck', 'hd': 'Head', 'lsh': 'LeftShoulder', 'rsh': 'RightShoulder', 'la': 'LeftArm', 'ra': 'RightArm', 'lf': 'LeftForeArm',
         'rf': 'RightForeArm', 'lh': 'LeftHand', 'rh': 'RightHand'}
LAG = {'s2': .03, 's3': .05, 'nk': .07, 'hd': .09, 'lf': .05, 'rf': .05, 'lh': .10, 'rh': .10}       # hands and head trail the body
FEET = {}                                                         # each foot follows a target, so bent knees never push it through the floor
for sd in ('Left', 'Right'):
    e = bpy.data.objects.new(sd + 'Target', None); S.collection.objects.link(e); e.rotation_mode = 'QUATERNION'; M = arm.matrix_world @ arm.data.bones[sd + 'Foot'].matrix_local
    FEET[sd] = (e, M.to_translation(), M.to_quaternion()); c = pb[sd + 'Leg'].constraints.new('IK'); c.target = e; c.chain_count = 2; c = pb[sd + 'Foot'].constraints.new('COPY_ROTATION'); c.target = e
LEG = (arm.data.bones['LeftUpLeg'].length + arm.data.bones['LeftLeg'].length) * SC
def q(*turns):                                                    # he faces -Y, his left is +X. x+ = lean forward, y- = left arm up, y+ = right arm up, z = turn
    r = Quaternion()
    for ax, deg in turns: r = Quaternion(AX[ax], math.radians(deg)) @ r
    return r
def pose(crouch=0, up=0, back=0, feet=None, **k):                 # crouch = knee bend in degrees (his feet stay planted); up / back move the hips and feet = how far the feet leave the ground (1 = his height)
    d = {b: (v if isinstance(v, Quaternion) else q(*v)) for b, v in k.items()}; f = up if feet is None else feet
    d['loc'] = Vector((0, back * 2.4, up * 2.4 - LEG * (1 - math.cos(math.radians(crouch))))); d['feet'] = Vector((0, back * 1.2, f * 2.4)); return d
def both(la, lf=(), lh=()):                                       # the same for the right arm, mirrored
    m = lambda v: [(a, -d if a in 'yz' else d) for a, d in v]; return dict(la=la, lf=lf, lh=lh, ra=m(la), rf=m(lf), rh=m(lh))
REST = pose(up=.02, **both([('y', -8)]), s1=[('x', 2)])
ROAR = pose(crouch=14, up=.0, **both([('y', -62), ('z', 14)], [('y', -28)], [('y', -20)]), s1=[('x', -14)], s2=[('x', -12)], s3=[('x', -8)], nk=[('x', -12)], hd=[('x', -16)])
CLIPS = {}
# ease: 'io' soft, 'in' speeds up into the pose (strikes), 'out' arrives gently
CLIPS['Enter'] = (5.0, False, [(0, REST, 'io'), (.7, pose(crouch=46, **both([('x', 42), ('y', 10)]), s1=[('x', 22)], s2=[('x', 14)], hd=[('x', -22)]), 'io'),
    (1.0, pose(crouch=4, up=.05, **both([('y', -118)], [('y', -20)]), s1=[('x', -12)], s2=[('x', -8)], hd=[('x', -10)]), 'in'),
    (1.7, pose(crouch=34, up=.10, **both([('y', -132), ('x', -14)], [('y', -10)]), s1=[('x', 16)], s2=[('x', 10)], hd=[('x', 6)]), 'io'),
    (2.30, pose(crouch=12, up=.04, **both([('y', -140), ('x', 10)]), s1=[('x', 14)], hd=[('x', 10)]), 'io'),
    (2.42, pose(crouch=66, la=[('y', 6), ('x', 58)], lf=[('y', 40)], ra=[('y', 78), ('x', 20)], rf=[('y', 10)], s1=[('x', 34)], s2=[('x', 22)], s3=[('x', 8)], nk=[('x', -6)], hd=[('x', -8)]), 'in'),
    (2.95, pose(crouch=62, la=[('y', 6), ('x', 55)], lf=[('y', 40)], ra=[('y', 72), ('x', 16)], rf=[('y', 10)], s1=[('x', 32)], s2=[('x', 20)], s3=[('x', 8)], nk=[('x', -18)], hd=[('x', -26)]), 'out'),
    (3.55, pose(crouch=26, **both([('y', 14), ('x', 24)], [('y', 34)]), s1=[('x', 18)], s2=[('x', 14)], hd=[('x', 10)]), 'io'), (3.85, ROAR, 'in'), (4.55, ROAR, 'io'), (5.0, REST, 'io')])
HOVER = pose(up=.035, **both([('y', -16), ('x', -8)], [('y', -10)], [('x', -14)]), s1=[('x', 5), ('z', 5)], hd=[('x', 6), ('z', -9)])
HOVER2 = pose(up=.03, la=[('y', -30), ('x', -22)], lf=[('y', -24)], lh=[('x', -22)], ra=[('y', 6)], rf=[('y', 12)], rh=[('x', -10)], s1=[('x', 7), ('z', -8)], s2=[('z', -6)], hd=[('x', 8), ('z', 14)])
UP = pose(crouch=6, up=.075, **both([('y', -138), ('x', -16)], [('y', -26)], [('y', -10)]), s1=[('x', -13)], s2=[('x', -10)], s3=[('x', -6)], nk=[('x', 6)], hd=[('x', 10)])
DOWN = pose(crouch=52, **both([('y', -34), ('x', 74)], [('y', 18), ('x', 14)], [('x', 16)]), s1=[('x', 36)], s2=[('x', 24)], s3=[('x', 12)], nk=[('x', -14)], hd=[('x', -20)])
def spin(z, **k): return pose(crouch=10, up=.05, hip=[('z', z)], **both([('y', -64)], [('y', -14)], [('y', -8)]), s1=[('x', 8), ('z', k.get('tw', 0))], hd=[('z', k.get('hz', 0))])
CLIPS['Fight'] = (12.0, True, [(0, REST, 'io'), (1.6, HOVER, 'io'), (3.4, HOVER2, 'io'), (4.7, UP, 'io'), (4.95, UP, 'io'), (5.10, DOWN, 'in'), (5.75, DOWN, 'out'), (6.7, REST, 'io'), (8.0, HOVER, 'io'),
    (8.9, pose(crouch=22, hip=[('z', -46)], la=[('y', 10), ('z', -50)], lf=[('z', -30)], ra=[('y', 40), ('z', 34)], s1=[('x', 14), ('z', -22)], s2=[('z', -12)], hd=[('z', 44)]), 'io'),
    (9.25, spin(60, tw=26, hz=-20), 'in'), (9.60, spin(180, tw=14), 'lin'), (9.95, spin(300, tw=6), 'lin'), (10.35, spin(384, tw=-10, hz=10), 'out'), (11.2, pose(up=.02, hip=[('z', 360)], **both([('y', -20)]), s1=[('x', 5)]), 'io'), (12.0, pose(up=.02, hip=[('z', 360)], **both([('y', -8)]), s1=[('x', 2)]), 'io')])
CLIPS['Fall'] = (4.0, False, [(0, REST, 'io'), (.16, pose(crouch=16, back=.03, **both([('y', -70), ('x', -40)], [('y', 20)]), s1=[('x', -24)], s2=[('x', -18)], hd=[('x', -28)]), 'in'),
    (.75, pose(crouch=30, back=.05, la=[('y', 12), ('x', 40)], lf=[('y', 50), ('z', -40)], ra=[('y', 70), ('x', -10)], s1=[('x', 26), ('z', 16)], s2=[('x', 14)], hd=[('x', 20), ('z', -18)]), 'io'),
    (1.35, pose(crouch=20, back=.06, ra=[('y', -12), ('x', 40)], rf=[('y', -50), ('z', 40)], la=[('y', -64), ('x', -10)], s1=[('x', 10), ('z', -24)], s2=[('x', 8)], hd=[('x', -10), ('z', 24)]), 'io'),
    (1.95, pose(crouch=74, back=.05, **both([('y', 4), ('x', 26)], [('y', 20)]), s1=[('x', 24)], s2=[('x', 16)], hd=[('x', 22)]), 'in'),
    (2.7, pose(crouch=78, back=.05, **both([('y', 8), ('x', 34)], [('y', 26)]), s1=[('x', 38)], s2=[('x', 26)], s3=[('x', 14)], nk=[('x', 14)], hd=[('x', 26)]), 'out'),
    (4.0, pose(crouch=78, back=.05, **both([('y', -96), ('x', 10)], [('y', -20)]), s1=[('x', -10)], s2=[('x', -10)], nk=[('x', -14)], hd=[('x', -20)]), 'io')])
EASE = {'io': lambda u: u * u * (3 - 2 * u), 'in': lambda u: u ** 2.6, 'out': lambda u: 1 - (1 - u) ** 2.4, 'lin': lambda u: u}
def sample(clip, t):
    dur, loop, keys = CLIPS[clip]; out = {}
    for b in list(BONES) + ['loc', 'feet']:
        s = t - LAG.get(b, 0); s = s % dur if loop else max(0, s); i = max(k for k in range(len(keys)) if keys[k][0] <= s + 1e-6); i = min(i, len(keys) - 2)
        (t0, a, _), (t1, c, e) = keys[i], keys[i + 1]; u = EASE[e](min(1, max(0, (s - t0) / (t1 - t0))))
        if b in ('loc', 'feet'): out[b] = a[b].lerp(c[b], u)
        elif b == 'hip' and clip == 'Fight': z0, z1 = HIPZ[i], HIPZ[i + 1]; out[b] = q(('z', z0 + (z1 - z0) * u))      # more than half a turn: angles, not shortest path
        else: out[b] = a.get(b, Quaternion()).slerp(c.get(b, Quaternion()), u)
    w = 2 * math.pi / 3.0                                                # he never stands dead still: breath, drift, fingers (3 s cycle, fits every clip)
    if loop: out['loc'] = out['loc'] + Vector((.014 * math.sin(w * t / 2), 0, .016 * math.sin(w * t) - .016))
    for b, ax, amp, ph in (('s1', 'x', 1.4, 0), ('s2', 'x', 1.6, .5), ('hd', 'x', 2.0, 1.1), ('hd', 'z', 2.5, .3), ('la', 'y', -3.0, .4), ('ra', 'y', 3.0, .7), ('lf', 'y', -4.0, 1.0), ('rf', 'y', 4.0, 1.3), ('lh', 'x', 8.0, 1.6), ('rh', 'x', 8.0, 2.1)):
        out[b] = q((ax, amp * math.sin(w * t + ph))) @ out[b]
    return out
HIPZ = [0, 0, 0, 0, 0, 0, 0, 0, 0, -46, 60, 180, 300, 384, 360, 360]; assert len(HIPZ) == len(CLIPS['Fight'][2])
def key(clip, f):
    now = sample(clip, f / FPS); hip, loc = now['hip'], now['loc']
    for e, at, rot in FEET.values():                                     # the feet turn and travel with him
        e.location = hip @ at + Vector((0, loc.y, 0)) + Vector((0, 0, now['feet'].z)); e.rotation_quaternion = hip @ rot; e.keyframe_insert('location', frame=f); e.keyframe_insert('rotation_quaternion', frame=f)
    for b, v in now.items():
        if b == 'feet': continue
        if b == 'loc': p = pb['Hips']; R = arm.data.bones['Hips'].matrix_local.to_3x3(); p.location = R.inverted() @ (v / SC); p.keyframe_insert('location', frame=f)
        else: p = pb[BONES[b]]; R = arm.data.bones[BONES[b]].matrix_local.to_3x3(); p.rotation_quaternion = (R.inverted() @ v.to_matrix() @ R).to_quaternion(); p.keyframe_insert('rotation_quaternion', frame=f)
a0, a1 = sample('Fight', 0), sample('Fight', 12.0 - 1e-7); assert all(abs(a0[b].dot(a1[b])) > .999 for b in BONES), 'the fight loop jumps'
if 'preview' in sys.argv:
    cam = bpy.data.objects.new('C', bpy.data.cameras.new('C')); S.collection.objects.link(cam); cam.location = (2.0, -5.6, 1.1); cam.rotation_euler = (math.radians(90), 0, math.radians(20)); cam.data.lens = 42; S.camera = cam
    S.render.engine = 'BLENDER_WORKBENCH'; S.display.shading.light = 'STUDIO'; S.display.shading.color_type = 'TEXTURE'; S.world = bpy.data.worlds.new('w'); S.world.color = (.6, .62, .66); S.display.shading.background_type = 'WORLD'; S.view_settings.exposure = 1.3; S.render.resolution_x = S.render.resolution_y = 380; S.render.film_transparent = False
    img = bpy.data.images.load(os.path.join(HERE, '..', 'meshy', 'sharp', 'spiralord', 'Spiralord_Meshy_color.png'))
    for m in me.data.materials:
        m.use_nodes = True; n = m.node_tree.nodes.new('ShaderNodeTexImage'); n.image = img; m.node_tree.nodes.active = n
ONLY = [c for c in CLIPS if c in sys.argv] or list(CLIPS)
if 'movie' in sys.argv:                                            # a clip to look at: blender -b -P boss_anims.py -- preview movie <Clip>; frames in out/boss/movie
    os.makedirs(os.path.join(OUT, 'movie'), exist_ok=True); S.render.resolution_x, S.render.resolution_y = 960, 540; cam.location = (2.4, -8.4, 1.5); cam.rotation_euler = (math.radians(88), 0, math.radians(16)); cam.data.lens = 62; S.world.color = (.10, .05, .22)
    bpy.ops.mesh.primitive_plane_add(size=60); g = bpy.data.materials.new('g'); g.diffuse_color = (.05, .12, .06, 1); bpy.context.object.data.materials.append(g); base = arm.location.copy()
    for clip in ONLY:
        arm.animation_data_clear(); [e.animation_data_clear() for e, _, _ in FEET.values()]; arm.animation_data_create().action = bpy.data.actions.new('m')
        for f in range(0, round(CLIPS[clip][0] * FPS)):
            key(clip, f)
            if f % 2: continue
            t = f / FPS; S.frame_set(f); u = min(1, max(0, (t - 1) / 1.42)); off = Vector((1.0 * (1 - u), 6 * (1 - u), 2.4 * 4 * u * (1 - u))) if clip == 'Enter' else Vector()      # the leap, which the game adds
            arm.location = base + off; S.render.filepath = os.path.join(OUT, 'movie', f'{clip}_{f // 2:03d}.png'); bpy.ops.render.render(write_still=True)
    sys.exit()
for clip in ONLY:
    dur, loop, keys = CLIPS[clip]; N = round(dur * FPS); arm.animation_data_clear(); [e.animation_data_clear() for e, _, _ in FEET.values()]; act = bpy.data.actions.new('A_Boss_' + clip); arm.animation_data_create().action = act
    for f in range(N + 1): key(clip, f)
    S.frame_start, S.frame_end = 0, N
    if 'preview' in sys.argv:
        for i, t in enumerate({'Enter': (0, .7, 1.0, 1.7, 2.3, 2.42, 2.9, 3.5, 3.85, 4.4), 'Fight': (0, 1.6, 3.4, 4.7, 5.03, 5.1, 5.7, 8.9, 9.25, 9.6), 'Fall': (0, .16, .5, .75, 1.35, 1.95, 2.3, 2.7, 3.3, 3.95)}[clip]):
            S.frame_set(round(t * FPS)); S.render.filepath = os.path.join(OUT, f'{clip}_{i}.png'); bpy.ops.render.render(write_still=True)
    bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); me.select_set(True); bpy.context.view_layer.objects.active = arm
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, f'A_Boss_{clip}.fbx'), use_selection=True, add_leaf_bones=False, bake_anim=True, bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, bake_anim_simplify_factor=0, mesh_smooth_type='FACE')
    lo = 9
    for f in range(0, N + 1, 6):
        S.frame_set(f); ev = me.evaluated_get(bpy.context.evaluated_depsgraph_get()); lo = min(lo, min((ev.matrix_world @ v.co).z for v in ev.data.vertices))
    print('BOSS', clip, N, 'frames, lowest point', round(lo, 3)); bpy.data.actions.remove(act)

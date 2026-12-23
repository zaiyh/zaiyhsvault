"""Spiral Lord for the boss fight, from the full Meshy model instead of the small game model (zaiyh, playtest 5: "get Spiral Lord looking better,
more details"). Players stand at his feet at 16x size, so the gold swirls, rings and cape edges have to be real shapes, not a picture.
Bones and weights copied from the game model. Vertex colours: R = gold trim, G = soft shadow, B = how bright the galaxy is there, so M_BossSkin
stays sharp on Textures LOW. blender -b -P blender/boss_mesh_hd.py -- Boss|Statue -> out/boss/SK_Spiralord<Which>.fbx"""
import bpy, os, sys
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__)); WHICH = sys.argv[-1]; SRC, TRIS = {'Boss': (('sharp', 'spiralord', 'Spiralord_Meshy_Walk.fbx'), 90000), 'Statue': (('sharp', 'spiralord', 'Spiralord_Meshy.fbx'), 45000)}[WHICH]; bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=os.path.join(HERE, '..', 'meshy', *SRC))
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); old = next(o for o in bpy.data.objects if o.type == 'MESH')
arm.data.pose_position = 'REST'                                             # the statue keeps its idle animation, the boss gets his from boss_anims.py
if WHICH == 'Boss':
    for a in list(bpy.data.actions): bpy.data.actions.remove(a)
    arm.animation_data_clear()
    for p in arm.pose.bones: p.matrix_basis.identity()
else:
    act = arm.animation_data.action; bpy.context.scene.frame_start, bpy.context.scene.frame_end = (round(v) for v in act.frame_range); print('BM idle', act.name, tuple(act.frame_range), 'fps', bpy.context.scene.render.fps)
have = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=os.path.join(HERE, '..', 'meshy', 'raw', 'spiralord', 'spiralord.fbx')); new = [o for o in bpy.data.objects if o not in have and o.type == 'MESH']
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in new]; bpy.context.view_layer.objects.active = new[0]
if len(new) > 1: bpy.ops.object.join()
raw = bpy.context.active_object; bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); bpy.context.view_layer.update()
def pts(o): a = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', a); M = np.array(o.matrix_world); return a.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
O, N = pts(old), pts(raw); print('BM old', O.min(0).round(3), O.max(0).round(3), 'raw', N.min(0).round(3), N.max(0).round(3), 'tris', len(raw.data.polygons))
s = (O.max(0) - O.min(0)) / (N.max(0) - N.min(0)); print('BM scale per axis', s.round(4)); k = float(s[2]); t = (O.max(0) + O.min(0)) / 2 - k * (N.max(0) + N.min(0)) / 2
raw.data.transform(Matrix.Translation(Vector(t)) @ Matrix.Scale(k, 4)); m = raw.modifiers.new('d', 'DECIMATE'); m.ratio = TRIS / len(raw.data.polygons); m.use_collapse_triangulate = True; bpy.ops.object.modifier_apply(modifier='d')
N = pts(raw); dg = bpy.context.evaluated_depsgraph_get(); old.data.calc_loop_triangles(); W = [Vector(p) for p in O]; T = BVHTree.FromPolygons(W, [tuple(q.vertices) for q in old.data.loop_triangles]); d = np.array([T.find_nearest(Vector(p))[3] for p in N[::7]]); H = O[:, 2].max() - O[:, 2].min(); print('BM distance to the game model, % of his height: median', round(100 * float(np.median(d)) / H, 3), '99%', round(100 * float(np.percentile(d, 99)) / H, 3))
raw.data.transform(old.matrix_world.inverted()); raw.matrix_world = old.matrix_world.copy(); [raw.vertex_groups.new(name=g.name) for g in old.vertex_groups]
q = raw.modifiers.new('w', 'DATA_TRANSFER'); q.object = old; q.use_vert_data = True; q.data_types_verts = {'VGROUP_WEIGHTS'}; q.vert_mapping = 'POLYINTERP_NEAREST'; q.layers_vgroup_select_src = 'ALL'; q.layers_vgroup_select_dst = 'NAME'; bpy.ops.object.modifier_apply(modifier='w')
bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4); bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False); bpy.ops.object.shade_smooth()
bare = sum(1 for v in raw.data.vertices if sum(g.weight for g in v.groups) < .99); print('BM points without a bone', bare); name = old.name; mat = old.data.materials[0]
raw.data.materials.clear(); raw.data.materials.append(mat); raw.parent = arm; raw.matrix_parent_inverse = old.matrix_parent_inverse.copy(); raw.matrix_world = old.matrix_world.copy(); bpy.data.objects.remove(old); raw.name = name; raw.modifiers.new('Armature', 'ARMATURE').object = arm
while len(raw.data.uv_layers) > 1: raw.data.uv_layers.remove(raw.data.uv_layers[-1])
# gold or galaxy, per point, read from the original pictures
def pic(f): im = bpy.data.images.load(os.path.join(HERE, '..', 'meshy', 'raw', 'spiralord', f)); a = np.empty(im.size[0] * im.size[1] * 4, np.float32); im.pixels.foreach_get(a); return a.reshape(im.size[1], im.size[0], 4)[..., :3]
me = raw.data; uv = np.empty(len(me.loops) * 2); me.uv_layers[0].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2) % 1; li = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', li); C, Mt = pic('spiralord.png'), pic('spiralord_metallic.png'); g = C.shape[0]; ix = (uv * (g - 1)).round().astype(int); c = C[ix[:, 1], ix[:, 0]]; mt = Mt[ix[:, 1], ix[:, 0], 0]
gold = ((c[:, 0] > c[:, 2] * 1.12) & (c[:, 0] > .42) & (mt > .28)).astype(float); lum = c.max(1); n = len(me.vertices); cnt = np.bincount(li, minlength=n).clip(1); per = lambda v: np.bincount(li, v, n) / cnt; gold, lum = per(gold), per(lum)
ed = np.empty(len(me.edges) * 2, int); me.edges.foreach_get('vertices', ed); ed = ed.reshape(-1, 2)
for _ in range(2): a = np.bincount(ed[:, 0], gold[ed[:, 1]], n) + np.bincount(ed[:, 1], gold[ed[:, 0]], n); k = np.bincount(ed.ravel(), minlength=n).clip(1); gold = .5 * gold + .5 * a / k   # crumbs away, straight borders
A = me.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER'); me.color_attributes.active_color = A; sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 32; sc.cycles.device = 'CPU'; sc.world = bpy.data.worlds.new('w'); sc.world.light_settings.distance = .22
bpy.ops.object.select_all(action='DESELECT'); raw.select_set(True); bpy.context.view_layer.objects.active = raw; bpy.ops.object.bake(type='AO', target='VERTEX_COLORS'); ao = np.empty(len(me.loops) * 4, np.float32); A.data.foreach_get('color', ao); ao = per(ao.reshape(-1, 4)[:, 0])
out = np.ones((len(me.loops), 4), np.float32); out[:, 0], out[:, 1], out[:, 2] = gold[li], ao[li], lum[li]; A.data.foreach_set('color', out.ravel()); print('BM gold share', round(float((gold > .5).mean()), 3), 'shadow', round(float(ao.mean()), 2))
arm.data.pose_position = 'POSE'; bpy.ops.object.select_all(action='DESELECT'); raw.select_set(True); arm.select_set(True); bpy.context.view_layer.objects.active = arm; bpy.ops.export_scene.fbx(filepath=os.path.join(HERE, 'out', 'boss', f'SK_Spiralord{WHICH}.fbx'), use_selection=True, add_leaf_bones=False, bake_anim=WHICH == 'Statue', bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, mesh_smooth_type='FACE', colors_type='LINEAR')
print('BM done', len(raw.data.vertices), 'points', len(raw.data.polygons), 'triangles', 'uv', [u.name for u in raw.data.uv_layers])

"""Meshy high-poly -> Fortnite game model: decimate, fresh UVs, bake colour + normal from the high-poly,
bat rig with a 48-frame bob/flap idle, FBX export, preview renders.
blender.exe -b -P meshy_to_game.py -- <raw.fbx> <raw_texture_prefix> <out_dir> <Name> [tris] [rot_deg] [bat|slime|bear]"""
import bpy, bmesh, math, os, sys
from mathutils import Vector, Quaternion

a = sys.argv[sys.argv.index('--') + 1:]
RAW, TEX, OUT, NAME = a[:4]
TRIS = int(a[4]) if len(a) > 4 else 12000
ROT = math.radians(float(a[5])) if len(a) > 5 else 0.0
KIND = a[6] if len(a) > 6 else 'bat'
H = 2.3  # model height in Blender units (same size class as the Blender-built Grinbat)
RES = 2048
os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
bpy.ops.import_scene.fbx(filepath=RAW)
meshes = [o for o in bpy.data.objects if o.type == 'MESH']
hi = meshes[0]
if len(meshes) > 1:  # e.g. Clonekin came out as two bodies: join them, or only the first was kept
    bpy.ops.object.select_all(action='DESELECT')
    for o in meshes: o.select_set(True)
    bpy.context.view_layer.objects.active = hi
    bpy.ops.object.join()
hi.name = 'high'
# bake the FBX import's parent/axis transform into the mesh first (API FBX is Y-up; the rotation below would discard it)
bpy.context.view_layer.objects.active = hi
hi.select_set(True)
bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

# normalise: feet on z=0, centred, height H, facing -Y
z0 = min((hi.matrix_world @ v.co).z for v in hi.data.vertices)
z1 = max((hi.matrix_world @ v.co).z for v in hi.data.vertices)
s = H / (z1 - z0)
hi.location = (0, 0, -z0 * s)
hi.scale = (s, s, s)
hi.rotation_euler = (0, 0, ROT)
bpy.context.view_layer.objects.active = hi
hi.select_set(True)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

# high material: use the raw PNGs explicitly (colour sRGB, normal non-colour)
m = hi.data.materials[0]
nt = m.node_tree
bsdf = nt.nodes['Principled BSDF']
col = nt.nodes.new('ShaderNodeTexImage')
col.image = bpy.data.images.load(TEX + '.png')
nt.links.new(col.outputs['Color'], bsdf.inputs['Base Color'])
nimg = nt.nodes.new('ShaderNodeTexImage')
nimg.image = bpy.data.images.load(TEX + '_normal.png')
nimg.image.colorspace_settings.name = 'Non-Color'
nmap = nt.nodes.new('ShaderNodeNormalMap')
nt.links.new(nimg.outputs['Color'], nmap.inputs['Color'])
nt.links.new(nmap.outputs['Normal'], bsdf.inputs['Normal'])

# low: decimated copy
lo = hi.copy()
lo.data = hi.data.copy()
lo.name = NAME
S.collection.objects.link(lo)
if os.environ.get('SKIN'):
    # layers of thin sheets (Plaguebeak's feathers and hat, 2026-12-22): simplifying pushes the inner side of each sheet through the outer one,
    # which shows as grey patches. SKIN=0.008 puffs the copy out by that much and melts all layers into one outer skin first.
    k = float(os.environ['SKIN']); q = lo.modifiers.new('puff', 'DISPLACE'); q.strength = k; q.mid_level = 0
    q = lo.modifiers.new('melt', 'REMESH'); q.mode = 'VOXEL'; q.voxel_size = k * .8
    bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = lo; lo.select_set(True)
    for m0 in ('puff', 'melt'): bpy.ops.object.modifier_apply(modifier=m0)
    # keep only the outside: drop closed pockets left between the layers
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='LOOSE'); bpy.ops.object.mode_set(mode='OBJECT')
    ps = sorted(bpy.context.selected_objects, key=lambda o: -len(o.data.polygons)); print('SKIN pieces', [len(o.data.polygons) for o in ps[:8]], len(ps))
    lo = ps[0]; lo.name = NAME
    for o in ps[1:]: bpy.data.objects.remove(o)
dec = lo.modifiers.new('dec', 'DECIMATE')
dec.ratio = TRIS / len(lo.data.polygons)
bpy.ops.object.select_all(action='DESELECT')
bpy.context.view_layer.objects.active = lo
lo.select_set(True)
bpy.ops.object.modifier_apply(modifier='dec')
bm = bmesh.new(); bm.from_mesh(lo.data)
bmesh.ops.triangulate(bm, faces=bm.faces[:])
bm.to_mesh(lo.data); bm.free()
print('TRIS', NAME, len(lo.data.polygons))
for p in lo.data.polygons:
    p.use_smooth = True

me = lo.data
while me.uv_layers:
    me.uv_layers.remove(me.uv_layers[0])
me.uv_layers.new(name='UVMap')
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.003)
bpy.ops.object.mode_set(mode='OBJECT')

lm = bpy.data.materials.new(NAME + '_mat')
lm.use_nodes = True
me.materials.clear()
me.materials.append(lm)
lnt = lm.node_tree
tgt = lnt.nodes.new('ShaderNodeTexImage')
lnt.nodes.active = tgt

# bake high -> low on the GPU
pr = bpy.context.preferences.addons['cycles'].preferences
for dt in ('OPTIX', 'CUDA'):
    try:
        pr.compute_device_type = dt
        pr.get_devices()
        for d in pr.devices:
            d.use = True
        break
    except TypeError:
        pass
S.render.engine = 'CYCLES'
S.cycles.device = 'GPU'
S.cycles.samples = 1
bk = S.render.bake
bk.use_selected_to_active = True
bk.cage_extrusion = 0.01
bk.max_ray_distance = 0.08
bk.margin = 8
hi.select_set(True)
lo.select_set(True)
bpy.context.view_layer.objects.active = lo


def bake(kind, fname, noncolor):
    img = bpy.data.images.new(NAME + '_' + fname, RES, RES)
    if noncolor:
        img.colorspace_settings.name = 'Non-Color'
    tgt.image = img
    if kind == 'NORMAL':
        bpy.ops.object.bake(type='NORMAL', normal_space='TANGENT')
    else:
        bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'})
    img.filepath_raw = os.path.join(OUT, NAME + '_' + fname + '.png')
    img.file_format = 'PNG'
    img.save()
    return img


cimg = bake('DIFFUSE', 'color', False)
nimg2 = bake('NORMAL', 'normal', True)

# low material for previews: colour + normal map
lb = lnt.nodes['Principled BSDF']
tgt.image = cimg
lnt.links.new(tgt.outputs['Color'], lb.inputs['Base Color'])
ln = lnt.nodes.new('ShaderNodeTexImage'); ln.image = nimg2
lnm = lnt.nodes.new('ShaderNodeNormalMap')
lnt.links.new(ln.outputs['Color'], lnm.inputs['Color'])
lnt.links.new(lnm.outputs['Normal'], lb.inputs['Normal'])
lb.inputs['Roughness'].default_value = 0.6

# rig: body bone + one bone per wing, weights fade in from the body edge
xs = [abs(v.co.x) for v in me.vertices]
W0, W1 = 0.34 * H, 0.42 * H  # wing weight ramps 0 -> 1 between these |x| (outside ears and feet)
Z0, Z1 = 0.15 * H, 0.72 * H  # and only at wing height, so ear tips and feet stay on the body bone
band = [v.co.z for v in me.vertices if W0 <= abs(v.co.x) <= W1]
zr = sum(band) / max(1, len(band))
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.object.armature_add(location=(0, 0, 0))
arm = bpy.context.object
arm.name = NAME + '_Rig'
bpy.ops.object.mode_set(mode='EDIT')
eb = arm.data.edit_bones
b = eb[0]
b.name, b.head, b.tail = 'body', (0, 0, 0.05 * H), (0, 0, 0.6 * H)
for sx, n in (((1, 'wing_R'), (-1, 'wing_L')) if KIND == 'bat' else ()):
    w = eb.new(n)
    w.head, w.tail, w.parent = (sx * W0, 0, zr), (sx * 0.4 * H, 0, zr + 0.05 * H), b
bpy.ops.object.mode_set(mode='OBJECT')
gb = lo.vertex_groups.new(name='body')
gR = lo.vertex_groups.new(name='wing_R')
gL = lo.vertex_groups.new(name='wing_L')
for v in me.vertices:
    t = min(1.0, max(0.0, (abs(v.co.x) - W0) / (W1 - W0)))
    t = t * t * (3 - 2 * t) * (Z0 < v.co.z < Z1) * (KIND == 'bat')
    gb.add([v.index], 1 - t, 'REPLACE')
    if t > 0:
        (gR if v.co.x > 0 else gL).add([v.index], t, 'REPLACE')
lo.parent = arm
lo.modifiers.new('arm', 'ARMATURE').object = arm


def wq(bn, qworld):
    R = arm.data.bones[bn].matrix_local.to_3x3()
    return (R.inverted() @ qworld.to_matrix() @ R).to_quaternion()


pb = arm.pose.bones
for p in pb:
    p.rotation_mode = 'QUATERNION'
for f, sn in zip((1, 13, 25, 37, 49), (0, 1, 0, -1, 0)):
    if KIND == 'slime':  # squish breathe
        pb['body'].scale = (1 + 0.05 * sn, 1 - 0.07 * sn, 1 + 0.05 * sn)
        pb['body'].keyframe_insert('scale', frame=f)
        continue
    if KIND == 'bear':  # creepy slow side sway
        pb['body'].rotation_quaternion = wq('body', Quaternion((0, 1, 0), 0.08 * sn))
        pb['body'].keyframe_insert('rotation_quaternion', frame=f)
        continue
    pb['body'].location = (0, 0.05 * H * sn, 0)
    pb['body'].keyframe_insert('location', frame=f)
    for sx, n in ((1, 'wing_R'), (-1, 'wing_L')):
        pb[n].rotation_quaternion = wq(n, Quaternion((0, 1, 0), -sx * 0.4 * sn))
        pb[n].keyframe_insert('rotation_quaternion', frame=f)
S.frame_start, S.frame_end = 1, 48

bpy.ops.object.select_all(action='DESELECT')
arm.select_set(True)
lo.select_set(True)
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, NAME + '.fbx'), use_selection=True, apply_unit_scale=True,
                         object_types={'ARMATURE', 'MESH'}, add_leaf_bones=False, bake_anim=True,
                         bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, path_mode='STRIP')

# previews: high (left) vs game model (right), front / side / back, plus the flap pose
lo.location.x = 0  # armature carries it
arm.location = (1.6, 0, 0)
hi.location = (-1.6, 0, 0)
S.render.engine = 'BLENDER_EEVEE'
S.render.resolution_x, S.render.resolution_y = 1280, 640
S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True
S.world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.55, 0.57, 0.62, 1)
S.world.node_tree.nodes['Background'].inputs['Strength'].default_value = 1.0
sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN'))
sun.data.energy = 3.0
sun.rotation_euler = (math.radians(50), 0, math.radians(-30))
S.collection.objects.link(sun)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
cam.data.type = 'ORTHO'
cam.data.ortho_scale = 6.6
S.collection.objects.link(cam)
S.camera = cam
for tag, yaw, frame in (('front', 0, 1), ('side', 90, 1), ('back', 180, 1), ('flap', 0, 13)):
    S.frame_set(frame)
    hi.rotation_euler.z = arm.rotation_euler.z = math.radians(-yaw)
    cam.location = (0, -8, 0.5 * H)
    cam.rotation_euler = (math.radians(90), 0, 0)
    S.render.filepath = os.path.join(OUT, 'preview_' + tag + '.png')
    bpy.ops.render.render(write_still=True)
print('DONE', NAME)

# Style test: 3 creepy-but-bright chunky monsters for the steal tycoon.
# Run: blender.exe -b -P monsters.py -- <out_dir>
# Writes <out_dir>/style_test.png (all 3 on pedestals with floating labels) and <out_dir>/fbx/<name>.fbx
import bpy, bmesh, math, sys, os, json
from mathutils import Vector, Quaternion, noise

OUT = sys.argv[sys.argv.index('--') + 1]
os.makedirs(os.path.join(OUT, 'fbx'), exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene


def hexc(h):  # sRGB hex -> linear rgb
    h = h.lstrip('#')
    return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))


_mats = {}
MATINFO = {}  # name -> linear rgb, roughness, emission; UEFN material instances are made from this
PAINT = True
def mat(name, hx, rough=0.5, emit=0.0):
    if name in _mats:
        return _mats[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    c = (*hexc(hx), 1)
    b.inputs['Base Color'].default_value = c
    b.inputs['Roughness'].default_value = rough
    if PAINT:  # base colour x painted vertex colour 'Col' (UEFN: same multiply with a VertexColor node)
        nt = m.node_tree
        vc = nt.nodes.new('ShaderNodeVertexColor')
        vc.layer_name = 'Col'
        vm = nt.nodes.new('ShaderNodeVectorMath')
        vm.operation = 'MULTIPLY'
        vm.inputs[1].default_value = c[:3]
        nt.links.new(vc.outputs['Color'], vm.inputs[0])
        nt.links.new(vm.outputs['Vector'], b.inputs['Base Color'])
    if emit:
        b.inputs['Emission Color'].default_value = c
        b.inputs['Emission Strength'].default_value = emit
    _mats[name] = m
    if PAINT:
        MATINFO[name] = {'rgb': c[:3], 'rough': rough, 'emit': emit}
    return m


def done(o, m, smooth=True):
    o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons:
            p.use_smooth = True
    return o


def sphere(loc, r, m, scale=(1, 1, 1), rot=(0, 0, 0), seg=18, rings=9):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, radius=r, location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = scale
    return done(o, m)


def cone(loc, r1, depth, m, rot=(0, 0, 0), verts=8, r2=0.0):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    return done(bpy.context.object, m, smooth=False)


def cyl(loc, r, depth, m, rot=(0, 0, 0), verts=16, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = scale
    return done(o, m, smooth=False)


def box(loc, size, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = size
    return done(o, m, smooth=False)


def join(parts, name, spotty=()):
    bpy.ops.object.select_all(action='DESELECT')
    for p in parts:
        vg = p.vertex_groups.new(name=p.get('grp', 'body'))  # skin weights: whole part to one bone
        vg.add(list(range(len(p.data.vertices))), 1.0, 'REPLACE')
        p.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    o = bpy.context.object
    o.name = name
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)  # origin = feet
    paint(o, spotty)
    return o


def paint(o, spotty):
    # painted look: darker at the feet, lighter on top, mottled spots on the body materials
    me = o.data
    zs = [v.co.z for v in me.vertices]
    z0, z1 = min(zs), max(zs)
    ca = me.color_attributes.new('Col', 'BYTE_COLOR', 'CORNER')
    for poly in me.polygons:
        sp = me.materials[poly.material_index].name in spotty
        for li in poly.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co
            k = 0.62 + 0.45 * (v.z - z0) / (z1 - z0)
            if sp:
                k *= 0.66 if noise.noise(v * 3.2) > 0.22 else 1.0  # spots, strong enough to read at game distance
                k *= 0.85 if noise.noise(v * 9 + Vector((5, 5, 5))) > 0.45 else 1.0  # small freckles
                k *= 1 + 0.08 * noise.noise(v * 8)
            k = min(k, 1.0)
            ca.data[li].color = (k, k, k, 1)


def shine(loc, r=0.045):  # painted catchlight
    return sphere(loc, r, mat('shine', '#FFFFFF', 0.1, emit=3.0), seg=10, rings=6)


def wq(arm, bn, qworld):  # world-space rotation -> pose-bone local quaternion
    R = arm.data.bones[bn].matrix_local.to_3x3()
    return (R.inverted() @ qworld.to_matrix() @ R).to_quaternion()


def bake_paint(o, name, res=1024):
    # UEFN drops the vertex-colour paint on import, so bake base colour x paint into one texture on a fresh UV atlas
    bpy.ops.object.select_all(action='DESELECT')
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    me = o.data
    while me.uv_layers:
        me.uv_layers.remove(me.uv_layers[0])
    me.uv_layers.new(name='UVMap')
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(island_margin=0.004)
    bpy.ops.object.mode_set(mode='OBJECT')
    img = bpy.data.images.new(name + '_paint', res, res)
    for m in me.materials:
        nt = m.node_tree
        n = nt.nodes.get('BakeTarget') or nt.nodes.new('ShaderNodeTexImage')
        n.name, n.image = 'BakeTarget', img
        nt.nodes.active = n
    S.render.engine = 'CYCLES'
    S.cycles.samples = 1
    bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'}, margin=6)
    img.filepath_raw = os.path.join(OUT, 'fbx', name + '_paint.png')
    img.file_format = 'PNG'
    img.save()


def rig(o, name, kind):
    # simple skeleton + 48-frame looping idle; exported with the mesh as one skeletal FBX
    bpy.ops.object.select_all(action='DESELECT')
    bpy.ops.object.armature_add(location=(0, 0, 0))
    arm = bpy.context.object
    arm.name = name + '_Rig'
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.data.edit_bones
    b = eb[0]
    b.name, b.head, b.tail = 'body', (0, 0, 0.1), (0, 0, 1.2)
    if kind == 'bat':
        for sx, n in ((1, 'wing_R'), (-1, 'wing_L')):
            w = eb.new(n)
            w.head, w.tail, w.parent = (sx * 0.75, 0.15, 1.3), (sx * 1.6, 0.15, 1.5), b
    bpy.ops.object.mode_set(mode='OBJECT')
    o.parent = arm
    o.modifiers.new('arm', 'ARMATURE').object = arm
    pb = arm.pose.bones
    for p in pb:
        p.rotation_mode = 'QUATERNION'
    for f, sn in zip((1, 13, 25, 37, 49), (0, 1, 0, -1, 0)):
        body = pb['body']
        if kind == 'slime':  # squish breathe
            body.scale = (1 + 0.06 * sn, 1 - 0.08 * sn, 1 + 0.06 * sn)
            body.keyframe_insert('scale', frame=f)
        elif kind == 'bear':  # creepy slow side sway
            body.rotation_quaternion = wq(arm, 'body', Quaternion((0, 1, 0), 0.09 * sn))
            body.keyframe_insert('rotation_quaternion', frame=f)
        else:  # bat: hover bob + wing flap
            body.location = (0, 0.12 * sn, 0)
            body.keyframe_insert('location', frame=f)
            for sx, n in ((1, 'wing_R'), (-1, 'wing_L')):
                pb[n].rotation_quaternion = wq(arm, n, Quaternion((0, 1, 0), -sx * 0.5 * sn))
                pb[n].keyframe_insert('rotation_quaternion', frame=f)
    return arm


FACE = -1  # monsters face -Y (towards camera)

# Built from the reference study (refs/MODEL-RULES.md): big bulging eyes with droopy lids, lopsided faces,
# few crooked yellow teeth + pink tongue, pear/egg bodies with stubby limbs, one odd extra feature, speckled paint.

def lid(center, r, m, close=0.45, tilt=0.0):
    """Upper eyelid: a slightly bigger sphere cut by a (tilted) plane, keeping the top part."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=r * 1.1)
    no = Vector((math.sin(tilt), 0, math.cos(tilt)))
    res = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=no * (r * 1.1 * (1 - 2 * close)),
                                 plane_no=no, clear_inner=True)
    bmesh.ops.holes_fill(bm, edges=[g for g in res['geom_cut'] if isinstance(g, bmesh.types.BMEdge)], sides=0)
    me = bpy.data.meshes.new('lid')
    bm.to_mesh(me)
    o = bpy.data.objects.new('lid', me)
    bpy.context.collection.objects.link(o)
    o.location = center
    return done(o, m)


def eye(P, c, r, sclera, iris, close=0.0, tilt=0.0, lidm=None, look=(0, 0)):
    """Bulging eye: white ball, iris + pupil on the front, catchlight, optional droopy lid."""
    x, y, z = c
    P.append(sphere(c, r, sclera, seg=28, rings=14))
    ix, iz = x + look[0] * r, z + look[1] * r
    P.append(sphere((ix, y - r * 0.82, iz), r * 0.55, iris, scale=(1, 0.42, 1)))
    P.append(sphere((ix, y - r * 0.98, iz), r * 0.26, mat('pupil', '#111111', 0.3), scale=(1, 0.4, 1)))
    P.append(shine((ix - r * 0.2, y - r * 1.04, iz + r * 0.22), r * 0.13))
    if close:
        P.append(lid(c, r, lidm, close, tilt))


def tooth(P, x, y, z, h, w=0.06, down=True):
    P.append(cone((x, y, z), w, h, mat('tooth', '#F2E6B8', 0.45), rot=(math.pi, 0, 0) if down else (0, 0, 0), verts=6, r2=w * 0.25))


# ---------- 1. GLOOP: melting one-eyed slime with an eye-stalk (Common) ----------
def gloop():
    g = mat('gloop_body', '#7BE03A', 0.25)
    gum = mat('mouth_dark', '#4A0F2A', 0.6)
    tongue = mat('tongue', '#FF6F9A', 0.35)
    white = mat('eye_white', '#FFFDF2', 0.2)
    yel = mat('iris_yellow', '#FFC21F', 0.3, emit=0.5)
    red = mat('iris_red', '#FF2A3D', 0.3, emit=1.0)
    vein = mat('vein_red', '#E0263A', 0.5)
    drool = mat('drool', '#C6FF8A', 0.1)
    P = [sphere((0, 0, 1.0), 1.0, g, scale=(0.95, 0.9, 0.95), seg=40, rings=20),  # pear: rounder top...
         sphere((0, 0, 0.45), 1.0, g, scale=(1.25, 0.95, 0.5), seg=40, rings=20)]  # ...wide melting bottom
    for i in range(7):  # drips around the base
        a = i / 7 * 2 * math.pi + 0.3
        P.append(sphere((math.cos(a) * 1.18, math.sin(a) * 1.08, 0.18), 0.22 + 0.07 * (i % 3), g, scale=(1, 1, 0.75)))
    eye(P, (-0.1, -0.7, 1.3), 0.47, white, yel, close=0.42, tilt=0.28, lidm=g, look=(0.05, -0.15))  # big droopy eye
    for a in (0.5, 2.4, 3.7):
        P.append(box((-0.1 + math.cos(a) * 0.4, -1.07, 1.3 + math.sin(a) * 0.36), (0.16, 0.02, 0.025), vein, rot=(0, -a, 0)))
    for loc, d in (((0.42, -0.05, 1.95), 0.5), ((0.55, -0.12, 2.35), 0.4)):  # bent eye-stalk
        P.append(cyl(loc, 0.07, d, g, rot=(0.25, 0.35, 0), verts=10))
    eye(P, (0.66, -0.2, 2.6), 0.17, white, red, close=0.25, tilt=-0.3, lidm=g)
    P.append(sphere((0.05, -0.86, 0.7), 0.38, gum, scale=(1.35, 0.35, 0.5), rot=(0, 0.12, 0)))  # crooked wide mouth
    for x, h in ((-0.33, 0.17), (-0.1, 0.24), (0.2, 0.13), (0.4, 0.2)):
        tooth(P, x, -0.98, 0.84 + x * 0.05, h, 0.065)
    for x, h in ((-0.18, 0.12), (0.3, 0.1)):
        tooth(P, x, -0.98, 0.55 + x * 0.05, h, 0.05, down=False)
    P.append(sphere((0.15, -0.99, 0.5), 0.14, tongue, scale=(1, 0.55, 1.7)))  # tongue hanging out
    P.append(sphere((-0.3, -0.97, 0.42), 0.06, drool, scale=(1, 1, 2.6)))
    for sx in (-1, 1):  # stubby arms
        P.append(sphere((sx * 1.05, -0.15, 0.95), 0.17, g, scale=(1, 1, 1.7), rot=(0, sx * 0.7, 0)))
    return join(P, 'Gloop', spotty={'gloop_body'})


# ---------- 2. STITCHY: big-headed ragdoll bear, one real eye peeking through a seam (Rare) ----------
def stitchy():
    f = mat('stitchy_fur', '#8A5CC8', 0.85)
    f2 = mat('stitchy_belly', '#B7A2D9', 0.85)
    patch = mat('patch_green', '#5BD36A', 0.8)
    blk = mat('button_black', '#151018', 0.3)
    thread = mat('thread', '#2A1F33', 0.8)
    stuff = mat('stuffing', '#FFF6E0', 0.9)
    gum = mat('mouth_dark', '#4A0F2A', 0.6)
    white = mat('eye_white', '#FFFDF2', 0.2)
    red = mat('iris_red', '#FF2A3D', 0.3, emit=1.0)
    P = [sphere((0, 0, 0.72), 0.7, f, scale=(1, 0.9, 1.05)),
         sphere((0, -0.48, 0.68), 0.44, f2, scale=(1, 0.35, 1.05)),
         sphere((0, 0, 1.95), 1.0, f, scale=(1.1, 0.95, 0.92), seg=40, rings=20)]  # head bigger than body
    P.append(sphere((-0.75, 0.05, 2.78), 0.33, f, scale=(1, 0.55, 1)))  # ear
    P.append(sphere((0.82, 0.08, 2.6), 0.25, f, scale=(1, 0.55, 0.75), rot=(0, 0.6, 0)))  # torn ear
    for loc, r in (((0.98, 0.0, 2.72), 0.09), ((0.9, -0.06, 2.8), 0.07), ((1.02, 0.05, 2.62), 0.06)):
        P.append(sphere(loc, r, stuff))
    # left: button eye sewn on
    P.append(cyl((-0.4, -0.88, 2.08), 0.27, 0.1, blk, rot=(math.pi / 2, 0, 0)))
    for dx, dz in ((-0.07, 0.07), (0.07, 0.07), (-0.07, -0.07), (0.07, -0.07)):
        P.append(cyl((-0.4 + dx, -0.94, 2.08 + dz), 0.035, 0.04, f2, rot=(math.pi / 2, 0, 0), verts=8))
    for r in (0.78, -0.78):
        P.append(box((-0.4, -0.96, 2.08), (0.24, 0.02, 0.025), thread, rot=(0, r, 0)))
    P.append(shine((-0.48, -0.95, 2.2), 0.05))
    # right: torn seam with a real droopy eye inside
    P.append(sphere((0.4, -0.8, 2.1), 0.32, gum, scale=(1, 0.32, 1.1)))
    eye(P, (0.4, -0.74, 2.08), 0.24, white, red, close=0.4, tilt=-0.25, lidm=f, look=(-0.1, -0.1))
    for a in range(8):
        t = a / 8 * 2 * math.pi
        P.append(box((0.4 + math.cos(t) * 0.36, -0.86, 2.1 + math.sin(t) * 0.38), (0.03, 0.03, 0.13), thread, rot=(0, -t + math.pi / 2, 0)))
    # stitched-shut grin, one tooth poking through
    P.append(sphere((0, -0.84, 1.58), 0.3, gum, scale=(1.7, 0.3, 0.32), rot=(0, -0.06, 0)))
    for i in range(8):
        P.append(box((-0.42 + i * 0.12, -0.93, 1.58 + (0.04 if i % 2 else -0.04)), (0.03, 0.04, 0.26), thread, rot=(0, 0.25 if i % 2 else -0.25, 0)))
    tooth(P, 0.22, -0.92, 1.48, 0.16, 0.055, down=False)
    for k in range(6):  # head seam
        t = 0.75 + k * 0.2
        P.append(box((0.12, -0.87 * math.cos(t), 1.95 + 0.85 * math.sin(t)), (0.2, 0.035, 0.035), thread, rot=(-t, 0, 0)))
    P.append(sphere((-0.88, 0, 0.98), 0.24, f, scale=(1, 1, 2.2), rot=(0, 0.45, 0)))  # arm
    P.append(sphere((0.92, -0.05, 0.5), 0.24, f, scale=(1, 1, 2.2), rot=(0, -0.15, 0)))  # arm hanging loose by a thread
    P.append(box((0.82, -0.05, 0.95), (0.025, 0.025, 0.3), thread))
    for sx in (-1, 1):  # feet
        P.append(sphere((sx * 0.34, -0.15, 0.14), 0.28, f, scale=(1, 1.25, 0.6)))
    P.append(sphere((-0.2, -0.66, 0.58), 0.15, gum, scale=(1.6, 0.35, 0.6)))  # belly tear
    for loc, r in (((-0.28, -0.74, 0.59), 0.07), ((-0.12, -0.75, 0.62), 0.06), ((-0.2, -0.72, 0.51), 0.05)):
        P.append(sphere(loc, r, stuff))
    P.append(cyl((0.25, -0.68, 0.9), 0.17, 0.06, patch, rot=(math.pi / 2, 0, 0.2), verts=4))
    return join(P, 'Stitchy', spotty={'stitchy_fur'})


# ---------- 3. GRINBAT: round bat with a huge grin (Epic) ----------
def wing(side, m):
    sx = 1 if side > 0 else -1
    pts = [(0.0, 0.0), (0.55, 0.55), (1.15, 0.85), (1.75, 0.6), (1.55, 0.05), (1.25, 0.2), (1.0, -0.25), (0.7, -0.05), (0.45, -0.35)]
    bm = bmesh.new()
    vs = [bm.verts.new((sx * (0.75 + x), 0.15, 1.25 + z)) for x, z in pts]
    bm.faces.new(vs if sx > 0 else list(reversed(vs)))
    me = bpy.data.meshes.new('wing')
    bm.to_mesh(me)
    o = bpy.data.objects.new('wing', me)
    bpy.context.collection.objects.link(o)
    mod = o.modifiers.new('s', 'SOLIDIFY')
    mod.thickness = 0.13
    mod.offset = 0
    bv = o.modifiers.new('b', 'BEVEL')
    bv.width, bv.segments = 0.035, 2
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier='s')
    bpy.ops.object.modifier_apply(modifier='b')
    return done(o, m, smooth=False)


def rod(a, b, r, m):
    a, b = Vector(a), Vector(b)
    d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=r, depth=d.length, location=(a + b) / 2)
    o = bpy.context.object
    o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
    return done(o, m)


def grinbat():
    b = mat('bat_body', '#43338A', 0.6)
    belly = mat('bat_belly', '#6E5BC4', 0.6)
    inner = mat('bat_inner', '#FF6FB5', 0.55)
    wingm = mat('bat_wing', '#2B2157', 0.6)
    gum = mat('mouth_dark', '#4A0F2A', 0.6)
    tongue = mat('tongue', '#FF6F9A', 0.35)
    eyey = mat('bat_eye', '#FFE14D', 0.2, emit=1.2)
    red = mat('iris_red', '#FF2A3D', 0.3, emit=1.0)
    blush = mat('blush', '#FF8FB8', 0.6)
    claw = mat('claw', '#F2E6B8', 0.4)
    P = [sphere((0, 0, 1.15), 0.9, b, scale=(0.95, 0.9, 1.12), seg=40, rings=20),  # egg body
         sphere((0, -0.52, 0.95), 0.55, belly, scale=(1, 0.3, 1.0))]
    P.append(cone((-0.48, 0, 2.35), 0.33, 1.05, b, rot=(0, 0.3, 0)))  # tall ear
    P.append(cone((-0.46, -0.1, 2.3), 0.18, 0.7, inner, rot=(0, 0.3, 0)))
    P.append(cone((0.5, 0, 2.2), 0.31, 0.7, b, rot=(0, -0.3, 0), r2=0.13))  # right ear, tip folded over
    P.append(cone((0.58, 0, 2.45), 0.13, 0.4, b, rot=(0, 1.99, 0)))
    P.append(cone((0.48, -0.1, 2.18), 0.17, 0.45, inner, rot=(0, -0.3, 0)))
    eye(P, (-0.33, -0.63, 1.58), 0.31, eyey, red, look=(0.08, -0.05))  # big wide eye
    eye(P, (0.36, -0.66, 1.6), 0.24, eyey, red, close=0.45, tilt=-0.3, lidm=b)  # smaller droopy eye
    for sx in (-1, 1):
        P.append(sphere((sx * 0.55, -0.72, 1.25), 0.11, blush, scale=(1.4, 0.4, 0.7)))
        w = wing(sx, wingm)
        w['grp'] = 'wing_R' if sx > 0 else 'wing_L'
        P.append(w)
        root = (sx * 0.75, 0.06, 1.25)
        for tx, tz in ((1.15, 0.85), (1.75, 0.6), (1.0, -0.25)):  # finger bones on the membrane
            f = rod(root, (sx * (0.75 + tx), 0.06, 1.25 + tz), 0.045, b)
            f['grp'] = w['grp']
            P.append(f)
            k = sphere((sx * (0.75 + tx), 0.06, 1.25 + tz), 0.06, mat('claw', '#F2E6B8', 0.4))
            k['grp'] = w['grp']
            P.append(k)
        P.append(sphere((sx * 0.33, -0.15, 0.15), 0.18, inner, scale=(1, 1.3, 0.6)))  # feet
        for t in (-0.09, 0, 0.09):
            P.append(cone((sx * 0.33 + t, -0.38, 0.12), 0.035, 0.12, claw, rot=(math.pi / 2, 0, 0), verts=6))
    P.append(sphere((0, -0.76, 1.05), 0.45, gum, scale=(1.3, 0.35, 0.42)))  # wide grin
    P.append(sphere((0.08, -0.82, 0.92), 0.16, tongue, scale=(1.3, 0.5, 0.6)))
    for x, h, w in ((-0.42, 0.1, 0.045), (-0.22, 0.3, 0.075), (0.05, 0.12, 0.05), (0.24, 0.27, 0.07), (0.42, 0.09, 0.04)):
        tooth(P, x, -0.88, 1.2 - abs(x) * 0.25, h, w)  # two big fangs + uneven small teeth
    for x, h in ((-0.12, 0.1), (0.32, 0.12)):
        tooth(P, x, -0.88, 0.9 + abs(x) * 0.15, h, 0.045, down=False)
    P.append(sphere((-0.24, -0.86, 0.75), 0.035, mat('drool_clear', '#D8F0FF', 0.05), scale=(1, 1, 3)))
    return join(P, 'Grinbat', spotty={'bat_body'})


S.frame_start, S.frame_end = 1, 48
mons = []
for fn, name, kind, x, rar, col, inc in ((gloop, 'Gloop', 'slime', -3.4, 'Common', '#B8B8B8', '$5/s'),
                                         (stitchy, 'Stitchy', 'bear', 0, 'Rare', '#4FA8FF', '$40/s'),
                                         (grinbat, 'Grinbat', 'bat', 3.4, 'Epic', '#C55BFF', '$250/s')):
    o = fn()
    tris = sum(len(p.vertices) - 2 for p in o.data.polygons)
    print(f'TRIS {name} {tris}')
    bake_paint(o, name)
    arm = rig(o, name, kind)
    bpy.ops.object.select_all(action='DESELECT')
    o.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'fbx', name + '.fbx'), use_selection=True, apply_unit_scale=True,
                             object_types={'ARMATURE', 'MESH'}, add_leaf_bones=False, bake_anim=True,
                             bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, colors_type='SRGB')
    arm.location = (x, 0, 0.15)
    mons.append((o, name, rar, col, inc))
PAINT = False
json.dump(MATINFO, open(os.path.join(OUT, 'fbx', 'materials.json'), 'w'), indent=1)

# ---------- preview set: grey base, pedestals with green pads, floating labels ----------
grey = mat('base_grey', '#8E9096', 0.8)
ped = mat('pedestal', '#5D6068', 0.7)
pad = mat('pad_green', '#36E05A', 0.5, emit=0.3)
box((0, 2, -0.05), (16, 12, 0.1), grey)
for o, name, rar, col, inc in mons:
    x = o.parent.location.x
    cyl((x, 0, 0.0), 1.35, 0.3, ped, verts=32)
    box((x, -1.85, 0.0), (1.6, 0.6, 0.04), pad)
    bpy.context.view_layer.update()
    top = max((o.matrix_world @ Vector(v)).z for v in o.bound_box)
    for i, (txt, c, sz) in enumerate(((name, '#FFFFFF', 0.36), (rar, col, 0.3), (inc, '#FFE14D', 0.3))):
        bpy.ops.object.text_add(location=(x, 0, top + 1.05 - i * 0.4), rotation=(math.pi / 2, 0, 0))
        t = bpy.context.object
        t.data.body = txt
        t.data.align_x = 'CENTER'
        t.data.size = sz
        t.data.extrude = 0.02
        t.data.materials.append(mat('lbl_' + txt, c, 0.4, emit=1.5))
        bpy.ops.object.text_add(location=(x, 0.03, top + 1.05 - i * 0.4), rotation=(math.pi / 2, 0, 0))
        k = bpy.context.object
        k.data.body, k.data.align_x, k.data.size, k.data.offset = txt, 'CENTER', sz, 0.025
        k.data.materials.append(mat('lbl_outline', '#111111', 0.9))

bpy.ops.object.camera_add(location=(0, -12.5, 4.2))
cam = bpy.context.object
cam.data.lens = 34
S.camera = cam
bpy.ops.object.empty_add(location=(0, 0, 2.1))
tc = cam.constraints.new('TRACK_TO')
tc.target = bpy.context.object
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), math.radians(10), math.radians(-30)))
bpy.context.object.data.energy = 3.5
bpy.context.object.data.angle = math.radians(8)
w = bpy.data.worlds.new('w')
S.world = w
w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (*hexc('#8FD3FF'), 1)
w.node_tree.nodes['Background'].inputs[1].default_value = 1.2
for eng in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try:
        S.render.engine = eng
        break
    except TypeError:
        pass
S.view_settings.view_transform = 'Standard'  # flat bright Roblox-like look, no filmic grade
S.render.resolution_x, S.render.resolution_y = 1600, 900
for f, fn in ((1, 'style_test.png'), (13, 'style_test_f13.png')):  # rest pose + idle peak
    S.frame_set(f)
    S.render.filepath = os.path.join(OUT, fn)
    bpy.ops.render.render(write_still=True)
print('DONE', S.render.filepath)

# Style test: 3 creepy-but-bright chunky monsters for the steal tycoon.
# Run: blender.exe -b -P monsters.py -- <out_dir>
# Writes <out_dir>/style_test.png (all 3 on pedestals with floating labels) and <out_dir>/fbx/<name>.fbx
import bpy, bmesh, math, sys, os
from mathutils import Vector

OUT = sys.argv[sys.argv.index('--') + 1]
os.makedirs(os.path.join(OUT, 'fbx'), exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene


def hexc(h):  # sRGB hex -> linear rgb
    h = h.lstrip('#')
    return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))


_mats = {}
def mat(name, hx, rough=0.5, emit=0.0):
    if name in _mats:
        return _mats[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    c = (*hexc(hx), 1)
    b.inputs['Base Color'].default_value = c
    b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = c
        b.inputs['Emission Strength'].default_value = emit
    _mats[name] = m
    return m


def done(o, m, smooth=True):
    o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons:
            p.use_smooth = True
    return o


def sphere(loc, r, m, scale=(1, 1, 1), rot=(0, 0, 0), seg=20, rings=10):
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


def join(parts, name, x):
    bpy.ops.object.select_all(action='DESELECT')
    for p in parts:
        p.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    o = bpy.context.object
    o.name = name
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)  # origin = feet
    o.location.x += x
    return o


FACE = -1  # monsters face -Y (towards camera)

# ---------- 1. GLOOP: one-eyed slime (Common) ----------
def gloop():
    g = mat('gloop_body', '#6FE03A', 0.25)
    dark = mat('mouth_dark', '#3B0E2E', 0.6)
    white = mat('tooth', '#FFF6E0', 0.4)
    eyew = mat('eye_white', '#FFFFFF', 0.2)
    iris = mat('iris_yellow', '#FFD21F', 0.3, emit=0.6)
    pupil = mat('pupil', '#111111', 0.3)
    vein = mat('vein_red', '#E0263A', 0.5)
    P = [sphere((0, 0, 0.85), 1.0, g, scale=(1.05, 1.0, 0.88), seg=24, rings=12)]
    for i in range(7):  # drips around the base
        a = i / 7 * 2 * math.pi + 0.3
        P.append(sphere((math.cos(a) * 0.95, math.sin(a) * 0.9, 0.22), 0.26 + 0.06 * (i % 2), g, scale=(1, 1, 0.8)))
    P.append(sphere((0.6, 0.2, 1.65), 0.22, g))  # small bubbles on top
    P.append(sphere((-0.45, 0.35, 1.7), 0.14, g))
    P.append(sphere((0, FACE * 0.62, 1.15), 0.48, eyew))  # one big eye
    P.append(sphere((0, FACE * 1.0, 1.17), 0.25, iris, scale=(1, 0.5, 1)))
    P.append(sphere((0, FACE * 1.1, 1.17), 0.11, pupil, scale=(0.55, 0.4, 1.1)))  # slit pupil
    for a in (0.6, 2.2, 3.9):
        P.append(box((math.cos(a) * 0.36, FACE * 0.96, 1.15 + math.sin(a) * 0.36), (0.16, 0.02, 0.025), vein, rot=(0, -a, 0)))
    P.append(sphere((0, FACE * 0.86, 0.5), 0.42, dark, scale=(1.25, 0.35, 0.55)))  # grin
    for i in range(6):
        x = -0.4 + i * 0.16
        P.append(cone((x, FACE * 0.97, 0.66), 0.07, 0.2, white, rot=(math.pi, 0, 0)))
    return join(P, 'Gloop', -3.4)


# ---------- 2. STITCHY: torn ragdoll bear (Rare) ----------
def stitchy():
    f = mat('stitchy_fur', '#9A63E8', 0.7)
    f2 = mat('stitchy_belly', '#C9A6FF', 0.7)
    patch = mat('patch_green', '#5BD36A', 0.7)
    blk = mat('button_black', '#151018', 0.3)
    red = mat('x_red', '#FF3B4E', 0.4, emit=0.4)
    thread = mat('thread', '#2A1F33', 0.8)
    stuff = mat('stuffing', '#FFF6E0', 0.9)
    P = [sphere((0, 0, 0.85), 0.8, f, scale=(1, 0.9, 1.05))]
    P.append(sphere((0, FACE * 0.55, 0.8), 0.48, f2, scale=(1, 0.35, 1.1)))
    P.append(sphere((0, 0, 2.0), 0.85, f, scale=(1.05, 0.95, 0.95)))  # head
    P.append(sphere((-0.62, 0.05, 2.72), 0.3, f, scale=(1, 0.6, 1)))  # ear
    P.append(sphere((0.66, 0.05, 2.62), 0.22, f, scale=(1, 0.6, 0.8)))  # torn smaller ear
    P.append(sphere((0.78, 0.0, 2.72), 0.08, stuff))  # stuffing poking out
    P.append(sphere((0.72, -0.05, 2.8), 0.07, stuff))
    P.append(sphere((-0.95, 0, 1.05), 0.26, f, scale=(1, 1, 2.3), rot=(0, 0.5, 0)))  # arms
    P.append(sphere((0.95, 0, 1.0), 0.26, f, scale=(1, 1, 2.3), rot=(0, -0.35, 0)))
    P.append(sphere((-0.38, -0.1, 0.18), 0.3, f, scale=(1, 1.2, 0.7)))  # feet
    P.append(sphere((0.38, -0.1, 0.18), 0.3, f, scale=(1, 1.2, 0.7)))
    P.append(cyl((-0.32, FACE * 0.8, 2.1), 0.21, 0.1, blk, rot=(math.pi / 2, 0, 0)))  # button eye
    for dx, dz in ((-0.06, 0.06), (0.06, 0.06), (-0.06, -0.06), (0.06, -0.06)):
        P.append(cyl((-0.32 + dx, FACE * 0.86, 2.1 + dz), 0.03, 0.04, f2, rot=(math.pi / 2, 0, 0), verts=8))
    for r in (0.7, -0.7):  # X eye
        P.append(box((0.33, FACE * 0.8, 2.12), (0.34, 0.06, 0.07), red, rot=(0, r, 0)))
    P.append(box((0, FACE * 0.82, 1.68), (0.62, 0.05, 0.04), thread, rot=(0, 0.08, 0)))  # stitched mouth
    for i in range(6):
        P.append(box((-0.26 + i * 0.105, FACE * 0.83, 1.68), (0.025, 0.05, 0.16), thread))
    P.append(cyl((0.3, FACE * 0.7, 0.95), 0.2, 0.06, patch, rot=(math.pi / 2, 0, 0.2), verts=4))  # belly patch
    for i in range(4):
        a = i * math.pi / 2 + math.pi / 4
        P.append(box((0.3 + math.cos(a) * 0.16, FACE * 0.75, 0.95 + math.sin(a) * 0.16), (0.02, 0.03, 0.09), thread, rot=(0, -a, 0)))
    return join(P, 'Stitchy', 0)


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
    mod.thickness = 0.08
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier='s')
    return done(o, m, smooth=False)


def grinbat():
    b = mat('bat_body', '#3E2F7A', 0.55)
    inner = mat('bat_inner', '#FF6FB5', 0.55)
    wingm = mat('bat_wing', '#2B2157', 0.6)
    white = mat('tooth', '#FFF6E0', 0.4)
    gum = mat('mouth_dark', '#3B0E2E', 0.6)
    eye = mat('bat_eye', '#FFE14D', 0.2, emit=2.5)
    pupil = mat('pupil', '#111111', 0.3)
    P = [sphere((0, 0, 1.2), 0.95, b, seg=24, rings=12)]
    for sx in (-1, 1):
        P.append(cone((sx * 0.5, 0, 2.2), 0.3, 0.75, b, rot=(0, sx * -0.35, 0)))  # ears
        P.append(cone((sx * 0.5, FACE * 0.08, 2.15), 0.16, 0.5, inner, rot=(0, sx * -0.35, 0)))
        P.append(sphere((sx * 0.34, FACE * 0.78, 1.55), 0.2, eye))  # glowing eyes
        P.append(sphere((sx * 0.34, FACE * 0.95, 1.55), 0.07, pupil, scale=(0.5, 0.5, 1.4)))
        P.append(wing(sx, wingm))
        P.append(sphere((sx * 0.35, -0.1, 0.25), 0.18, inner, scale=(1, 1.3, 0.6)))  # feet
    P.append(sphere((0, FACE * 0.78, 1.0), 0.5, gum, scale=(1.35, 0.4, 0.55)))  # huge grin
    for i in range(9):
        x = -0.56 + i * 0.14
        z = 1.2 - abs(x) * 0.35
        P.append(cone((x, FACE * 0.93, z), 0.06, 0.2, white, rot=(math.pi, 0, 0)))  # upper teeth
        P.append(cone((x, FACE * 0.93, z - 0.38 + abs(x) * 0.25), 0.055, 0.16, white))  # lower teeth
    return join(P, 'Grinbat', 3.4)


mons = [(gloop(), 'Gloop', 'Common', '#B8B8B8', '$5/s'),
        (stitchy(), 'Stitchy', 'Rare', '#4FA8FF', '$40/s'),
        (grinbat(), 'Grinbat', 'Epic', '#C55BFF', '$250/s')]

# export each monster before adding the preview set
for o, name, *_ in mons:
    tris = sum(len(p.vertices) - 2 for p in o.data.polygons)
    print(f'TRIS {name} {tris}')
    bpy.ops.object.select_all(action='DESELECT')
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    loc = o.location.copy()
    o.location = (0, 0, 0)
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'fbx', name + '.fbx'), use_selection=True, apply_unit_scale=True)
    o.location = loc

# ---------- preview set: grey base, pedestals with green pads, floating labels ----------
grey = mat('base_grey', '#8E9096', 0.8)
ped = mat('pedestal', '#5D6068', 0.7)
pad = mat('pad_green', '#36E05A', 0.5, emit=0.3)
box((0, 2, -0.05), (16, 12, 0.1), grey)
for o, name, rar, col, inc in mons:
    x = o.location.x
    cyl((x, 0, 0.0), 1.35, 0.3, ped, verts=32)
    box((x, -1.85, 0.0), (1.6, 0.6, 0.04), pad)
    o.location.z = 0.15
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
S.render.filepath = os.path.join(OUT, 'style_test.png')
bpy.ops.render.render(write_still=True)
print('DONE', S.render.filepath)

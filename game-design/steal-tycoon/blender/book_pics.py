"""Monster Book pictures (zaiyh 2026-12-20): every monster in every look = 22 pictures each (Normal, 12 mutations,
9 traits), 128 px, transparent, 3/4 front view. Out: <out>/T_Book_<Name>_<Look>.png. Then run book_pics_table.py.
blender.exe -b -P book_pics.py -- <steal-tycoon dir> <out dir> [Name ...]
Mutation looks copy the colours of the UEFN M_Mut_* materials (uefn/mutations_b.py + batch A); trait looks add simple
effect meshes. shortcut: these are Blender stand-ins for the in-game materials/particles; if a picture reads different
from the game, re-shoot that look in UEFN instead."""
import bpy, sys, os, math, random
from mathutils import Vector

A = sys.argv[sys.argv.index('--') + 1:]
ROOT, OUT = A[0], A[1]
ONLY = set(A[2:])
os.makedirs(OUT, exist_ok=True)

# Book card order = MonsterNames in verse/jar_roll.verse, read from there so it can never drift.
import re
_src = open(os.path.join(ROOT, 'verse', 'jar_roll.verse'), encoding='utf-8').read()
_blk = _src[_src.index('MonsterNames:[]string = array{'):]
NAMES = re.findall(r'"([^"]+)"', _blk[:_blk.index('}')])
# name: (body tint, how much tint replaces the texture 0..1, rim glow colour, rim strength, metallic, roughness)
MUT = {
    "Radiant": ((1.0, 0.7, 0.22), 0.75, (1.6, 1.0, 0.2), 1.0, 0.6, 0.2),
    "Toxic":   ((0.25, 1.0, 0.15), 0.6, (0.4, 2.0, 0.2), 1.0, 0.0, 0.35),
    "Frozen":  ((0.6, 0.85, 1.0), 0.7, (0.6, 1.2, 2.0), 0.8, 0.1, 0.1),
    "Molten":  ((0.25, 0.05, 0.02), 0.8, (3.0, 0.8, 0.1), 1.6, 0.0, 0.6),
    "Shadow":  ((0.05, 0.03, 0.08), 0.85, (0.5, 0.1, 0.9), 0.9, 0.0, 0.7),
    "Ghost":   ((0.75, 0.9, 1.0), 0.65, (0.8, 1.2, 1.6), 1.2, 0.0, 0.3),
    "Cosmic":  ((0.06, 0.015, 0.12), 0.85, (0.4, 0.25, 1.4), 1.2, 0.0, 0.25),
    "Glitch":  ((0.18, 0.4, 0.25), 0.6, (0.0, 1.0, 0.85), 1.0, 0.0, 0.4),
    "Prism":   ((1.0, 1.0, 1.0), 0.0, (1.5, 0.6, 1.8), 1.4, 0.3, 0.1),
    "Candy":   ((1.0, 0.45, 0.75), 0.6, (0.5, 0.25, 0.5), 0.8, 0.0, 0.12),
    "Diamond": ((0.8, 0.95, 1.0), 0.75, (1.4, 1.8, 2.0), 1.0, 0.9, 0.05),
    "Crimson": ((0.12, 0.02, 0.02), 0.8, (1.5, 0.05, 0.1), 1.2, 0.0, 0.5),
}
TRAITS = ["Crowned", "Sparkly", "Bubbling", "Haunted", "Electrified", "Burning", "Starry", "Giant", "Demon"]
LOOKS = ["Normal"] + list(MUT) + TRAITS   # 22, same order as the book pages

def emit_mat(name, col, strength, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Emission Color'].default_value = (*col, 1)
    b.inputs['Emission Strength'].default_value = strength
    b.inputs['Alpha'].default_value = alpha
    return m

def mut_mat(src, look):
    """Copy of the monster's material with the mutation's tint, rim glow, metal and roughness."""
    tint, amt, rim, rs, metal, rough = MUT[look]
    m = src.copy(); m.name = f'{src.name}_{look}'
    nt = m.node_tree; n = nt.nodes; L = nt.links
    b = next(x for x in n if x.type == 'BSDF_PRINCIPLED')
    tex = next((x for x in n if x.type == 'TEX_IMAGE' and any(l.to_socket == b.inputs['Base Color'] for l in x.outputs['Color'].links)), None)
    mix = n.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MIX'
    mix.inputs['Factor'].default_value = amt
    if tex:
        bw = n.new('ShaderNodeRGBToBW'); L.new(tex.outputs['Color'], bw.inputs['Color'])
        L.new(tex.outputs['Color'], mix.inputs['A'])
        tm = n.new('ShaderNodeMix'); tm.data_type = 'RGBA'; tm.blend_type = 'MULTIPLY'; tm.inputs['Factor'].default_value = 1.0
        L.new(bw.outputs['Val'], tm.inputs['A']); tm.inputs['B'].default_value = (*tint, 1)
        L.new(tm.outputs['Result'], mix.inputs['B'])
    else:
        mix.inputs['A'].default_value = (0.5, 0.5, 0.5, 1); mix.inputs['B'].default_value = (*tint, 1)
    L.new(mix.outputs['Result'], b.inputs['Base Color'])
    lw = n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.35
    rm = n.new('ShaderNodeMix'); rm.data_type = 'RGBA'; rm.inputs['A'].default_value = (0, 0, 0, 1); rm.inputs['B'].default_value = (*rim, 1)
    L.new(lw.outputs['Facing'], rm.inputs['Factor'])
    L.new(rm.outputs['Result'], b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value = rs
    b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    if look == "Prism":   # rainbow by height
        sep = n.new('ShaderNodeTexCoord'); ramp = n.new('ShaderNodeValToRGB'); xyz = n.new('ShaderNodeSeparateXYZ')
        L.new(sep.outputs['Generated'], xyz.inputs['Vector']); L.new(xyz.outputs['Z'], ramp.inputs['Fac'])
        cr = ramp.color_ramp; cr.elements[0].color = (1, 0.1, 0.1, 1); cr.elements[1].color = (0.6, 0.1, 1, 1)
        for p, c in ((0.25, (1, 0.8, 0.1, 1)), (0.5, (0.1, 1, 0.3, 1)), (0.75, (0.1, 0.5, 1, 1))): e = cr.elements.new(p); e.color = c
        L.new(ramp.outputs['Color'], mix.inputs['B']); mix.inputs['Factor'].default_value = 0.7
    if look in ("Ghost",):
        b.inputs['Alpha'].default_value = 0.6
    return m

def add_obj(o, mat, fx):
    o.data.materials.append(mat); fx.append(o); return o

def trait_fx(look, lo, hi):
    """Effect meshes around a monster spanning bounding box lo..hi. Returns the objects (removed after the shot)."""
    fx = []; c = (lo + hi) / 2; sz = hi - lo; top = hi.z; r = max(sz.x, sz.y) / 2; rnd = random.Random(look)
    gold, red = emit_mat('fx_gold', (1.0, 0.75, 0.15), 1.5), emit_mat('fx_red', (1.0, 0.03, 0.02), 6.0, 0.35)
    if look == "Crowned":
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=r * 0.35, depth=sz.z * 0.12, location=(c.x, c.y, top + sz.z * 0.06))
        add_obj(bpy.context.active_object, gold, fx)
        for i in range(5):
            a = i / 5 * math.tau
            bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=r * 0.09, depth=sz.z * 0.14, location=(c.x + math.cos(a) * r * 0.3, c.y + math.sin(a) * r * 0.3, top + sz.z * 0.17))
            add_obj(bpy.context.active_object, gold, fx)
    elif look in ("Sparkly", "Starry"):
        col = (1.0, 1.0, 0.9) if look == "Sparkly" else (1.0, 0.85, 0.2)
        m = emit_mat('fx_' + look, col, 12.0)
        for i in range(14):
            p = Vector((c.x + rnd.uniform(-1, 1) * r * 1.2, c.y + rnd.uniform(-1, 1) * r * 1.2, lo.z + rnd.uniform(0.1, 1.15) * sz.z))
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=sz.z * (0.03 if look == "Sparkly" else 0.045), location=p)
            o = add_obj(bpy.context.active_object, m, fx)
            if look == "Starry": o.scale = (1, 1, 0.25); o.rotation_euler = (math.pi / 2, 0, rnd.uniform(0, 3))
    elif look == "Bubbling":
        m = emit_mat('fx_bub', (0.4, 1.0, 0.5), 1.0, 0.45)
        for i in range(10):
            p = Vector((c.x + rnd.uniform(-1, 1) * r, c.y + rnd.uniform(-1, 1) * r, top + rnd.uniform(-0.3, 0.35) * sz.z))
            bpy.ops.mesh.primitive_uv_sphere_add(radius=sz.z * rnd.uniform(0.04, 0.09), location=p)
            add_obj(bpy.context.active_object, m, fx)
    elif look == "Haunted":
        m = emit_mat('fx_ghost', (0.7, 0.85, 1.0), 2.5, 0.4)
        for i in range(5):
            a = i / 5 * math.tau
            bpy.ops.mesh.primitive_uv_sphere_add(radius=sz.z * 0.1, location=(c.x + math.cos(a) * r * 1.1, c.y + math.sin(a) * r * 1.1, lo.z + sz.z * rnd.uniform(0.3, 0.9)))
            o = add_obj(bpy.context.active_object, m, fx); o.scale = (0.6, 0.6, 1.8)
    elif look == "Electrified":
        m = emit_mat('fx_zap', (0.4, 0.8, 1.0), 15.0)
        for k in range(4):
            a = k / 4 * math.tau + 0.4; pts = []
            for j in range(6):
                pts.append((c.x + math.cos(a) * r * (0.9 + rnd.uniform(-0.15, 0.15)), c.y + math.sin(a) * r * 0.9 + rnd.uniform(-0.1, 0.1) * r, lo.z + j / 5 * sz.z * 1.05))
            cu = bpy.data.curves.new('zap', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = sz.z * 0.012
            sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
            for i, p in enumerate(pts): sp.points[i].co = (*p, 1)
            o = bpy.data.objects.new('zap', cu); bpy.context.collection.objects.link(o); add_obj(o, m, fx)
    elif look == "Burning":
        m = emit_mat('fx_fire', (1.0, 0.35, 0.05), 10.0, 0.85)
        for i in range(9):
            a = i / 9 * math.tau
            h = sz.z * rnd.uniform(0.25, 0.5)
            bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=r * 0.18, depth=h, location=(c.x + math.cos(a) * r * 0.85, c.y + math.sin(a) * r * 0.85, lo.z + h / 2))
            add_obj(bpy.context.active_object, m, fx)
    elif look == "Giant":
        m = emit_mat('fx_dust', (0.85, 0.8, 0.7), 0.3, 0.6)
        bpy.ops.mesh.primitive_torus_add(major_radius=r * 1.25, minor_radius=r * 0.12, location=(c.x, c.y, lo.z + r * 0.05))
        add_obj(bpy.context.active_object, m, fx)
    elif look == "Demon":
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=c)
        o = add_obj(bpy.context.active_object, red, fx); o.scale = (r * 1.35, r * 1.35, sz.z * 0.68)
        # shortcut: no glowing eyes in the picture (eye spots differ per model); the red aura carries the look
    return fx

def setup_scene():
    s = bpy.context.scene
    try: s.render.engine = 'BLENDER_EEVEE'
    except TypeError: s.render.engine = 'BLENDER_EEVEE_NEXT'
    s.render.resolution_x = s.render.resolution_y = 128
    s.render.film_transparent = True
    s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
    s.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new('w'); w.use_nodes = True; s.world = w
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.5, 0.5, 0.55, 1)
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6
    for rot, e in (((50, 0, 30), 3.0), ((60, 0, 210), 1.2)):
        l = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); l.data.energy = e
        l.rotation_euler = [math.radians(v) for v in rot]; s.collection.objects.link(l)
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); cam.data.type = 'ORTHO'
    s.collection.objects.link(cam); s.camera = cam
    return s, cam

def shoot(name, s, cam):
    path = os.path.join(ROOT, 'meshy', 'game', name.replace(' ', '').lower(), name.replace(' ', '') + '_Meshy.fbx')
    sharp = path.replace(f'{os.sep}game{os.sep}', f'{os.sep}sharp{os.sep}')   # the version the game uses
    if os.path.exists(sharp): path = sharp
    if not os.path.exists(path):
        print('SKIP', name, '(no game model yet)'); return 0
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    mons = [o for o in bpy.data.objects if o not in before]
    meshes = [o for o in mons if o.type == 'MESH']
    pts = [o.matrix_world @ Vector(v) for o in meshes for v in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    c, sz = (lo + hi) / 2, (hi - lo).length
    # Meshy faces -Y: camera in front, a bit to the side and above
    d = Vector((0.55, -1.0, 0.45)).normalized()
    cam.location = c + d * sz * 2; cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    cam.data.ortho_scale = sz * 1.05
    orig = {o: [sl.material for sl in o.material_slots] for o in meshes}
    n = 0
    for look in LOOKS:
        for o in meshes:
            for i, m in enumerate(orig[o]):
                o.material_slots[i].material = mut_mat(m, look) if (look in MUT and m) else m
        fx = trait_fx(look, lo, hi) if look in TRAITS else []
        if look == "Giant": cam.data.ortho_scale = sz * 0.9   # fills more of the card
        s.render.filepath = os.path.join(OUT, f"T_Book_{name.replace(' ', '')}_{look}.png")
        bpy.ops.render.render(write_still=True); n += 1
        cam.data.ortho_scale = sz * 1.05
        for o in fx: bpy.data.objects.remove(o, do_unlink=True)
    for o in mons: bpy.data.objects.remove(o, do_unlink=True)
    for m in list(bpy.data.materials):
        if m.users == 0: bpy.data.materials.remove(m)
    print('DONE', name, n); return n

bpy.ops.wm.read_factory_settings(use_empty=True)
s, cam = setup_scene()
total = sum(shoot(n, s, cam) for n in NAMES if not ONLY or n in ONLY)
print('BOOK PICS', total, 'of', len(NAMES) * len(LOOKS))

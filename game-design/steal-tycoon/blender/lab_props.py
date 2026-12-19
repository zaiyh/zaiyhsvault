"""Monster Lab hero props, built headless (metres; FBX -> UE x100 cm). One FBX per prop + a preview sheet.
blender.exe -b -P lab_props.py -- <out_dir>
Pivots: bottom-centre at (0,0,0) unless noted. Material slots match lab_pod: Shell, Trim, Accent, Glow, Floor.
  SM_SpecimenPlinth  1.6 dia, 0.55 tall, glass-ring glow; a monster stands on top (top z = 0.55)
  SM_CollectPad      1.1 x 0.8 x 0.06 rounded pad with a coin emblem (Glow) - "Collect $X" text floats above via Verse
  SM_LockPad         1.5 dia x 0.08 disc with a padlock emblem
  SM_ConveyorSeg     8.0 wide x 10.24 long slime conveyor segment, hazard rails; pivot = start edge centre, runs +X
  SM_TheMachine      10 x 10 footprint dispenser tower, output chute faces +X; pivot = footprint centre
  SM_LaserFrame      door insert 4.2 x 3.7 arch frame with emitters; bars are separate (SM_LaserBar 0.08 x 0.08 x 3.6)
"""
import bpy, bmesh, sys, os, math
from mathutils import Vector

OUT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else os.path.dirname(__file__)
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
MATS = {}
def mat(name, rgb, emit=0.0):
    m = bpy.data.materials.new(name); m.diffuse_color = (*rgb, 1); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*rgb, 1)
    if emit: b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = emit
    MATS[name] = m
mat('Shell', (0.86, 0.88, 0.90)); mat('Trim', (0.16, 0.18, 0.21)); mat('Accent', (0.10, 0.75, 0.30))
mat('Glow', (0.2, 1.0, 0.55), 4.0); mat('Floor', (0.30, 0.32, 0.35)); mat('Hazard', (0.95, 0.75, 0.05)); mat('Slime', (0.1, 0.8, 0.2))

def link(o, m): o.data.materials.append(MATS[m]); return o
def cyl(r, z0, z1, m, seg=48, x=0, y=0):
    bpy.ops.mesh.primitive_cylinder_add(vertices=seg, radius=r, depth=z1 - z0, location=(x, y, (z0 + z1) / 2))
    return link(bpy.context.active_object, m)
def box(x0, x1, y0, y1, z0, z1, m, r=0.0, axis='Z'):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector(((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.y * (y1 - y0), (z0 + z1) / 2 + v.co.z * (z1 - z0)))
    if r:
        ax = 'XYZ'.index(axis); es = [e for e in bm.edges if abs((e.verts[0].co - e.verts[1].co)[ax]) > 1e-4]
        bmesh.ops.bevel(bm, geom=es, offset=r, segments=6, affect='EDGES', profile=0.5, clamp_overlap=True)
    me = bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('b', me); sc.collection.objects.link(o); return link(o, m)
def diff(t, c):
    md = t.modifiers.new('b', 'BOOLEAN'); md.object = c; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'
    bpy.context.view_layer.objects.active = t; bpy.ops.object.modifier_apply(modifier=md.name); bpy.data.objects.remove(c, do_unlink=True)
def tube(r_out, r_in, z0, z1, m, x=0, y=0):
    o = cyl(r_out, z0, z1, m, x=x, y=y); diff(o, cyl(r_in, z0 - 1, z1 + 1, m, x=x, y=y)); return o

def finish(name, parts):
    for o in bpy.data.objects: o.select_set(o in parts)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join()
    o = bpy.context.active_object; o.name = name
    bpy.ops.object.material_slot_remove_unused()
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=0.0005)
    bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
    bm = bmesh.new(); bm.from_mesh(o.data); uv = bm.loops.layers.uv.verify()
    for f in bm.faces:             # planar UVs in metres along the dominant axis
        ax = max(range(3), key=lambda k: abs(f.normal[k]))
        for l in f.loops:
            c = l.vert.co; l[uv].uv = (c.y, c.z) if ax == 0 else (c.x, c.z) if ax == 1 else (c.x, c.y)
    bm.to_mesh(o.data); bm.free()
    tr = o.modifiers.new('tri', 'TRIANGULATE'); tr.quad_method = 'BEAUTY'; tr.ngon_method = 'BEAUTY'   # UE mis-fills concave boolean n-gons
    bpy.ops.object.modifier_apply(modifier='tri')
    es = o.modifiers.new('es', 'EDGE_SPLIT'); es.split_angle = math.radians(30)
    bpy.ops.object.modifier_apply(modifier='es'); bpy.ops.object.shade_smooth()
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, name + '.fbx'), use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False)
    print('PROP', name, 'tris', sum(len(p.vertices) - 2 for p in o.data.polygons), [m.name for m in o.data.materials if m])
    return o

made = []
# ---- specimen plinth
p = [cyl(0.80, 0.00, 0.12, 'Trim'), cyl(0.72, 0.12, 0.42, 'Shell'), tube(0.74, 0.70, 0.28, 0.34, 'Glow'),
     cyl(0.78, 0.42, 0.50, 'Trim'), cyl(0.70, 0.50, 0.55, 'Floor'), tube(0.70, 0.64, 0.55, 0.62, 'Glow')]
for a in range(4):   # four little clamp feet
    ang = a * math.pi / 2 + math.pi / 4
    p.append(box(-0.09, 0.09, -0.09, 0.09, 0.0, 0.46, 'Accent', 0.03))
    p[-1].location = (0.76 * math.cos(ang), 0.76 * math.sin(ang), 0)
    bpy.context.view_layer.objects.active = p[-1]; p[-1].select_set(True); bpy.ops.object.transform_apply(location=True)
made.append(finish('SM_SpecimenPlinth', p))

# ---- collect pad (rounded, coin emblem)
p = [box(-0.55, 0.55, -0.40, 0.40, 0.0, 0.04, 'Trim', 0.18), box(-0.49, 0.49, -0.34, 0.34, 0.04, 0.06, 'Accent', 0.14),
     tube(0.22, 0.17, 0.06, 0.075, 'Glow'), box(-0.03, 0.03, -0.12, 0.12, 0.06, 0.075, 'Glow')]
made.append(finish('SM_CollectPad', p))

# ---- lock pad (disc + padlock emblem)
p = [cyl(0.75, 0.0, 0.05, 'Trim'), cyl(0.66, 0.05, 0.07, 'Shell'), tube(0.70, 0.66, 0.05, 0.08, 'Glow'),
     box(-0.20, 0.20, -0.15, 0.10, 0.07, 0.085, 'Glow', 0.04)]
sh = tube(0.14, 0.09, 0.07, 0.085, 'Glow', y=0.12); diff(sh, box(-0.3, 0.3, -0.3, 0.12, -1, 1, 'Glow')); p.append(sh)
made.append(finish('SM_LockPad', p))

# ---- conveyor segment: slime bed between hazard rails; runs +X from x=0 to 10.24
L = 10.24
p = [box(0, L, -4.05, 4.05, 0.0, 0.08, 'Trim'),                   # base slab
     box(0, L, -3.62, 3.62, 0.08, 0.20, 'Slime')]                  # slime bed (scrolling slime material in UE)
for sy in (-1, 1):
    y0, y1 = sorted((sy * 3.62, sy * 4.05))
    p.append(box(0, L, y0, y1, 0.0, 0.55, 'Trim', 0.06, 'X'))                       # side skirt
    p.append(box(0, L, y0 - 0.06, y1 + 0.06, 0.55, 0.63, 'Shell', 0.04, 'X'))       # rail cap
    gy = sy * 3.60; p.append(box(0, L, gy - 0.02, gy + 0.02, 0.30, 0.40, 'Glow'))  # inner light strip
    for k in range(20):                                                             # hazard stripes on the cap
        x = 0.1 + k * 0.512; p.append(box(x, x + 0.25, y0, y1, 0.63, 0.645, 'Hazard'))
    oy = sy * 4.07
    for k in range(11):                                                             # outer ribs + bolts
        x = min(max(k * 1.024, 0.06), L - 0.06)
        p.append(box(x - 0.05, x + 0.05, min(oy, oy + sy * 0.05), max(oy, oy + sy * 0.05), 0.05, 0.52, 'Shell'))
    for k in range(10):
        bo = cyl(0.035, 0, 0.04, 'Shell', seg=10); bo.rotation_euler = (math.pi / 2, 0, 0); bo.location = (0.512 + k * 1.024, oy + sy * 0.02, 0.45)
        bpy.context.view_layer.objects.active = bo; bo.select_set(True); bpy.ops.object.transform_apply(location=True, rotation=True); p.append(bo)
for k in range(6):                                                                  # slime lumps
    x, y = 0.9 + k * 1.7, (-2.2, 1.4, -0.4, 2.6, -2.8, 0.9)[k]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=0.35, location=(x, y, 0.20))
    lu = bpy.context.active_object; lu.scale = (1.6, 1.0, 0.25); bpy.ops.object.transform_apply(scale=True); lu.data.materials.append(MATS['Slime']); p.append(lu)
made.append(finish('SM_ConveyorSeg', p))

# ---- lane tile: 3.0 wide (x) x 2.0 long (y); repeat along +Y toward a lab door; arrow points +Y
p = [box(-1.30, 1.30, 0, 2.0, 0.0, 0.06, 'Floor')]
for sx in (-1, 1):
    x0, x1 = sorted((sx * 1.30, sx * 1.52))
    p.append(box(x0, x1, 0, 2.0, 0.0, 0.15, 'Trim', 0.04, 'Y'))
    gx = sx * 1.41; p.append(box(gx - 0.04, gx + 0.04, 0, 2.0, 0.15, 0.16, 'Glow'))
for sx in (-1, 1):                                                                  # chevron arrow
    ar = box(-0.07, 0.07, -0.45, 0.45, 0.06, 0.075, 'Accent'); ar.rotation_euler = (0, 0, sx * math.radians(50)); ar.location = (sx * 0.33, 1.0, 0)
    bpy.context.view_layer.objects.active = ar; ar.select_set(True); bpy.ops.object.transform_apply(location=True, rotation=True); p.append(ar)
p.append(box(-1.30, 1.30, 1.97, 2.0, 0.06, 0.065, 'Trim'))                           # tile seam
made.append(finish('SM_LaneTile', p))

# ---- The Machine: tower + jar tank + pipes + chute toward +X
p = [box(-5, 5, -5, 5, 0, 0.6, 'Trim', 0.6), box(-4.2, 4.2, -4.2, 4.2, 0.6, 5.5, 'Shell', 1.2),
     box(-4.4, 4.4, -4.4, 4.4, 2.8, 3.3, 'Accent', 1.3), box(-4.3, 4.3, -4.3, 4.3, 5.5, 6.0, 'Trim', 1.25)]
p.append(tube(2.3, 2.1, 6.0, 10.5, 'Trim')); p.append(cyl(2.1, 6.0, 10.3, 'Glow'))           # big glass tank of glowing goo
p.append(cyl(2.5, 10.3, 10.9, 'Trim')); p.append(cyl(1.2, 10.9, 12.0, 'Shell'))
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1.2, location=(0, 0, 12.0))
dome = link(bpy.context.active_object, 'Glow'); diff(dome, box(-2, 2, -2, 2, 10, 12.0, 'Glow')); p.append(dome)
for k in range(4):                                                  # ribs on the tank
    a = k * math.pi / 2; c = box(-0.15, 0.15, -0.15, 0.15, 6.0, 10.3, 'Trim', 0.05); c.location = (2.3 * math.cos(a), 2.3 * math.sin(a), 0)
    bpy.context.view_layer.objects.active = c; c.select_set(True); bpy.ops.object.transform_apply(location=True); p.append(c)
p.append(box(4.0, 6.2, -2.0, 2.0, 0.6, 1.4, 'Trim', 0.3, 'X'))                                 # output chute block
p.append(box(4.2, 6.3, -1.7, 1.7, 0.9, 3.9, 'Shell', 0.8, 'X'))                                  # chute housing
p.append(box(6.28, 6.33, -1.52, 1.52, 1.0, 3.8, 'Glow', 0.7, 'X'))                               # glowing mouth rim
p.append(box(6.33, 6.38, -1.32, 1.32, 1.1, 3.6, 'Trim', 0.6, 'X'))                               # dark mouth
for k in range(5): p.append(box(6.38, 6.42, -1.1 + k * 0.55, -1.0 + k * 0.55, 1.2, 3.5, 'Shell'))   # mouth flaps
for y in (-3.0, 3.0):                                               # side pipes up into the tank
    pp = cyl(0.35, 0.6, 7.5, 'Accent', seg=24, x=3.2, y=y); p.append(pp)
    hb = box(1.9, 3.5, y - 0.3, y + 0.3, 7.2, 7.8, 'Accent', 0.25, 'X'); p.append(hb)
for x, y in ((-3.6, -3.6), (-3.6, 3.6)):                            # warning beacons
    p.append(cyl(0.25, 6.0, 6.3, 'Trim', x=x, y=y)); p.append(cyl(0.2, 6.3, 6.7, 'Hazard', x=x, y=y))
made.append(finish('SM_TheMachine', p))

# ---- laser door frame + bar
fr = box(-2.35, 2.35, -0.25, 0.25, 0.0, 3.95, 'Trim', 1.3, 'Y')
diff(fr, box(-2.05, 2.05, -1, 1, -0.5, 3.65, 'Trim', 1.1, 'Y')); p = [fr]
for x in [-1.8 + 0.4 * k for k in range(10)]:
    p.append(box(x - 0.08, x + 0.08, -0.3, 0.3, 0.0, 0.18, 'Glow'))
made.append(finish('SM_LaserFrame', p))
made.append(finish('SM_LaserBar', [box(-0.04, 0.04, -0.04, 0.04, 0.0, 3.6, 'Glow')]))

# ---- preview: all props in a row
sc.render.engine = 'BLENDER_WORKBENCH'; sc.display.shading.color_type = 'MATERIAL'; sc.display.shading.light = 'STUDIO'
sc.display.shading.show_cavity = True; sc.display.shading.show_shadows = True
sc.render.resolution_x, sc.render.resolution_y = 1024, 512
xs = {'SM_LaneTile': 8, 'SM_SpecimenPlinth': -8, 'SM_CollectPad': -6, 'SM_LockPad': -4.2, 'SM_LaserFrame': -0.5, 'SM_LaserBar': 2.0, 'SM_ConveyorSeg': 3.5, 'SM_TheMachine': -16}
for o in made: o.location.x += xs[o.name]; o.location.y += (6 if o.name == 'SM_ConveyorSeg' else 0)
bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0)); g = bpy.context.active_object
gm = bpy.data.materials.new('G'); gm.diffuse_color = (0.35, 0.6, 0.3, 1); g.data.materials.append(gm)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (-4, -26, 12); cam.data.lens = 30
cam.rotation_euler = (Vector((-5, 2, 3)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
sc.render.filepath = os.path.join(OUT, 'props_preview.png'); bpy.ops.render.render(write_still=True)
cam.location = (-6.5, -3.0, 1.6); cam.data.lens = 28
cam.rotation_euler = (Vector((-6.5, 0, 0.2)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
sc.render.filepath = os.path.join(OUT, 'props_closeup.png'); bpy.ops.render.render(write_still=True)
print('PROPS done')

"""Hooded ghost cloak render for the CLOAK bar icon (zaiyh 2026-12-22). Look: the toon tiles in ui/hotbar.
blender.exe -b -P ghost_cloak_icon.py -- <full path of out.png>  -> then ui/make_slap_icon.py <out.png> Cloak CLOAK 190,165,255 92,60,190 150"""
import bpy, bmesh, math, os, sys
from mathutils import Vector
OUT = os.path.abspath(sys.argv[sys.argv.index('--') + 1])
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = 48
def mat(name, rgb, emit=0.0, rough=0.55):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = emit; return m
CLOTH, DARK, EYE, GOLD = mat('cloth', (0.80, 0.84, 1.0)), mat('dark', (0.035, 0.02, 0.09), rough=0.9), mat('eye', (0.25, 1.0, 0.75), 4.0), mat('gold', (1.0, 0.62, 0.08), rough=0.3)
# the cloak: rings from the hem to the hood tip; folds grow toward the hem, which flicks to the side and floats like a ghost's tail
ROWS = [(-1.0, .78, .17), (-.8, .74, .13), (-.5, .64, .085), (-.2, .53, .05), (.05, .43, .025), (.2, .37, .0), (.3, .42, .0), (.48, .50, .0), (.68, .50, .0), (.86, .42, .0), (1.0, .28, .0), (1.1, .13, .0), (1.17, .03, .0)]
N = 72; bm = bmesh.new(); rings = []
for z, r, fold in ROWS:
    ring = []
    for i in range(N):
        t = 2 * math.pi * i / N; low = max(0.0, -z)
        rr = r + fold * math.cos(8 * t + 0.6)
        ring.append(bm.verts.new((rr * math.cos(t) + 0.30 * low ** 2 + 0.10 * max(0, z - .8), rr * .86 * math.sin(t) + (0.16 * max(0, z - .75)), z - (0.16 * low ** 3) * math.cos(8 * t + 0.6))))
    rings.append(ring)
for a, b in zip(rings, rings[1:]):
    for i in range(N): bm.faces.new((a[i], a[(i + 1) % N], b[(i + 1) % N], b[i]))
bm.faces.new(rings[-1])
def reg(name, m, *mods):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); me.materials.append(m); o = bpy.data.objects.new(name, me); S.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    return o
cloak = reg('cloak', CLOTH); s = cloak.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 2
def ball(m, r, at, sc, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=r, location=at, rotation=rot); o = bpy.context.object; o.scale = sc; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
ball(DARK, .36, (0, -.27, .60), (1, .62, 1.04))   # the empty hood
bpy.ops.mesh.primitive_torus_add(major_radius=.37, minor_radius=.065, major_segments=64, location=(0, -.36, .60), rotation=(math.pi / 2, 0, 0)); o = bpy.context.object; o.scale = (1, 1.04, 1); o.data.materials.append(CLOTH); bpy.ops.object.shade_smooth()   # hood rim
for sx in (-1, 1): ball(EYE, .085, (sx * .135, -.485, .63), (.85, .4, 1.25), (0, sx * -.28, 0))
ball(GOLD, .105, (0, -.43, .17), (1, .6, 1))   # clasp
S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; bg = S.world.node_tree.nodes['Background']; bg.inputs[0].default_value = (.62, .58, .95, 1); bg.inputs[1].default_value = .55
for rot, e in (((52, 0, -32), 3.2), ((70, 0, 150), 2.0)):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.angle = .15; q = bpy.data.objects.new('s', l); S.collection.objects.link(q); q.rotation_euler = [math.radians(v) for v in rot]
c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); S.collection.objects.link(c); S.camera = c; c.data.lens = 70
c.location = (1.1, -6.2, .75); c.rotation_euler = (Vector((.08, 0, .02)) - c.location).to_track_quat('-Z', 'Y').to_euler()
S.view_settings.view_transform = 'Standard'; S.render.film_transparent = True; S.render.resolution_x = S.render.resolution_y = 800; S.render.filepath = OUT; bpy.ops.render.render(write_still=True)

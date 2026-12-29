"""Bigger and smaller props of "Never Eat A Pie With No Name" (2026-12-29): fridge, vault door, money sack, Dad's watch, dog bowl, note card.
Fronts face -Y, floor z = 0, studs. Fridge and vault are rigged (run.py --parts). Red only on nothing here: the bowl is blue. Gold only on the watch."""
import bpy, bmesh, math, random
from mathutils import Vector
import kit
from kit import T, R
from living_kit import loop, cushion
from biscuit_kit import blob, tag
for n, m, c in (("pfmint", "SmoothPlastic", (150, 206, 190)), ("pfmint2", "SmoothPlastic", (116, 172, 158)), ("pfwhite", "SmoothPlastic", (244, 242, 232)), ("pfchrome", "Metal", (206, 210, 216)), ("pfdark", "SmoothPlastic", (44, 48, 54)), ("pfglow", "Neon", (255, 240, 206)),
                ("pvsteel", "Metal", (146, 154, 166)), ("pvsteel2", "Metal", (98, 106, 120)), ("pvdark", "Metal", (52, 56, 66)), ("psack", "Fabric", (206, 178, 128)), ("psack2", "Fabric", (150, 118, 74)), ("pnote", "SmoothPlastic", (108, 176, 108)), ("pnote2", "SmoothPlastic", (206, 230, 190)),
                ("pwgold", "Metal", (232, 178, 52)), ("pwgold2", "Metal", (186, 132, 34)), ("pwface", "SmoothPlastic", (250, 246, 232)), ("pwink", "SmoothPlastic", (30, 28, 34)), ("pbowl", "SmoothPlastic", (70, 122, 196)), ("pbowl2", "SmoothPlastic", (246, 244, 236)), ("pcard", "SmoothPlastic", (252, 246, 228)), ("pline", "SmoothPlastic", (150, 160, 180)), ("pstick", "Wood", (196, 150, 98))):
    kit.ROBLOX[n] = (m, c); kit.MAT_DEFS[n] = kit._flat((.3, .3, .3), (.35, .35, .35), 4)

def text(k, body, size, mat, M, part=None, depth=.012):
    cu = bpy.data.curves.new("t", "FONT"); cu.body = body; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.size = size; cu.extrude = depth; t = bpy.data.objects.new("t", cu); k.sc.collection.objects.link(t); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); me.materials.clear(); o = bpy.data.objects.new("txt", me); k.sc.collection.objects.link(o); k.finish(o, mat, M @ R("X", 90), 0, 0, smooth=False)
    if part: o["part"] = part

def fridge(k):       # 3.4 wide, 2.8 deep, 8.0 high; one tall round door hinged on the left, a small freezer door above
    k.preview_res = 560; k.views = [(-.7, -1, .25), (.2, -1, .1)]; k.pivots = {"door": {"at": (-1.68, -1.12, 3.2), "axis": (0, 0, 1)}, "freezer": {"at": (-1.68, -1.12, 6.75), "axis": (0, 0, 1)}}
    for s in (-1, 1): k.box((.16, 2.4, 7.4), "pfmint", T(s * 1.6, .15, 4.1), bevel=.07)
    k.box((3.36, .16, 7.4), "pfmint", T(0, 1.32, 4.1), bevel=.07); k.box((3.36, 2.5, .22), "pfmint", T(0, .12, 7.75), bevel=.1, seg=5); k.box((3.36, 2.4, .5), "pfmint2", T(0, .15, .55), bevel=.06); k.box((3.05, 2.2, .14), "pfwhite", T(0, .1, 5.82), bevel=.03)
    k.box((3.04, .06, 6.6), "pfwhite", T(0, 1.2, 4.2), bevel=0); k.box((1.3, .16, .1), "pfglow", T(0, .9, 5.66), bevel=.02)
    for z in (1.9, 3.2, 4.5):
        for i in range(9): k.rod((-1.5 + i * .375, -.85, z), (-1.5 + i * .375, 1.1, z), .03, "pfchrome")
        k.rod((-1.52, -.85, z), (1.52, -.85, z), .045, "pfchrome")
    k.box((.5, .5, 1.1), "pbowl2", T(-.9, .1, 3.78), bevel=.06); k.lathe([(.22, 0), (.24, .5), (.1, .8), (.1, 1.0)], "pfmint2", T(-.1, .2, 3.22)); k.box((1.1, .8, .5), "pcard", T(.8, .1, 2.18), bevel=.08)
    for s in (-1, 1): [k.cyl(.16, .3, "pfdark", T(s * 1.3, y, .15)) for y in (-.8, 1.0)]
    for part, z, h in (("door", 3.2, 4.95), ("freezer", 6.78, 1.95)):
        i = len(k.pieces); k.box((3.4, .42, h), "pfmint", T(0, -1.32, z), bevel=.2, seg=6); k.box((3.1, .08, h - .3), "pfwhite", T(0, -1.08, z), bevel=.03)
        for y in (0,): k.rod((1.3, -1.72, z - min(.8, h * .3)), (1.3, -1.72, z + min(.8, h * .3)), .085, "pfchrome", segs=18); [k.rod((1.3, -1.5, z + q * min(.7, h * .24)), (1.3, -1.72, z + q * min(.7, h * .24)), .07, "pfchrome") for q in (-1, 1)]
        for q in (-1, 1): k.cyl(.09, .3, "pfchrome", T(-1.66, -1.36, z + q * h * .36))
        tag(k, i, part)
    i = len(k.pieces); k.box((2.7, .05, .07), "pfchrome", T(-.1, -1.55, 5.1), bevel=.02); k.box((.62, .03, .8), "pcard", T(-.5, -1.55, 3.9) @ R("Y", 5), bevel=0); k.ball(.08, "pbowl", T(-.5, -1.58, 4.22), sub=2, squash=(1, .5, 1)); tag(k, i, "door")

def vault(k):        # round door 9 across in a 12 wide wall frame, hinged on the left
    k.preview_res = 560; k.views = [(-.55, -1, .2), (0, -1, .03)]; Z = 5.0; k.pivots = {"door": {"at": (-4.7, -.7, Z), "axis": (0, 0, 1)}, "wheel": {"at": (0, -1.55, Z), "axis": (0, 1, 0)}}; F = T(0, 0, Z) @ R("X", 90)
    def ring(r0, r1, y0, y1, mat, seg=72, bev=.05):
        bm = bmesh.new(); V = [[bm.verts.new((r * math.cos(a), y, Z + r * math.sin(a))) for r, y in ((r0, y0), (r1, y0), (r1, y1), (r0, y1))] for a in [i / seg * math.tau for i in range(seg)]]
        for i in range(seg):
            for j in range(4): bm.faces.new((V[i][j], V[i][(j + 1) % 4], V[(i + 1) % seg][(j + 1) % 4], V[(i + 1) % seg][j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return k.finish(k._obj("ring", bm), mat, T(0, 0, 0), bev, 2)
    ring(4.45, 5.0, -.45, .8, "pvsteel2"); ring(5.0, 5.35, -.25, .8, "pvdark")
    for i in range(24): a = i / 24 * math.tau; k.ball(.13, "pvsteel", T(4.74 * math.cos(a), -.47, Z + 4.74 * math.sin(a)), sub=2, squash=(1, .6, 1))
    i0 = len(k.pieces); k.cyl(4.38, 1.1, "pvsteel", T(0, -.2, 0) @ F, segs=96, bevel=.12); ring(3.5, 4.1, -.95, -.7, "pvsteel2"); ring(1.5, 1.75, -.98, -.7, "pvdark")
    for i in range(12):
        a = i / 12 * math.tau; c, s = math.cos(a), math.sin(a); k.rod((1.7 * c, -.85, Z + 1.7 * s), (3.5 * c, -.85, Z + 3.5 * s), .15, "pvdark", segs=18); k.ball(.17, "pvsteel", T(3.8 * c, -.96, Z + 3.8 * s), sub=2, squash=(1, .6, 1))
    for q in (-1, 1): k.box((1.5, .7, .8), "pvsteel2", T(-4.55, -.75, Z + q * 2.2), bevel=.1); k.cyl(.36, 1.3, "pvdark", T(-4.95, -.85, Z + q * 2.2))
    tag(k, i0, "door"); i0 = len(k.pieces); k.cyl(.5, .8, "pvsteel", T(0, -1.15, 0) @ F, segs=40); k.torus(1.25, .13, "pfchrome", T(0, -1.55, 0) @ F, segs=60)
    for i in range(5): a = i / 5 * math.tau + .3; c, s = math.cos(a), math.sin(a); k.rod((0, -1.55, Z), (1.62 * c, -1.55, Z + 1.62 * s), .09, "pfchrome", segs=16); k.ball(.18, "pfchrome", T(1.66 * c, -1.55, Z + 1.66 * s), sub=3)
    tag(k, i0, "wheel")

def sack(k):         # 2 wide, 2.7 high, notes out of the neck
    rnd = random.Random(4); blob(k, [(0, 0, .85, .86, 1.12, .95, .92), (-.35, .05, .5, .5), (.38, -.02, .52, .5), (0, 0, 1.55, .5), (0, 0, 1.9, .27)], "psack", "body", .045, 6)
    k.torus(.29, .07, "psack2", T(0, 0, 1.95)); k.rod((.24, -.2, 1.94), (.5, -.42, 1.62), .035, "psack2"); k.rod((.2, -.22, 1.94), (.12, -.6, 1.62), .035, "psack2"); k.lathe([(.22, 1.95), (.4, 2.2), (.52, 2.38), (.47, 2.38), (.3, 2.15), (.1, 2.05)], "psack", T(0, 0, 0), segs=28, groove=.12)
    for i in range(7): a = i * .9; M = T(.2 * math.cos(a), .2 * math.sin(a), 2.42 + rnd.uniform(-.05, .12)) @ R("Z", rnd.uniform(0, 180)) @ R("Y", rnd.uniform(-24, 24)); k.box((.34, .05, .62), "pnote", M, bevel=.01); k.box((.22, .062, .44), "pnote2", M, bevel=0)
    text(k, "$", 1.0, "pwink", T(0, -.8, .92), depth=.02); d = k.pieces[-1]; body = k.pieces[0]; W = d.matrix_world.copy(); bm = bmesh.new(); bm.from_mesh(d.data); bmesh.ops.triangulate(bm, faces=bm.faces)
    bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > .08], cuts=3); inv = W.inverted()
    for v in bm.verts:                                                         # painted on: every point is laid on the cloth
        p = W @ v.co; ok, hit, *_ = body.ray_cast(Vector((p.x, -3, p.z)), Vector((0, 1, 0)))
        if ok: v.co = inv @ Vector((p.x, hit.y - (.03 if p.y < -.8 else -.02), p.z))
    bm.to_mesh(d.data); bm.free()

def watch(k):        # fits an R6 arm end (1 x 1): square band, big round face to -Y; origin is the arm's centre line
    k.preview_res = 560
    for i in range(20):
        t = i / 20 * 4; s, u = int(t), (t % 1) * 1.12 - .56 + .028; p = [(u, -.56), (.56, u), (-u, .56), (-.56, -u)][s]; k.box((.215, .1, .4), "pwgold" if i % 2 else "pwgold2", T(p[0], p[1], 0) @ R("Z", 90 * s), bevel=.028)
    F = T(0, -.68, 0) @ R("X", 90); k.cyl(.44, .2, "pwgold", F, segs=64, bevel=.05); k.cyl(.36, .04, "pwface", T(0, -.785, 0) @ R("X", 90), segs=64, bevel=0); k.torus(.38, .045, "pwgold2", T(0, -.785, 0) @ R("X", 90), segs=64); k.cyl(.07, .12, "pwgold2", T(.48, -.68, 0) @ R("Y", 90), segs=20)
    for i in range(12): a = i / 12 * math.tau; k.box((.028, .02, .075 if i % 3 else .11), "pwink", T(.29 * math.sin(a), -.81, .29 * math.cos(a)) @ R("Y", 30 * i), bevel=0)
    for a, L, w in ((-52, .19, .045), (62, .27, .032)): k.box((w, .02, L), "pwink", T(0, -.825, 0) @ R("Y", a) @ T(0, 0, L / 2 - .02), bevel=0)
    k.ball(.035, "pwgold2", T(0, -.83, 0), sub=2)

def bowl(k):
    k.lathe([(.78, 0), (.8, .06), (.62, .5), (.56, .5), (.5, .2), (.0001, .18)], "pbowl", T(0, 0, 0), segs=56); k.torus(.59, .045, "pbowl2", T(0, 0, .5), segs=56)
    for i, c in enumerate("BISCUIT"): a = math.radians(-90 + (i - 3) * 13); text(k, c, .27, "pbowl2", T(.735 * math.cos(a), .735 * math.sin(a), .25) @ R("Z", math.degrees(a) + 90) @ R("X", -21), depth=.02)

def card(k, name):   # stands in a pie on a stick; NAME line empty or filled
    k.rod((0, 0, 0), (0, 0, 1.0), .035, "pstick"); k.box((1.5, .05, .95), "pcard", T(0, -.05, 1.25), bevel=.02); k.box((1.2, .02, .035), "pline", T(0, -.08, 1.06), bevel=0); text(k, "NAME", .2, "pline", T(-.36, -.08, 1.53))
    if name: text(k, name, .34, "pwink", T(0, -.08, 1.23))
MAKE = {"mint_fridge": fridge, "vault_door": vault, "money_sack": sack, "gold_watch": watch, "dog_bowl": bowl, "pie_card_blank": lambda k: card(k, ""), "pie_card_finch": lambda k: card(k, "Mr. Finch")}

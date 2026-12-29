"""Pie: frames for the timed reel (stage 3): all 36 shots in plain blocks, staged like grey.py. NOT the look: judges order and pace.
blender -b -P projects/pie/studio/reel.py -- s2 s3 ...   (none = all)   -> out/pie/reel/<shot>_<n>.png     then: scripts/reel.py pie --sheet"""
import sys
from pathlib import Path
_a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []; sys.argv = sys.argv[:1] + ["--", "none"]
_g = Path(__file__).resolve().parent / "grey.py"; __file__ = str(_g); exec(compile(_g.read_text(encoding="utf-8"), str(_g), "exec"), globals())
out = root / "out/pie/reel"; out.mkdir(parents=True, exist_ok=True); U, N, NAME = 0.0, 0, ""; BLACK, GOLD, RED = (10, 11, 14), (232, 178, 52), (220, 20, 30)
def shoot(name, at, aim, fov, roll=0, sun_e=2.6, push=.05):
    at, aim = Vector(at), Vector(aim); at = at + (aim - at) * push * U; d = aim - at; cam.location = at; cam.rotation_euler = (d.to_track_quat("-Z", "Y").to_matrix() @ Matrix.Rotation(math.radians(roll * (1 - min(1, U * 3))), 3, "Z")).to_euler(); cam.data.angle = math.radians(fov)
    sun.data.energy = sun_e; sun.rotation_euler = (d.to_track_quat("-Z", "Y") @ Matrix.Rotation(math.radians(-38), 3, "X").to_quaternion()).to_euler(); sc.render.filepath = str(out / f"{NAME}_{N}.png"); bpy.ops.render.render(write_still=True)
    for o in TMP: bpy.data.objects.remove(o)
    TMP.clear()
def bg(c, e=.8): BG.inputs[0].default_value = (*c, 1); BG.inputs[1].default_value = e
def lamp(at, e, c=(1, 1, 1), size=.3): o = bpy.data.objects.new("l", bpy.data.lights.new("l", "POINT")); o.data.energy = e; o.data.color = c; o.data.shadow_soft_size = size; o.location = at; sc.collection.objects.link(o); TMP.append(o)
def hd(at, yaw, s=.8, look=0): return T(*at) @ R("Z", -yaw) @ Matrix.Scale(s, 4) @ T(0, 0, 4.0) @ R("Z", -look)
def rod(P, w, c, em=0):
    P = [Vector(q) for q in P]
    for a, b in zip(P, P[1:]): d = b - a; box(Matrix.Translation((a + b) / 2) @ d.to_track_quat("X", "Z").to_matrix().to_4x4(), (d.length + w * .5, w, w), c, em)
def rig(n, M, moves):
    k = len(TMP); prop(n, M)
    for o in TMP[k:]:
        q = moves.get(o.data.name.split("__")[0])
        if q: o.matrix_world = M @ q
def words(t, M, size, c):
    cu = bpy.data.curves.new("t", "FONT"); cu.body = t; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.size = size; cu.materials.append(mat(c)); o = bpy.data.objects.new("t", cu); sc.collection.objects.link(o); o.matrix_world = M @ R("X", 90); TMP.append(o)
def paint(k, c):
    for o in TMP[k:]:
        if o.type == "MESH":
            for sl in o.material_slots: sl.link = "OBJECT"; sl.material = mat(c)
def nightroom(): kitchen(); bg((.05, .09, .2), .9)
FACE = lambda at, yaw, s, x, y, z: hd(at, yaw, s) @ T(x, y, z)
def s2(): kitchen(); boy((-2.7, 0, .7), 90, mood=-1); h = hd((-2.7, 0, .7), 90); [box(h @ T(x, .64, .68), (.36, .04, .44), (250, 250, 250)) for x in (-.27, .27)]; [box(h @ T(x, .67, .66), (.17, .04, .26), (25, 22, 28)) for x in (-.27, .27)]; bg((.62, .55, .42) if U < .4 else (.9, .03, .03), .75 if U < .4 else 1.4); shoot("", (.35, .75, 4.7), (-2.3, .0, 4.45), 36, sun_e=2.6 if U < .4 else .4)
def bank(who):
    bg((.75, .04, .05), 1.0); box(T(0, 0, -.1), (60, 60, .2), (150, 30, 34)); box(T(-13, 7, 9), (15, 1, 18), (160, 34, 38)); box(T(13, 7, 9), (15, 1, 18), (160, 34, 38)); box(T(0, 7, 15), (12, 1, 8), (160, 34, 38)); box(T(0, 12, 6), (12, .2, 12), (255, 250, 244), 2.0)
    q = T(-4.7, -.7, 5) @ R("Z", -112) @ T(4.7, .7, -5); rig("vault_door", T(0, 6.6, .3), {"door": q, "wheel": q}); y = -1.0 - 3.0 * U; g = 38 if N % 2 else -38
    if who == "boy": at, s, top, hair = (0, y, 0), .8, BLUE, (110, 74, 48); napkin(at, 180, .8)
    else: at, s, top, hair = (0, y, 0), 1.0, GREY, (150, 150, 150)
    e = person(at, 180, top, s, hair=hair, arms=((-.3, .8, .2), (.9, .2, .1)), legrot=(g, -g), mood=1); h = hd(at, 180, s); box(h @ T(0, .6, .68), (1.24, .08, .42), (22, 20, 26)); [box(h @ T(x, .66, .68), (.26, .04, .2), (252, 252, 252)) for x in (-.27, .27)]
    b = -.28 if who == "boy" else 0; box(h @ T(0, b, 1.42), (1.4, 1.2, .3), (92, 80, 66)); box(h @ T(0, .72 + b, 1.3), (1.2, .5, .1), (70, 60, 50)); prop("money_sack", Matrix.Translation(e[1][0].to_translation()) @ T(-.25, 0, -1.3) @ Matrix.Scale(.85, 4)); [box(T(x, y + 1.5, z + .4 * U) @ R("Y", x * 40), (.5, .04, .28), (108, 176, 108)) for x, z in ((2.1, 5.2), (-2.3, 3.4), (1.4, 6.6))]
    shoot("", (0, -13.5, 2.6), (-.3, 6, 4.4), 54, push=0)
def s3(): bank("boy")
def s5(): bank("finch")
def s4(): kitchen(); table(); boy((-2.7, 0, -.15), 90, mood=1); prop("pie_cut", T(.2, -.95, TOP + .05)); prop("pie_tin", T(.2, -.95, TOP + .05), (186, 96, 60)); shoot("", (7.4, .2, 3.2), (-2.7, 0, 3.2), 36)
def oven(): bg((.3, .19, .11), .8); box(T(0, 0, -.1), (30, 30, .2), (104, 72, 50)); box(T(0, 8, 6), (30, .4, 12), (142, 100, 70)); box(T(8, 0, 6), (.4, 30, 12), (142, 100, 70)); box(T(6, 6, 2.4), (3.6, 3.6, 4.8), (66, 60, 62)); box(T(4.5, 4.5, 2.6) @ R("Z", -45), (2.0, .5, 1.6), (255, 130, 40), 3); lamp((3, 3, 3.5), 260, (1, .55, .25)); box(T(-1.9, 0, 2.3), (2.6, 5, .25), (150, 104, 66))
def s7():
    oven(); person((.6, 0, 0), 270, GREY, 1.08, hair=(150, 150, 150), arms=((.3, .9, -.5), (-.3, .9, -.5)), mood=1, bend=14, nod=14); prop("pie_tin", T(-1.9, 0, TOP + .05), (186, 96, 60)); box(T(-1.9, 0, TOP + .3) @ R("Z", 45), (1.5, 1.5, .1), RED, 1); P = [(-.9, -.1, 6.0), (-1.5, -.7, 6.1), (-2.2, -.5, 5.2), (-1.7, .1, 4.3), (-2.0, .1, 3.4), (-1.9, 0, 2.8)]; rod(P[:3 + round(3 * U)], .09, RED, 1); shoot("", (-6.0, -5.9, 3.7), (-.9, -.1, 4.2), 46)
def s8():
    oven(); person((.7, 0, 0), 270, GREY, 1.08, hair=(150, 150, 150), arms=((.5, .8, -.4 + .1 * (1 - U)), (-.5, .8, -.4 + .1 * (1 - U)))); prop("pie_tin", T(-1.9, 0, TOP + .05), (186, 96, 60)); box(T(-1.9, 0, TOP + .3) @ R("Z", 45), (1.5, 1.5, .1), RED, 1); prop("pie_whole", T(-1.9, 0, TOP + .06 + 1.1 * (1 - U)))
    if U > .9: rod([(-1.9, 0, 3.1), (-1.8, .2, 3.6), (-2.0, .4, 4.1), (-1.8, .5, 4.7)], .08, RED, 1)
    shoot("", (-6.6, .1, 3.9), (-1.9, 0, 3.0), 40)
def bite(at, yaw, slice_="pie_slice"):
    B = T(*at) @ R("Z", 90 - yaw); boy(at, yaw, arms=((.2, .85, .42), None), mood=-1); prop(slice_, B @ T(.48 + (.3 if slice_ != "pie_slice" else 0), -.02, 2.96) @ R("Z", 156) @ Matrix.Scale(.85, 4))
def s9(): kitchen(); table(); bite((-2.7, 0, .7), 90, "pie_slice" if U < .6 else "pie_slice_bit"); prop("pie_cut", T(-.4, 1.0, TOP + .05) @ R("Z", 150)); prop("pie_tin", T(-.4, 1.0, TOP + .05), (186, 96, 60)); rod([(-1.7, .9, 4.4), (-1.2, 1.6, 4.9), (-.9, 2.2, 4.6), (-.2, 3.2, 5.2)], .07, RED, 1); shoot("", (.75, -3.6, 4.6), (-2.0, .35, 4.05), 48)
def s14():
    bg((.72, .06, .08), 1.0); box(T(0, 0, -.1), (90, 90, .2), (176, 44, 46)); box(T(-6, 0, .02), (9, 26, .06), (244, 214, 210)); box(T(-24, 0, 4), (.4, 90, 8), (140, 26, 32)); LIL = (190, 156, 214); g = (-20, 78)[N > 0]
    person((0, -2.5, 0), 0, LIL, .95, hair=(120, 116, 124), arms=((-.4, -.6, -.7), (.3, -.7, -.6)), legs=(150, 118, 176), legrot=(0, g), bend=-8 if N else 0); box(hd((0, -2.5, 0), 0, .95) @ T(0, -.1, 1.65), (.7, .7, .7), (120, 116, 124)); y = -.5 if N == 0 else .2 + 2.4 * U; prop("duck", T(0, y, 0 if N == 0 else 1.6 + 1.9 * U) @ R("X", 40 * U) @ R("Z", 180)); shoot("", (17, 0, 2.9), (0, .1, 2.9), 47, push=0)
def hall(c=(24, 28, 44), em=0): box(T(1.4, -8.7, 3.6), (3.6, .2, 7.2), c, em)
def s15(): nightroom(); table(); hall(); boy((1.4, -7.4 + .5 * U, 0), 0, mood=1); lamp((3.0, 4.6, 5), 330, (.8, .92, 1)); shoot("", (3.2, 5.2, 4.8), (.7, -7, 3.0), 50, sun_e=.25)
def s16(): nightroom(); box(T(3.3, 4.6, 1.75), (1.7, 1.5, 3.5), (120, 80, 52)); boy((3.3, 4.6, 3.5), 0, arms=((.1, .5, 1), (-.1, .5, 1))); y = 6.3 - .5 * U; prop("pie_whole", T(3.3, y, 8.0)); prop("pie_tin", T(3.3, y, 8.0)); lamp((1.4, 2.0, 8.8), 160, (.8, .9, 1)); lamp((1.0, 3.2, 3.6), 260, (.8, .92, 1)); lamp((3.3, 4.6, 9.4), 40, (1, .3, .25)); shoot("", (-.6, -6.8, 2.6), (3.1, 6, 5.7), 46, sun_e=.8)
def nameless(at): prop("pie_whole", T(*at)); prop("pie_tin", T(*at))
def s17(): nightroom(); table(); nameless((0, 0, TOP + .05)); prop("pie_card_blank", T(.1, .1, TOP + .6) @ R("Z", -45)); box(T(-1.15, -.75, TOP + .45) @ R("Z", -45) @ R("X", -18), (.9, .05, .7), (250, 246, 232)); lamp((0, 0, 3.2), 14, (1, .15, .12)); lamp((-3, -3, 6), 200, (.7, .82, 1)); shoot("", (-3.3, -3.4, 3.7), (-.05, -.05, 3.25), 44, sun_e=.4, push=.12)
def s18():
    nightroom(); at = (0, 0, .7); boy(at, 45, arms=((.35, .95, .02), (-.35, .95, .02)), mood=1); M = T(.92, .92, 3.62) @ R("Z", 135); box(M, (1.7, .06, 1.0), (250, 246, 232)); words("Don't eat\nthis one.", M @ T(0, -.05, .17), .27, (30, 30, 40)); lamp((3.4, 3, 5), 260, (.75, .86, 1)); shoot("", (4.2, 4.25, 4.6), (.3, .3, 3.35), 40, sun_e=.4)
def garden(c=(.5, .52, .55), g=(112, 128, 96)): bg(c); box(T(0, 0, -.1), (120, 120, .2), g)
def s19():
    garden((.95, .72, .36), (150, 164, 74)); box(T(11, 1, 5), (4, 16, 10), (240, 214, 160)); box(T(8.9, 3.5, 3), (.1, 2.4, 6), (120, 80, 52)); boy((0, -2.7, 0), 0, arms=((-.1, .8, .5) if N else (-.1, .2, 1), None), mood=0); z = (0, 1.5, 1.2)[N]; prop("biscuit", T(0, 2.4 - .5 * U, z) @ R("X", (0, -26, -10)[N])); c = [(0, -1.3, 4.6), (0, .3, 4.3), (0, .15, 3.0)][N]; box(T(*c) @ R("X", 60 * U), (.3, .75, .28), (226, 164, 88)); shoot("", (-13.5, -.1, 1.8), (0, -.1, 2.6), 50, push=0)
def s22():
    nightroom(); table(); bite((1.7, .9, .7), 240, "pie_slice" if U < .6 else "pie_slice_bit"); prop("pie_cut", T(.1, -.55, TOP + .05) @ R("Z", -45)); prop("pie_tin", T(.1, -.55, TOP + .05)); lamp((.6, .2, 3.3), 25 + 60 * U, (1, .12, .1)); lamp((-3, -1, 7), 160, (.7, .82, 1)); shoot("", (-3.3, -1.7, 4.9), (1.2, .5, 3.85), 44, sun_e=.4)
def road(): bg((.012, .016, .03), 1.0); box(T(0, 0, -.1), (16, 160, .2), (42, 44, 52)); [box(T(0, y, .02), (.3, 3, .04), (220, 214, 190)) for y in range(-60, 70, 7)]
def cockpit(turn, dim=1.0, drop=0):
    road(); box(T(0, 1.6, 2.5), (9, 1.2, 1.2), (30, 32, 38)); [box(T(x, 1.02, 2.85), (.34, .05, .34), (90, 220, 190), .9 * dim) for x in (-.55, .55)]; [box(T(s * 3.6, 1.5, 4.5) @ R("Y", s * 14), (.5, .4, 5), (16, 17, 20)) for s in (-1, 1)]; W = T(0, .35, 2.75) @ R("X", -22) @ R("Y", turn)
    rod([W @ Vector((1.15 * math.sin(a), 0, 1.15 * math.cos(a))) for a in [i / 24 * math.tau for i in range(25)]], .2, (74, 70, 74)); rod([W @ Vector((-1.1, 0, 0)), W @ Vector((1.1, 0, 0))], .22, (74, 70, 74))
    for s in (-1, 1): e = W @ Vector((s * 1.12, -.1, .1)); a = Vector((s * 1.9, -2.4, 1.7)); d = e - a; Q = Matrix.Translation(a + d * .5) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4(); box(Q, (.72, .72, d.length), (70, 116, 80)); box(Matrix.Translation(e) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4(), (.7, .7, .5), SKIN)
    lamp((0, -1.6, 5.4), 190 * dim, (.6, .9, .9)); lamp((0, 14, 3), 1400 * (dim > .5), (1, .96, .86)); shoot("", (0, -4.4, 4.9 - drop), (0, 4, 2.9 - drop * 1.6), 54, sun_e=0, push=0)
def s23(): cockpit((18, 4, -8)[N])
def s26(): cockpit((-8, -30, -26)[N], (1, .3, .22)[N], (0, .9, .3)[N])
def s24():
    road(); lamp((0, 14, 5), 3000, (.7, .82, 1)); box(T(0, 30, 6), (90, .2, 40), (60, 80, 122), .7); rnd = __import__("random").Random(N); [box(T(rnd.uniform(-1.5, 1.5), rnd.uniform(.1, .5), rnd.uniform(1.4, 6.6)) @ R("Y", 8), (.03, .03, rnd.uniform(.2, .6)), (190, 214, 250), .9) for _ in range(70)]
    box(T(0, .0, 1.7) @ R("Y", (-52, 0, 48)[N]) @ T(0, 0, 1.9), (.24, .1, 3.8), (4, 5, 7)); box(T(0, .1, 1.3), (6, .5, .8), (16, 17, 20)); shoot("", (0, -5, 4), (0, 0, 4), 52, sun_e=.3, push=0)
def beams(y, dim=(1, 1)):
    k = len(TMP); prop("oms_car", T(0, y, 0) @ R("Z", 180)); paint(k, (20, 26, 32)); [box(T(x, y + 7.58, 2.06), (.8, .06, .6), (255, 250, 236) if e > .5 else (120, 100, 70), 9 * e) for x, e in zip((2.66, -2.66), dim)]; [lamp((x, y + 8.6, 2.1), 700 * e, (1, .97, .9)) for x, e in zip((2.66, -2.66), dim)]
def s25(): road(); beams(-13 + 4 * U); k = len(TMP); prop("biscuit", T(2.6 - 5.2 * U, 2.5, .25 * (N == 1)) @ R("Z", -90)); paint(k, (2, 2, 3)); shoot("", (.4, 15, 1.3), (0, -3, 2.6), 44, sun_e=0, push=0)
def wet(): road(); box(T(0, 0, .0), (3.4, 4.4, .06), (60, 66, 82)); prop("biscuit_collar", T(0, 0, .03) @ R("Z", -90)); lamp((-3, 2.6, 2.4), 210, (.95, .97, 1)); lamp((3, -2, 2), 120, (.7, .8, 1)); [box(T(-.6 + .5 * i, (-1.1, 1.0, -.8, 1.2)[i], .05), (.3, .3, .02), (120, 132, 156)) for i in range(4)]
def s27(): wet(); shoot("", (-5.2, 0, 1.3), (0, 0, .35), 34, sun_e=.25, push=.35)
def s28(): wet(); shoot("", (-2.3, 0, .55), (-.2, 0, .32), 34, sun_e=.25, push=.12)
def s29():
    road(); beams(-12, (1, .12)); box(T(0, -30, 9), (60, .1, 30), (96, 116, 152), .8); k = len(TMP); person((1.5, .4, 0), 270, BLACK, 1.0, hair=BLACK, arms=(tuple(R("X", 20 + 38 * U).to_3x3() @ Vector((0, .75, -.8))), (0, 0, -1)), bend=20 + 38 * U, nod=10); paint(k, (3, 3, 5)); prop("biscuit_collar", T(-.9, .6, .03) @ R("Z", 180)); lamp((-1.8, 4, 1.8), 40); shoot("", (.2, 13.5, 1.6), (.1, 0, 2.5), 34, sun_e=0, push=0)
def s29b():
    bg((.02, .025, .04), 1.0); M = T(0, 0, 3) @ R("Y", 90); box(M @ T(0, 0, -2.2 + .1), (1.06, 1.06, 2.6), (70, 116, 80)); box(M @ T(0, 0, -.1), (.98, .98, 1.7), SKIN); prop("gold_watch", M @ T(0, 0, -.35)); prop("biscuit_collar", T(.62, -.55, 2.7) @ R("X", 0) @ Matrix.Scale(.95, 4)); lamp((-2.5, -4, 4.5), 330, (1, .95, .84)); shoot("", (.2, -5.0, 3.5), (.1, 0, 2.95), 40, sun_e=.3, push=.06)
def morning(): kitchen(); bg((1, .86, .5), 1.0)
def s30():
    morning(); hall((255, 240, 190), .6); [box(T(1.4, -8.2 + .9 * i, 1.6 - .4 * i), (3.6, .9, 3.2 - .8 * i), (176, 124, 82)) for i in range(4)]; y, z = -7.4 + 2.6 * U, 2.9 - 2.3 * U; person((1.4, y, z), 0, GREEN, 1.0, hair=(84, 58, 40), legrot=((50, -20) if N % 2 == 0 else (-20, 50)), arms=((-.6, .2, .3), (.7, .1, .2)), mood=0); boy((-1.3, 2.6, 0), 180); shoot("", (-.3, 6.8, 4.7), (.85, -7, 3.7), 46)
def s31(): morning(); person((-3.6 + 4.2 * U, -4.8, 0), 90, (60, 86, 64), 1.0, hair=(60, 42, 30), legrot=(20, -20)); at = (0, 0, .7); boy(at, 35, mood=1 if U > .3 else 0); [box(hd(at, 35) @ T(x, .615, .47), (.24, .03, .08), (150, 104, 120)) for x in (-.27, .27)]; shoot("", (2.7, 3.9, 4.6), (-.15, -.2, 4.15), 40, push=.1)
def s32(): morning(); box(T(-10.6, -2.0, 1.3), (.1, 2.0, 2.6), (244, 240, 228)); box(T(-10.5, -2.0, 1.2) @ R("Y", 14 - 14 * U), (.1, 1.5, 2.0), (84, 64, 50)); at = (-7.0, .3, 0); e = person(at, 70, GREEN, 1.0, hair=(84, 58, 40), arms=((.5, .85, -.1), (-.5, .85, -.1)), mood=0, look=(-20, 14, 20)[N]); prop("dog_bowl", T(-5.4, .75, 3.6) @ R("Z", 100) @ Matrix.Scale(.85, 4)); prop("gold_watch", e[1][1] @ T(0, 0, -1.0) @ R("Z", 180)); shoot("", (2.4, .3, 4.5), (-7.0, -.35, 3.8), 40)
def s33(): morning(); table(); person((0, 3.6, 0), 180, GREEN, 1.0, hair=(84, 58, 40), arms=((.5, .85, .1), (-.5, .85, .1)), nod=(0, 14, 22)[N], mood=0); prop("dog_bowl", T(0, 1.95, 3.75)); prop("pie_cut", T(0, -.9, TOP + .05)); prop("pie_tin", T(0, -.9, TOP + .05)); shoot("", (.2, -6.0, 3.9), (0, 0, 3.75), 40, push=.08)
def s34(): morning(); table(); e = person((0, 3.0, -.7), 130, GREEN, 1.0, hair=(84, 58, 40), arms=(None, (-.3, .85, .1 + .4 * U)), sit=True, mood=0); prop("big_fork", Matrix.Translation(e[1][0].to_translation()) @ R("Z", 50) @ R("X", -90) @ Matrix.Scale(1.1, 4) @ T(0, -.5, 0)); prop("pie_cut", T(.6, .3, TOP + .05)); prop("pie_tin", T(.6, .3, TOP + .05)); shoot("", (5.2, -1.6, 4.6), (-.25, 2.5, 3.7), 50)
ALL = [k for k in list(globals()) if __import__("re").fullmatch(r"s\d+b?", k)]; OLD = {"s1", "s6", "s10", "s11", "s12", "s13", "s20", "s21", "s35"}
import time; t0 = time.time()
for NAME in [k for k in ALL if not _a or k in _a]:
    for N in range(3):
        U = N / 2; globals()[NAME]()
    print(f"[reel] {NAME} {time.time() - t0:.0f}s", flush=True)

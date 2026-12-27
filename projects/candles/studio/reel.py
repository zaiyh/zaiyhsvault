"""Candles: frames for the timed reel (V2 stage 3): all 36 shots in plain blocks, in the look page's colours. NOT the look, and not a map of the rooms: each shot
is dressed only for its own lens, which always looks north (+Y).
blender -b -P projects/candles/studio/reel.py -- <out folder> <first shot> <last shot> [fps]     then: scripts/reel.py candles"""
import sys, re
from pathlib import Path
_b = sys.argv[sys.argv.index("--") + 1:]; _lo, _hi, FPS = int(_b[1]), int(_b[2]), float(_b[3]) if len(_b) > 3 else 8.0
sys.argv = sys.argv[:sys.argv.index("--") + 1] + [_b[0], "none"]; _g = Path(__file__).resolve().parent / "look_sketch.py"
exec(compile(_g.read_text(encoding="utf-8"), str(_g), "exec"), globals())
# ---- the same helpers, with shared meshes and materials, so a frame takes a fraction of a second
_M, _mat = {}, mat
def mat(c, em=0.0, al=1):
    k = (tuple(c), em)
    if k not in _M: _M[k] = _mat(c, em)
    return _M[k]
bpy.ops.mesh.primitive_cube_add(size=1); CUBE = bpy.context.active_object.data; bpy.data.objects.remove(bpy.context.active_object); bpy.ops.mesh.primitive_uv_sphere_add(radius=.5, segments=24, ring_count=12); bpy.ops.object.shade_smooth(); BALL = bpy.context.active_object.data; bpy.data.objects.remove(bpy.context.active_object)
for m_ in (CUBE, BALL): m_.materials.clear(); m_.materials.append(None)
def box(M, s, c, em=0, ball=False, bev=0):
    o = bpy.data.objects.new("b", BALL if ball else CUBE); sc.collection.objects.link(o); o.matrix_world = M @ Matrix.Diagonal((*s, 1)); o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = mat(c, em); TMP.append(o); return o
PP = {}
def pp(n, M, moves=None, skip=()):
    """a prop by its parts; moves = {part: matrix}"""
    if n not in PP:
        d = root / "library/props" / n; old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=str(d / f"{n}_parts.glb")); js = json.load(open(d / f"{n}_parts.json"))["meshes"]; PP[n] = []
        for o in set(bpy.data.objects) - old:
            if o.type == "MESH": me = o.data; me.transform(o.matrix_world); me.materials.clear(); rm, rgb, part = js[o.name.split(".")[0]]; me.materials.append(mat(rgb, 3 if rm == "Neon" else 0)); PP[n].append((me, part))
            bpy.data.objects.remove(o)
    for me, part in PP[n]:
        if part in skip: continue
        o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); o.matrix_world = M @ (moves or {}).get(part, Matrix()); TMP.append(o)
# ---- small language
sm = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(min(1, max(0, (x - a) / (b - a))))       # 0 before a, 1 after b
sn = lambda t, hz=1.0, ph=0.0: math.sin(2 * math.pi * (hz * t + ph))
def view(p, l, fov, push=.12, u=0, roll_=0, shift=0):
    p, l = Vector(p), Vector(l); e_ = .6 * (1 - (1 - u) ** 2) + .4 * u; p = p + (l - p) * push * e_
    cam.data.angle = math.radians(fov); cam.data.shift_y = shift; cam.matrix_world = Matrix.LocRotScale(p, (l - p).to_track_quat("-Z", "Y"), None) @ Matrix.Rotation(math.radians(roll_), 4, "Z")
BRN, FLR, CLO = (136, 88, 62), (84, 56, 44), (210, 196, 178)
def tea(table=True, banner=True, door=0.0, lit=1.0, t=0, gold=0.0):
    """the birthday tea; door = how far the kitchen door stands open"""
    box(T((0, 11, 5)), (34, .3, 14), BRN); box(T((0, 0, -.1)), (34, 40, .2), FLR)
    if table: box(T((0, 1, TABLE - .1)), (4.6, 5.4, .2), CLO); box(T((0, 1, TABLE / 2 - .1)), (4.2, 5.0, TABLE - .2), (180, 168, 153))
    for i in range(15): box(T((-5.2 + i * .75, 10.6, 6.9 - .5 * math.sin(math.pi * (i % 7) / 6) + .06 * sn(t, .8, i / 7))), (.52, .1, .4), [(206, 92, 84), (124, 160, 116), (236, 228, 210)][i % 3])
    if banner: box(T((0, 10.4, 8.3)) @ R("Y", 2 * sn(t, .7)), (5.4, .12, 1.25), (226, 214, 190)); words("TEN TODAY", T((0, 10.3, 8.3)) @ R("Y", 2 * sn(t, .7)), .88, (120, 34, 38))
    light("AREA", (-3.4, -3.5, 8.5), 330 * lit, WARM, 2.5, (0, 2.5, 4)); light("AREA", (4, 4, 9), 170 * lit, WARM, 2, (0, 8, 4))
    if gold: light("POINT", (0, -1.6, 4.4), 160 * gold, (1, .74, .34), .5)
def day(t, table=True):
    box(T((0, 11, 5)), (34, .3, 14), (206, 172, 142)); box(T((0, 0, -.1)), (34, 40, .2), (150, 118, 92))
    if table: box(T((0, 1, TABLE - .1)), (4.6, 5.4, .2), (240, 234, 222)); box(T((0, 1, TABLE / 2 - .1)), (4.2, 5.0, TABLE - .2), (206, 200, 190))
    box(T((-2.9, 10.8, 6.8)), (3.6, .1, 5.2), (240, 220, 178), em=.35); [box(T((-2.9 + d, 10.7, 6.8)), (.16, .1, 5.2), (214, 200, 180)) for d in (-1.7, 0, 1.7)]; box(T((-4.4 + .25 * sn(t, .5), 10.4, 6.6)) @ R("Y", 5 * sn(t, .5)), (.9, .1, 5.6), (250, 244, 230))
    for i in range(7): box(T((.6 + i * .75, 10.6, 6.9 - i * .4 + .06 * sn(t, .8, i / 5))), (.52, .1, .4), [(206, 92, 84), (124, 160, 116), (236, 228, 210)][i % 3])
    light("SUN", (0, 0, 9), 2.0, (1, .95, .84), aim=(3, 5, 0)); light("AREA", (0, -6, 7), 150, (1, .97, .92), 4, (0, 0, 3))
def night(torch_, aim, t=0, top=True, e=230):
    box(T((0, 9, 5)), (34, .3, 14), (58, 68, 60)); box(T((0, 0, -.1)), (34, 34, .2), (40, 47, 42)); [box(T((i * 1.2 + (.6 if j % 2 else 0), 8.8, 2 + j * 1.05)), (1.1, .1, .95), tuple(int(v * (1 + .05 * ((i * 3 + j) % 3 - 1))) for v in (96, 108, 96))) for i in range(-5, 6) for j in range(5)]
    if top: box(T((0, 0, TABLE - .1)), (5.2, 3.2, .2), (126, 104, 82)); box(T((0, 0, .9)), (4.6, 2.6, 1.8), (84, 72, 60))
    light("SPOT", torch_, e, (1, .90, .72), .04, aim, 50); light("AREA", (6, 3, 8), 120, (.86, 1, .88), 3, (0, 0, 3)); light("AREA", (0, -6, 6), 34, (.86, 1, .88), 4, (0, 0, 3))
def torch_at(x, y, z, yaw=0): box(T((x, y, z)) @ R("Z", yaw), (.26, .9, .26), (70, 74, 78)); box(T((x, y, z)) @ R("Z", yaw) @ T((0, -.5, 0)), (.36, .16, .36), (255, 240, 205), em=2.5)
def shop(t):
    box(T((0, 0, -.1)), (60, 60, .2), (176, 166, 148)); box(T((0, 8.2, 5)), (40, .4, 12), (226, 212, 184)); box(T((0, 7.9, 3)), (7.4, .3, 4.4), (92, 70, 58)); box(T((-1.2, 7.7, 2.7)), (1.9, .2, 4.9), (58, 44, 38)); box(T((0, 7.6, 7.6)), (7.6, .3, 1.4), (110, 44, 44)); words("BAKER", T((0, 7.4, 7.6)), 1.25, (244, 236, 214))
    for i in range(8): box(T((-3.3 + i * .94, 6.7, 5.95)) @ R("X", -24 + 2 * sn(t, .9, i / 9)), (.93, 2.0, .12), (240, 232, 214) if i % 2 else (176, 74, 66))
    light("SUN", (0, 0, 9), 2.4, (1, .97, .90), aim=(3, 6, 0)); light("AREA", (0, -8, 8), 220, (1, .98, .95), 5, (0, 0, 3))
def wcake(M, n, k=.62, t=0):
    """a shop cake with n white candles"""
    S = M @ Matrix.Scale(k, 4); pp("ca_cake", S); sp = spots(); pts = sp[::-1][:n] if n > 2 else [(-.22, 0, BOARD + 1.08), (.22, 0, BOARD + 1.08)][:n]; pts = pts + [(p[0] * 1.03 + .1, p[1] * .97, p[2] + .02) for p in sp[:max(0, n - 41)]]
    for i, p in enumerate(pts): pp("ca_candle_white", S @ T((p[0], p[1], p[2] - .04))); pp("ca_flame", S @ T((p[0], p[1], p[2] + .46)) @ R("X", 8 * sn(t, 2, i / 7)))
def his(M, lit=True, t=0, wind=0): cake_at(M, "one", lit=False); lit and pp("ca_flame", M @ T((0, 0, BOARD + RAD + .56)) @ R("Y", wind + 5 * sn(t, 2.2)))
def forty(M, out_=-1, t=0, wind=0):
    """out_ = share of the flames already out, from the right"""
    pp("ca_cake", M)
    for i, p in enumerate(spots()):
        pp("ca_candle_yellow", M @ T((p[0], p[1], p[2] - .04)))
        if (1.1 - p[0]) / 2.2 > out_: pp("ca_flame", M @ T((p[0], p[1], p[2] + .46)) @ R("X", wind + 6 * sn(t, 2, i / 7)))
def smoke(x, y, z, t, n=4): [box(T((x + .1 * sn(t, .7, i / 3), y, z + .25 * i + .5 * (t % .5))), (.09, .09, .22), (190, 186, 178), ball=True) for i in range(n)]
W_ = lambda t, a=26, hz=1.7: a * sn(t, hz)
# ---- the 36 shots: u = share of the shot, t = seconds into it
def r1(u, t):
    tea(t=t); z = .75 * (1 - sm(0, .3, t)); his(T((0, 0, TABLE + .02 + z)), t=t, wind=14 * (1 - sm(.2, .6, t))); g = sm(.55, .9, t); fig("Boy", 0, 2.6, .8 + .4 * sm(0, .3, t), face="O", ra=(4 + 30 * (1 - g), 12), la=(4 + 30 * (1 - g), 12)); fig("F1", -1.85, 3.9, .75, 14, "O" if g < .5 else "-", lean=8 * (1 - g)); fig("F2", 1.9, 4.1, .75, -14, "O" if g < .5 else "o", lean=8 * (1 - g)); fig("Mum", 1.45, 7.6, 1.5, -10, "u"); fig("Gran", -1.5, 7.4, 1.8, 10, "u" if g < .5 else "o")
    x = -1.3 * sm(.3, .7, t); box(T((-1.95 + x, -.5, 2.42 + z)) @ R("Y", 12), (1.5, .62, .55), WHITE); box(T((-1.12 + x, -.5, 2.22 + z)) @ R("Y", 12), (.2, .58, .5), SK); light("POINT", (0, -.25, 4.1 + z), 26, WARM, .05); view((0, -6.3, 3.95), (0, 2, 3.8), 46, .14, u, 11 * max(0, 1 - t / .2), .05)
def r2(u, t): tea(banner=False, t=t); his(T((0, 0, TABLE)), t=t); x = .42 * (sm(.3, .6, t) * -1 + 2 * sm(.8, 1.1, t) - sm(1.25, 1.45, t)); fig("Boy", x, 1.9, 1.2, face="-", lean=6 + 8 * sm(0, .3, t), down=-4, turn=-x * 40); light("POINT", (0, -.12, TOP + .75), 14, WARM, .05); view((0, -3.1, 3.35), (0, 1, 3.75), 42, .24, u)
def r3(u, t):
    tea(table=False, t=t); fig("Boy", 0, 3.4, .5, -24 + 34 * sm(0, .35, t), "u", lean=10 * (1 - sm(0, .3, t))); a, b_ = sm(.25, .6, t), sm(.55, .95, t); fig("F1", -1.35 - .55 * a, 4.4 + .8 * a, 0, 30, "O" if a < .4 else "n", step=W_(t) * (0 < a < 1)); fig("F2", 1.4 + .5 * b_, 4.6 + .8 * b_, 0, -30, "u" if b_ < .4 else "o", step=W_(t) * (0 < b_ < 1)); box(T((-1.5, .6, 1.4)), (1.1, .2, 2.8), (92, 62, 44)); view((.7, -4.2, 3.1), (0, 3, 3.55), 50, .12, u, 0, .04)
def r4(u, t):
    shop(t); a = t * 1.7
    fig("N1", -.9 - .1 * a, 4.6 - a, 0, 8, "u", (38, -12), (38, -12), step=W_(t)); wcake(T((-.9 - .1 * a, 3.5 - a, 1.7)), 31, t=t); fig("Old", 1.55, 3.4 - .5 * a, 0, -14, "u", (38, -12), (38, -12), step=W_(t, 16, 1.2)); wcake(T((1.4, 2.4 - .5 * a, 1.7)), 7, t=t)
    fig("Baker", -.6, 6.9, 0, 0, "u", la=(10, 80 + 14 * sn(t, 1.4))); fig("F2", 2.6 - a * .4, 5.8, 0, 60, "O", lean=14 * sm(.7, 1.1, t), step=W_(t)); box(T((1.5, -2.4, .6)), (1.5, 1.2, 1.2), (150, 116, 80)); view((.1, -8.6, 2.6), (.1, 4, 3.5), 46, .14, u)
def r5(u, t):
    shop(t); a = 1.0 * t; w_ = W_(t, 22, 1.8); fig("N1", -.85, 1.5 - a, 0, 14, "O", (40, -14), (40, -22), step=w_, turn=-20 * sm(.6, .9, t), lean=-6 * sm(.6, .9, t)); fig("N2", .95, 1.9 - a, 0, -12, "u", (40, -22), (40, -14), step=-w_)
    wcake(T((0, .15 - a, 1.55)), 82, .85, t); box(T((.95, 1.05 - a, 3.0)), (1.0, .5, 1.0), (222, 214, 200), ball=True); box(T((.95, .85 - a, 3.5)), (.7, .7, .7), SK, ball=True); [box(T((.95 + s * .13, .51 - a, 3.53)), (.09, .06, .13), (30, 26, 26), ball=True) for s in (-1, 1)]; box(T((.5, .6 - a, 3.1)) @ R("X", -40 - 40 * sm(.3, .6, t)), (.2, .2, .7), (222, 214, 200))
    box(T((0, -1.12 - a, 1.42)), (2.1, .06, .56), (250, 246, 234)); words("4 DAYS OLD", T((0, -1.17 - a, 1.42)), .36, (60, 40, 34)); view((0, -7.0 - .7 * a, 2.7), (0, 1 - a, 2.5), 45, .07, u)
def r6(u, t):
    shop(t); g = sm(.15, .5, t); fig("Baker", -1.35 - .15 * g, 2.0, 0, 40, "u", (40 - 14 * g, -20), (40 - 14 * g, -20), lean=8 * (1 - g)); fig("Old", 1.25, 2.0, 0, -32, "-", (40, -24), (40, -20), lean=12 * (1 - g)); wcake(T((-.15 + .5 * g, .95, 2.0)), 2, .72, t); view((-.05, -6.4, 3.0), (-.05, 2, 3.1), 46, .1, u)
def r7(u, t): shop(t); n = 14 * (max(0, sn(t, 2.9)) if t < .5 else 0); up = .5 * sm(.48, .68, t); fig("Old", 0, 1.6, 0, 0, "-" if t < .48 else "O", (44 + 20 * up, -16), (44 + 20 * up, -16), down=n); wcake(T((0, .1, 1.75 + up)), 2, .8, t); view((0, -3.7, 3.5), (0, 1, 3.75), 44, .18, u)
def r8(u, t):
    tea(t=t); his(T((0, .4, TABLE)), t=t); light("POINT", (0, .1, 4.1), 24, WARM, .05); fig("Boy", 0, 2.9, 1.2, face="n"); a = sm(0, .6, t)
    fig("F1", -1.7 - 1.2 * a, 4.6 + 1.2 * a, 0, 20, "o"); fig("F2", 1.7 + 1.2 * a, 4.8 + 1.2 * a, 0, -20, "o"); fig("Mum", 2.0 + .8 * a, 7.8, .6, -10, "n"); fig("Gran", -2.0 - .9 * a, 7.4, .7 - 1.1 * sm(.35, .55, t), 10, "o"); fig("Baker", .2, 9.0 + .6 * a, .8, 0, "n"); view((-.6, -6.6, 3.6), (0, 3, 3.3), 52, -.14, u)
def r9(u, t):
    tea(t=t, table=False); x = -1.5 * (1 - sm(0, .5, t)); fig("F1", -1.8, 4.2, .4, 40, "-", turn=20); fig("Gran", 1.9, 4.6, .3, -30, "o"); fig("Mum", x + .1, 2.6, 0, 20 - 14 * sm(0, .5, t), "O" if int(t * 7) % 2 else "u", ra=(20 + 40 * sm(.8, 1.1, t), 8), la=(54, 62 - 60 * sm(.45, .8, t)), lean=10 * sm(.7, 1.1, t)); box(T((-1.75, -.4, 2.6)), (1.4, 1, 3.4), (104, 140, 96)); view((0, -3.2, 3.8), (.05, 2.6, 4.0), 44, .16, u)
def r10(u, t): tea(table=False, banner=False, t=t); box(T((1.6, 10.7, 3.4)), (3.2, .2, 6.8), (70, 48, 40)); [box(T((-2.6 + .7 * i, 10.6, 5.2)), (.5, .3, 1.7), c) for i, c in enumerate(((104, 84, 92), (92, 110, 92), (130, 90, 76)))]; fig("Baker", -.35, 5.0, 0, 8, "n", (34, -26), (34, -26), turn=(20 * sn(t, 1.9) if t < .5 else 0)); pp("ca_cap", T((-.35, 3.2, 2.5))); box(T((1.55, -.6, 2.5)), (2.0, 1, 2.2), YEL); box(T((1.15, -.6, 4.2)), (1.3, 1.3, 1.25), DARK, ball=True); view((.1, -4.4, 3.7), (-.1, 5, 3.6), 38, .09, u)
def r11(u, t): tea(table=False, t=t); a = 1.6 * t; w_ = W_(t, 28, 2.0); fig("Mum", 0, 1.2 - a, .08 * abs(sn(t, 2.0)), 0, "u" if t < .33 else "n", (44, -8), (44, -8), step=w_); his(T((0, -.35 - a, 1.55)), t=t, wind=0); light("POINT", (0, -.6 - a, 3.6), 22, WARM, .05); fig("Boy", 1.55, 5.4 - 1.6 * a, 0, -8, "n", step=-w_); fig("F1", -2.0, 6.4, 0, 20, "-", turn=14); view((0, -5.1 - .8 * a, 3.0), (0, 1 - a, 3.0), 45, .06, u)
def r12(u, t):
    tea(banner=False, t=t, lit=.7); box(T((.9, 10.8, 3.6)), (4.4, .2, 7.4), (92, 60, 46)); box(T((.9, 10.65, 3.5)), (3.5, .1, 6.8), (150, 112, 78), em=.25); light("POINT", (1.5, 7.6, 5.6), 190, WARM, .3); box(T((1.4, 10.2, 1.3)), (2.4, .8, 2.6), (150, 120, 92)); box(T((1.45, 9.9, 3.5)), (1.8, .6, 1.8), (244, 242, 236)); box(T((1.45, 9.55, 3.5)), (.3, .1, 1.85), YEL); box(T((1.45, 9.5, 4.55)), (1.0, .2, .5), YEL, ball=True)
    fig("Mum", -.75, 9.2 + .5 * u, 0, 0, "-", (44, -8), (44, -8)); his(T((-.75, 7.8 + .5 * u, 1.55)), t=t); fig("Boy", -1.75, 3.8 + 2.4 * t, 0, 170, "n", step=W_(t, 30, 2.2)); g = sm(.45, .95, t); box(T((-.95 + 1.8 * g, 8.9 - .2 * (1 - g), 3.5)), (.3 + 3.3 * g, .2, 6.9), (120, 78, 58)) if g > 0 else None
    fig("Gran", -2.7, 6.0, 0, 60, "o"); box(T((-1.6, -.9, TABLE + .2)), (.4, .4, .45), (236, 232, 224)); view((-.2, -5.2, 3.5), (.4, 8, 3.4), 44, .14, u)
def r13(u, t):
    tea(table=False, banner=False, t=t, gold=.35 + .65 * sm(0, .5, t)); box(T((0, 10.65, 3.6)), (4.0, .1, 7.0), (255, 236, 196), em=.5); box(T((1.35, 9.9, 1.3)), (1.9, .8, 2.6), (150, 120, 92)); box(T((1.45, 9.6, 3.2)), (1.4, .6, 1.3), (244, 242, 236)); box(T((1.1, 9.2, 2.6)) @ R("Y", 30), (.2, .1, 1.1), YEL); box(T((1.75, 9.2, 2.55)) @ R("Y", -24), (.2, .1, 1.1), YEL)
    a = 1.5 * t; fig("Mum", 0, 5.4 - a, 0, 0, "O", (44, -8), (44, -8), lean=-6 - 5 * sm(.5, .8, t), step=W_(t, 24, 1.8)); forty(T((0, 3.8 - a, 1.55)), t=t); light("POINT", (0, 3.1 - a, 3.6), 120, (1, .74, .34), .4); [box(T((s * 2.3, 1.2, 3.6)), (.6, .4, 8), (92, 60, 46)) for s in (-1, 1)]; view((0, -4.4 - .6 * a, 3.1), (0, 5 - a, 3.2), 44, .06, u)
def r14(u, t): tea(banner=False, t=t, lit=.45); forty(T((0, 0, TABLE + .6 * (1 - sm(0, .3, t)))), t=t); fig("Mum", 0, 2.4, 0, 0, "u", lean=8); light("POINT", (0, -.4, TOP + .9), 90, WARM, .4); view((0, -4.4, 3.35), (0, 1, 3.6), 44, .26, u, 1.5)
def r15(u, t):
    tea(t=t, gold=.6); forty(T((0, .3, TABLE)), t=t); j = lambda p, h=.8: h * abs(sn(t, 1.3, p)); arms = (170, 14)
    fig("Boy", 0, 3.0, 1.2 * sm(0, .35, t) + j(.1, .3), 0, "O", arms, arms); fig("F1", -1.95, 3.4, .5 + j(.2), 12, "O", arms, arms); fig("F2", 2.0, 3.6, .5 + j(.35), -12, "O", arms, arms); fig("Mum", 1.6, 6.6, .9 + j(.15, .4), -8, "O", arms, arms); fig("Gran", -1.6, 6.4, 1.0 + j(.3, .3), 8, "O", (140, 20), (140, 20)); fig("Baker", 3.1, 9.4, 1.5, -10, "n")
    [box(T((-2.8 + (i * .77) % 5.6, 1 + i % 5, 8.2 - ((t * 2.6 + i * .53) % 5))) @ R("Y", 60 * sn(t, 1, i / 5)), (.12, .04, .5), [(206, 92, 84), (124, 160, 116), (236, 228, 210)][i % 3]) for i in range(26)]; view((0, -6.4, 3.0), (0, 3, 3.9), 54, .2, u, 1.5)
def r16(u, t): tea(t=t, banner=False, lit=.6, gold=.5); g = sm(.12, .4, t); forty(T((0, -.3, TABLE - .55)), t=t, wind=-38 * sm(.35, .6, t)); fig("Boy", 0, 2.1, 1.2, 0, "o", lean=-14 + 32 * g, down=-6); fig("F1", -2.1, 3.8, .7, 30, "O"); fig("F2", 2.1, 4.0, .7, -30, "O"); view((0, -4.0, 3.9), (0, 2, 4.15), 44, .18, u)
def r17(u, t): k = min(1, t / .72); tea(banner=False, t=t, lit=.36 - .24 * k); forty(T((0, 0, TABLE)), out_=1.05 * k, t=t); light("POINT", (-.5, -.4, TOP + .9), 80 * (1 - k) + .1, WARM, .4); fig("Mum", 0, 2.4, 0, 0, "u", lean=8); [smoke(p[0], p[1], p[2] + .5, t + i * .1, 3) for i, p in enumerate(spots()[::4]) if (1.1 - p[0]) / 2.2 < k]; view((.8, -4.4, 3.35), (0, 1, 3.6), 44, .15, u)
def r18(u, t):
    x = -2.3 + 1.7 * t; bx, by = .6 + 1.5 * sn(t, .6), 2.0; night((x + .6, 5.0, 2.3), (bx, by, .4), t, top=False, e=420); box(T((1.2, 4.6, 1.0)), (3.2, 2.2, 2.0), (126, 104, 82)); pp("ca_box", T((1.2, 4.6, TABLE))); box(T((-2.9, 8.6, 3.4)), (2.6, .2, 6.6), (30, 30, 28)); fig("Boy", x, 6.4 - .8 * t, .12 * abs(sn(t, 1.6)), 14, "u", (62, 4), (30, 20), lean=10, night=True, step=W_(t, 24, 1.6)); torch_at(x - .75, 5.0 - .8 * t, 2.35, 10); [box(T((x_, -1.2, 1.0)), (.22, .22, 2.6), (60, 50, 42)) for x_ in (1.9, 2.7)]; box(T((2.3, -1.2, 2.2)), (1.5, .6, .2), (60, 50, 42)); view((0, -5.4, 2.6), (-.2, 5, 3.0), 50, .14, u)
def r19(u, t):
    night((-1.9 + .4 * sn(t, .9), -1.6, 2.6), (.1 + .7 * sm(.85, 1.15, t), -.1, 2.7), t); pp("ca_cake_cut", T((0, -.1, TABLE))); [pp("ca_stub", T((p[0], p[1] - .1, TABLE + p[2] - .02))) for p in spots() if not (p[0] > .2 and p[1] < -.25)]; h_ = 1.2 + 1.1 * sm(0, .4, t); fig("Boy", .3, 2.2, 1.2, -6, "u", (150, -6), (40, 0), lean=16 * sm(.45, .85, t), down=8, night=True); pp("ca_cover", T((1.5, .5, TABLE + h_)) @ R("Y", 24)); torch_at(-1.7, -1.3, 2.2, -50); view((-.3, -5.6, 3.3), (.1, 1, 3.3), 44, .12, u)
def r20(u, t): a = sm(0, .45, t); night((-1.3, 2.4, 3.4), (-2.5 + 3.4 * a, 3.4 - 1.6 * a, 2.9), t, top=False, e=380); box(T((1.35, 2.2, 1.0)), (2.6, 2.4, 2.0), (126, 104, 82)); pp("ca_box", T((1.35, 2.2, TABLE)) @ Matrix.Scale(.86, 4)); fig("Boy", -1.1 + .25 * sm(.5, .75, t), 3.6, 1.1 * sm(.5, .75, t), -40 + 74 * a, "o", (70, 0), (20, 10), night=True, step=W_(t, 18, 1.8)); torch_at(-1.0, 2.1, 2.7 + 1.0 * sm(.5, .75, t), 40); view((.3, -6.6, 3.1), (.3, 3, 3.1), 46, .1, u)
def r21(u, t):
    night((-1.7, -2.4, 4.4), (0, 0, 3.0), t); pp("ca_box", T((0, 0, TABLE)), skip=()) ; a = sm(.05, .5, t); box(T((-.9 + 1.0 * a, -1.62, 3.05)), (1.9, .05, .95), (250, 246, 234)); words("MUM", T((-.9 + 1.0 * a, -1.67, 3.25)), .46, (70, 50, 40)); words("FOR TOMORROW", T((-.9 + 1.0 * a, -1.67, 2.83)), .2, (70, 50, 40)); box(T((.6 + 1.5 * a, -1.75, 3.0 - 1.4 * a)) @ R("Y", 20 + 60 * a), (.24, .06, 1.9), YEL)
    fig("Boy", 0, 1.9, 1.2 + .1 * sm(.5, .9, t), 0, "-" if t < .9 else "u", (20, 4), (50 - 40 * a, 10), lean=20 * sm(.5, .9, t), down=14 * sm(.5, .9, t), night=True); view((0, -6.6, 3.5), (0, 1, 3.2), 44, .07, u)
def r22(u, t): b_ = sm(.6, 1.0, t); night((-1.6, -2.0, 4.6 - 1.4 * b_), (0, .8, 4.2), t); pp("ca_box", T((0, -.4, TABLE - .5)), skip=()); fig("Boy", .1, 1.9, 1.2, 14, "u", (40 + 14 * b_, 6), (10, 6), lean=-10 * (1 - b_) + 18 * b_, down=-24 * (1 - b_) + 16 * b_, night=True); torch_at(-1.6 + .1 * b_, -.6, 3.6 - 1.4 * b_, -30); [box(T((-1.5 + i * 1.1 + .2 * sn(t, .4), 8.6, 6 + .3 * (i % 2))) @ R("Y", 30 * i), (.8, .05, .3), (74, 86, 76), ball=True) for i in range(5)]; view((0, -4.4, 4.0), (.05, 1.6, 4.2), 44, .18, u)
def r23(u, t):
    a, f_ = sm(0, .4, t), sm(.38, .62, t); night((-2.2, -2.2, 2.7), (.2, 0, 3.0), t); pp("ca_box", T((0, 0, TABLE)), skip=("bow",) if t > .12 else (), moves={"lid": T((0, 1.6 * a, 1.5 * a)) @ R("X", -50 * a), "front": T((0, -1.495, 0)) @ R("X", 88 * f_) @ T((0, 1.495, 0))}); cake_at(T((0, 0, TABLE + .05)), "mum", lit=False); pp("ca_tissue", T((0, 0, TABLE + .05 + BOARD + RAD))); fig("Boy", .35, 2.9, 1.2, -6, "u" if t < .6 else "-", (120, -4), (120, -4), night=True, down=6 * f_); view((-.8, -6.0, 3.5), (.05, 1, 3.5), 45, .14, u)
def r24(u, t): night((-2.3 + 2.6 * u, -1.9, 2.75 + .7 * u), (-.4 + .9 * u, -.4, 2.7 + .4 * u), t); cake("mum", tissue=True); fig("Boy", .75, 1.85, 1.2, -6, "-", lean=14, down=-6, turn=-12 + 24 * u, night=True); view((0, -3.7, 3.05), (.1, 1, 3.4), 44, .09, u)
def r25(u, t): x = .9 * (-1 + 2 * sm(.1, .62, t) - 2 * sm(.75, 1.1, t) + 1.0 * sm(1.2, 1.4, t)); night((x * 1.6, -1.6, 3.5), (x * .7, -.4, 2.9), t); cake("mum", tissue=True); fig("Boy", x, 2.1, 1.2, -x * 16, "o" if int(t * 6) % 2 else "-", lean=16, down=0, night=True); view((0, -4.9, 3.8), (0, 1, 3.75), 44, .18, u)
def r26(u, t): night((-1.5, -1.4, 3.4), (0, 1.0, 4.4), t, top=False); a = sm(0, .4, t); box(T((-1.45, 6.0, 1.0)), (2.8, 2.2, 2.0), (126, 104, 82)); pp("ca_cake_cut", T((-1.35, 6.0, TABLE + .7)) @ Matrix.Scale(1.1, 4)); [pp("ca_stub", T((-1.35 + p[0] * 1.1, 6.0 + p[1] * 1.1, TABLE + .7 + p[2] * 1.1))) for p in spots() if not (p[0] > .2 and p[1] < -.25)]; light("POINT", (-1.0, 3.8, 5.2), 45, (1, .9, .72), .1); fig("Boy", .25 + .3 * a, 1.0 + .7 * a, 1.2, 0, "-" if t < .45 else "o", lean=12 - 20 * a, night=True); view((.2, -2.9, 4.4), (.2, 1.4, 4.55), 40, .12, u)
def r27(u, t): a = sm(.35, 1.0, t); night((-1.9, -1.7, 3.6), (0, .1, 3.5), t); cake("mum"); pp("ca_tissue", T((1.5 * a, -.3 * a, TOP + .9 * math.sin(math.pi * min(1, a * .8)) - .5 * a)) @ R("Y", 70 * a)); fig("Boy", 0, 1.95, 1.2, 0, "-", lean=8, down=-2, night=True); x = 2.3 - 1.75 * sm(0, .35, t) + 1.9 * sm(.45, .85, t); box(T((x + .8, -.1, 3.55)) @ R("Y", 8), (1.6, .62, .62), CREAM); box(T((x - .06, -.1, 3.66)) @ R("Y", 8), (.16, .56, .56), SK); view((0, -3.3, 3.35), (0, 1, 3.7), 42, .24, u)
def r28(u, t): b_ = sm(0, .55, t); k = 1 - .62 * sm(1.5, 2.1, t); night((-1.9, -1.7, 3.6), (0, .3, 3.7), t, e=230 * k); cake("mum"); fig("Boy", 0, 1.75, 1.5 - .3 * b_, 0, "-" if t < .55 else "o" if t < 1.6 else "n", lean=14, down=-10, night=True); view((0, -2.95, 3.35), (0, 1, 3.75), 40, .10, u)
def r29(u, t): day(t); a = sm(0, .65, t); cake_at(T((0, 0, TABLE)), "mum"); fig("Mum", 1.1 * (1 - a), 2.9 + .9 * (1 - a), 0, -14 * (1 - a), "O", (20, 40), (20, 40), step=W_(t, 18, 1.8) * (1 - a)); fig("F1", -1.75, 3.2, .4, 24, "O", (40, 10), (60, -10)); fig("F2", 1.95 + .3 * (1 - a), 3.6, .4, -24, "O" if t < .7 else "-", (60, -10), (40, 10)); fig("Gran", -1.5, 7.2, 1.2, 8, "u"); fig("Baker", 1.5, 7.6, 1.0, -8, "-"); view((0, -6.3, 3.95), (0, 2, 3.8), 46, .14, u, 0, .05)
def r30(u, t):
    day(t, table=False); s_ = 6 * sn(t, .7); m_ = lambda p: "O" if sn(t, 2.2, p) > 0 else "o"; fig("Baker", -1.7, 4.0, 0, 16 + s_, m_(0), (34, -26), (34, -26)); pp("ca_cap", T((-1.55, 2.4, 2.4))); fig("Gran", .1, 4.6, 0, 8 + s_, m_(.3) if t > .35 else "n", (20, -30), (10, 10)); fig("Boy", 1.5, 3.4, .3, -4, "-", morning=True); fig("F1", 2.6, 6.2, .5, -10 + s_, m_(.5))
    box(T((1.9, -1.4, 2.3)), (1.9, 1, 2.0), YEL); box(T((1.75, -1.4, 3.85)), (1.15, 1.15, 1.1), DARK, ball=True); view((0, -5.6, 3.6), (0, 4, 3.4), 44, .12, u)
def r31(u, t): day(t); b_ = sm(.2, .5, t); lit = t < .42; cake_at(T((0, -.2, TABLE - .5)), "mum", lit=False); lit and pp("ca_flame", T((0, -.2, TABLE - .5 + BOARD + RAD + .56)) @ R("X", -30 * b_)); (not lit) and [box(T((.62 + .14 * i + .05 * sn(t, .7, i / 3), -.2, 3.2 + .2 * i + .3 * t)), (.05, .05, .16), (226, 218, 206), ball=True) for i in range(4)]; fig("Mum", 0, 2.6 - .3 * b_, 0, 0, "-" if t < .3 else "o", lean=6 + 16 * b_, down=4); fig("Boy", 1.8, 4.2, .8, -10, "-", morning=True); view((0, -4.9, 3.8), (.1, 2, 3.35), 46, .12, u)
def r32(u, t): day(t, table=False); a = sm(0, .4, t); fig("Mum", 0, 1.6, 0, 0, "u", lean=14 * (1 - a), down=26 * (1 - a)); [box(T((.02 * i + .05 * sn(t, .7, i / 3), .1, 2.9 + .16 * i + .3 * t)), (.05, .05, .14), (226, 218, 206), ball=True) for i in range(5)]; view((0, -2.9, 4.45), (0, 1.4, 4.6), 38, .07, u)
def r33(u, t): day(t, table=False); a = sm(0, .4, t); c_ = 24 + 18 * sn(t, 3); fig("Boy", 0, 2.2 + .7 * a, .5, 8, "u" if t < .5 else "n", (10 - 50 * sm(.3, .6, t), -6), (4, 4), morning=True, step=16 * (1 - a)); fig("F1", -1.9, 4.2, .4, 20, "O", (70, -c_), (70, -c_)); fig("F2", 2.0, 4.4, .4, -20, "O", (70, -c_), (70, -c_)); view((.2, -2.6, 3.4), (0, 2.4, 3.55), 46, .18, u)
def r34(u, t): day(t); cake_at(T((-.5, 0, TABLE)), "mum", lit=False); a = sm(0, .4, t); fig("Gran", -1.1 + .1 * sn(t, .8), 7.4, .9, 0, "u"); fig("Mum", -1.1 + .1 * sn(t, .8), 6.3, .5, 180, "u", (70, -20), (70, -20)); fig("Boy", 1.15 - .45 * a, 2.3, 1.2, 22, "-", (72, -8), (6, 6), lean=8 + 14 * a, morning=True); pp("ca_stub", T((.3, .1 - .1 * a, 3.05 + .3 * (1 - a))) @ Matrix.Scale(1.5, 4)); view((0, -6.0, 3.7), (0, 2, 3.6), 45, .14, u)
def r35(u, t):
    day(t); cake("mum"); p = spots()[20 + 0]; g = sm(.25, .55, t); f_ = sm(.5, .85, t); fig("Boy", .55, 2.0, 1.2, 0, "-" if t < .55 else "n", lean=12, morning=True); fig("Gran", -1.7 + .2 * sn(t, 1), 6.8, 1.2, 10, "u"); x, y, z = p[0], p[1], TABLE + p[2]
    pp("ca_stub", T((x + .25 * f_, y - .62 * f_, z - .95 * f_ * f_)) @ R("X", 25 * g + 65 * f_) @ R("Y", 20 * g) @ Matrix.Scale(1.5, 4)); ax = 1.0 * sm(0, .3, t); box(T((1.5 + ax, -.8, 3.15)) @ R("Y", 10), (1.7, .6, .6), GOWN); box(T((.62 + ax, -.8, 3.3)) @ R("Y", 10), (.16, .54, .54), SK); view((0, -3.6, 3.3), (0, 1, 3.55), 43, .15, u)
def r36(u, t):
    if t > SHOW: return black()
    day(t); cake_at(T((0, 0, TABLE)), "mum", lit=False, fallen=True); a = sm(0, .4, t); fig("Boy", .4, 2.1, 1.2, face="n", ra=(58, -36), la=(58, -30), down=20 - 16 * a, morning=True); fig("Mum", -1.85 + .15 * sn(t, .7), 4.7, .5, 8 + 8 * sn(t, .7), "u", la=(10 + 72 * sm(.65, 1.0, t), -4), ra=(8, 30)); fig("Gran", 1.95, 7.2, .9 + .15 * abs(sn(t, 1)), 24, "u", ra=(20, 50))
    box(T((.3, .42, 3.30)), (1.36, .5, 1.05), (236, 230, 216)); [pp("ca_stub", T((-.15 + .22 * i, .42 + .06 * (i % 2), 3.76 + .05 * (i % 2))) @ R("Y", i * 11 - 22)) for i in range(5)]; view((0, -5.7, 3.95), (0, 2, 3.35), 46, -.14, u, 0, .05)
def black(): view((0, -900, 0), (0, -901, 0), 40); bg.inputs[1].default_value = 0
# ---- times from the plan
J = json.load(open(root / "projects/candles/words.json", encoding="utf-8-sig")); nz = lambda s: re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'")); START, i_ = [], 0
for l_ in open(root / "projects/candles/shots.md", encoding="utf-8"):
    if not re.match(r"\| s\d+ \|", l_): continue
    START.append(J["words"][i_]["t"]); k_ = sum(1 for q in l_.split("|")[2].split() if nz(q)); i_ += k_
assert len(START) == 36 and i_ == len(J["words"]), (len(START), i_, len(J["words"])); START[0] = 0.0; END = J["speech_end"] + .8; START.append(END); SHOW = 99
sc.render.resolution_x, sc.render.resolution_y = 360, 640; sc.eevee.taa_render_samples = 8; cam.data.type = "PERSP"; cam.data.sensor_fit = "VERTICAL"
def setup(n):
    c, e_ = ((.15, .19, .165), .75) if 18 <= n <= 28 else ((.62, .56, .48), .7) if n >= 29 else ((.86, .80, .70), .75) if 4 <= n <= 7 else ((.30, .22, .18), .28 if n == 17 else .45); bg.inputs[0].default_value = (*c, 1); bg.inputs[1].default_value = e_
for n in range(_lo, _hi + 1):
    d = START[n] - START[n - 1]
    for k in range(max(1, math.ceil(d * FPS))):
        t = k / FPS; TMP = []; setup(n); globals()[f"r{n}"](min(1, t / d), t); bpy.context.view_layer.update(); sc.render.filepath = str(out / f"s{n:02d}_{int(t / d * 100):02d}.png"); bpy.ops.render.render(write_still=True)
        for o in TMP:
            data = o.data; kind = o.type; bpy.data.objects.remove(o)
            if kind == "LIGHT": bpy.data.lights.remove(data)
    print("shot", n, flush=True)

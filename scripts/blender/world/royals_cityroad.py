"""royals set 9: the road up to the royal city at night, the ending ("I walked up the road to the royal city. Barefoot.
Lina's ribbon on my wrist... Every window glowed gold. Boom. One went dark. Boom. Then ten. Boom. Then the whole city.").
The paved road climbs from the plain to the ramp up the plateau cliff and the great gate (royals_world.GATE); behind it
the royal city's gold windows rise in tiers to the palace and its crystal crown. Gold statues of kings line the ramp,
banners and lamps line the road, guards hold the gate, gold students crowd the wall walk to watch.
Variant ROYALS_VARIANT=dark: every gold window and lamp out, only the crystal (and Ren's white light) left.
Run:  blender -b -P scripts/blender/world/royals_cityroad.py -- <out.png> [scale%] [views] [project dir]
Views: wide (low behind Ren up the road to the gate and the city), gate (the gate, guards and the watchers on the
wall), front (Ren walking towards us, white light, the road behind him), high (crane over the ramp: the whole city)."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wkit as W
from wkit import hexc
import royals_world as RW
from royals_world import P, T, B, C, R, GOLD, TRIM

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT, SCALE = W.args("out/blender/royals_cityroad.png")
VIEW = A[2] if len(A) > 2 else "wide"; PROJ = A[3] if len(A) > 3 else "projects/royals"
DARK = os.environ.get("ROYALS_VARIANT") == "dark"
DAY = os.environ.get("ROYALS_VARIANT") == "day"                                                 # day: the royal town lived in (plaza, market, avenue)
scn = W.scene(); rng = random.Random(99)
RW.build(look="day" if DAY else "night", academy_d="far", gray="far", city="full", road="full", snow=False)

GX, GY = RW.GATE; CZ = RW.CITY_Z
RAMP0, RAMP1 = 146.0, 190.0                                   # the ramp climbs the cliff from y 146 (ground) to 190 (plateau)
def rz(y): return 0.0 if y < RAMP0 else CZ if y > RAMP1 else (y - RAMP0) / (RAMP1 - RAMP0) * CZ
SLOPE = math.atan2(CZ, RAMP1 - RAMP0)
STONE = RW.WHITE_STONE(); IRON = P("#2a2624", rough=0.45)

# ------------------------------------------------------------------ the road: kerbs, a royal milestone arch, gold statues up the ramp
for s in (-1, 1):
    B((0.6, 80, 0.5), (GX + s * 5.3, 105, 0.25), STONE, bevel=0.03)                                     # kerbs on the flat
    B((0.6, 47, 1.0), (GX + s * 5.3, (RAMP0 + RAMP1) / 2, CZ / 2 + 0.4), STONE, rot=(SLOPE, 0, 0), bevel=0.03)   # ramp parapets
AY = 120.0                                                                                       # the arch where royal land begins
for s in (-1, 1): B((2.0, 2.0, 9.0), (GX + s * 6.6, AY, 4.5), STONE, bevel=0.05)
B((15.2, 2.2, 1.6), (GX, AY, 9.8), STONE, bevel=0.05); B((15.6, 2.4, 0.3), (GX, AY, 10.75), GOLD(), bevel=0.02)
RW.sun_crest(GX, AY - 1.15, 9.8, 0.9)
W.text("ROYAL CITY", (GX, AY - 1.12, 9.45), 0.42, P("#6a4a10")).location.z = 9.2
for s in (-1, 1): RW.banner(GX + s * 6.6, AY - 1.05, 6.4, 1.4, 4.0)
for k in range(5):                                                                               # gold kings with raised swords, up both sides of the ramp
    y = RAMP0 + 4 + k * 8.5; z = rz(y)
    for s in (-1, 1):
        x = GX + s * 7.4
        B((1.4, 1.4, 1.4), (x, y, z + 0.7), STONE, bevel=0.04)
        u = 0.36; GS = P("#d9a93c", rough=0.25)
        for (sz, off) in (((u, u, 2 * u), (-u / 2, 0, 1.4 + u)), ((u, u, 2 * u), (u / 2, 0, 1.4 + u)), ((2 * u, u, 2 * u), (0, 0, 1.4 + 3 * u)),
                          ((u, u, 2 * u), (-1.5 * u, 0, 1.4 + 3 * u)), ((1.2 * u, 1.2 * u, 1.2 * u), (0, 0, 1.4 + 4.6 * u))):
            B(sz, (x + off[0], y + off[1], z + off[2]), GS, bevel=0.01)
        B((u, u, 2 * u), (x + 1.5 * u, y, z + 1.4 + 4.0 * u), GS, rot=(0, R(s * 150), 0), bevel=0.01)    # sword arm up
        B((0.08, 0.08, 1.2), (x + 1.5 * u, y, z + 1.4 + 6.0 * u), GS, bevel=0)
# a pair of guard posts at the ramp foot, torches on the gate towers
for s in (-1, 1):
    B((2.0, 2.0, 2.6), (GX + s * 9.0, RAMP0 - 6, 1.3), STONE, bevel=0.04); W.prism("post", 2.4, 2.4, 1.0, (GX + s * 9.0, RAMP0 - 6, 2.6), RW.SLATE(), rot_z=0)
    for z_ in (CZ + 6.0, CZ + 11.0):
        C(0.08, 0.8, (GX + s * 6.2, GY - 2.8, z_), IRON, verts=8)
        RW.cone(0.2, 0.6, (GX + s * 6.2, GY - 2.8, z_ + 0.7), P("#ff9a30", emit="#ffb040", strength=25), verts=4)
        if not DARK: W.light("torchL", "POINT", (GX + s * 6.2, GY - 3.2, z_ + 0.8), hexc("#ff9a40"), 500, 0.3)

# ------------------------------------------------------------------ people: guards at the gate, gold students along the wall walk, Ren on the road
import r6
cast = r6.load_cast(PROJ) if RW.PEOPLE else {}   # the storyboard stages its own cast
REN = (GX + 0.6, 128.0)
ren_ = r6.avatar("ren", cast["ren"], (REN[0], REN[1], 0.09), yaw=180, pose="walk", face="determined") if "ren" in cast else None
if ren_:   # zaiyh: his eyes glow white on the walk, the duel's eyes (fight_test.eye_glow): a hot dot and a soft halo under the fringe
    import bpy
    from mathutils import Vector as _V
    hd = next(c for c in ren_.children_recursive if c.type == "MESH" and c.name.startswith("head"))
    bb = [_V(v) for v in hd.bound_box]; lo = _V([min(v[i] for v in bb) for i in range(3)]); hi = _V([max(v[i] for v in bb) for i in range(3)]); sz = hi - lo; mid = (lo + hi) / 2
    hot = W.mat("eyeHot", (0.95, 0.97, 1.0), emit=(0.95, 0.97, 1.0), strength=30.0); halo = W.mat("eyeHalo", (0.55, 0.58, 0.66), emit=(0.55, 0.58, 0.66), strength=4.0)
    for s in (-1, 1):
        at = (mid.x + s * 0.12 * sz.x, lo.y + 0.05 * sz.y, mid.z + 0.08 * sz.z)
        for m, rr in ((hot, 0.07), (halo, 0.16)):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=rr * sz.x, segments=12, ring_count=6, location=at)
            o = bpy.context.object; o.scale = (1, 0.25, 0.7); o.data.materials.append(m); o.parent = hd
WH = (1, 1, 1)
B((0.12, 0.04, 0.08), (REN[0] + 0.55, REN[1] + 0.0, 0.62), P("#3a6ae8", emit="#3a6ae8", strength=0.5), bevel=0)   # Lina's blue ribbon on his wrist
W.light("renWhite", "POINT", (REN[0], REN[1], 1.2), WH, 300, 0.6)
import royals_rage as RR                                                                          # the aura zaiyh approved at the hut, calmer: he walks in it
RR.RENXY[:] = [REN[0], REN[1]]; _ca, _cb = [], []
A_RIM = P("#ff3a3a", emit="#ff2a2a", strength=1.8); A_BODY = P("#f2f5ff", emit="#eef2ff", strength=1.6); A_CORE = P("#ffffff", emit="#ffffff", strength=2.8)
for (lat, z, w, hh, n, depth) in ((0.0, 0.0, 1.5, 2.55, 7, 0.32), (-0.62, 0.45, 0.62, 1.35, 4, 0.22), (0.62, 0.45, 0.62, 1.35, 4, 0.22),
                                  (0.0, 1.15, 0.95, 1.6, 5, 0.26)):   # the hut's silhouette shape (zaiyh approved it); the two-card copy read as flat strips
    sd = rng.random() * 1000
    for (m, sc, dy) in ((A_RIM, 1.0, 0.0), (A_BODY, 0.84, 0.012), (A_CORE, 0.58, 0.024)):
        o = RR.flame_card(w * sc, hh * (0.6 + 0.4 * sc), n, m, sd); RR.CARDS.append((o, lat, depth - dy, z + (1 - sc) * 0.05)); _ca.append(o)
        o = RR.flame_card(w * sc, hh * (0.6 + 0.4 * sc), n, m, sd + 777); RR.CARDS.append((o, lat, depth - dy, z + (1 - sc) * 0.05)); _cb.append(o)   # the 2nd drawing
# red lightning spiralling round his body inside the aura (zaiyh 2026-12-10): two jagged helices, a white-hot core in a fat
# red glow, plus short red bolts crackling off him, as the hut rage bolts
from mathutils import Vector
L_HOT = P("#ffffff", emit="#ffffff", strength=4.0); L_RED = RR.glow("roadBoltRed", "#ff2020", 1.4, 0.35)
def _tube(pts, r, m):
    for a, b in zip(pts, pts[1:]):
        d = b - a; o = C(r, d.length * 1.08, tuple((a + b) / 2), m, verts=6); RR.point(o, d)
eb = RR.group(_cb, "roadCardsB"); eb.scale = (0, 0, 0); RR.VARS.append([RR.group(_ca, "roadCardsA"), eb])   # the flames swap on 2s
def _lightning(g):
    for ph in (0.0, math.pi):
        pts = [Vector((REN[0] + math.cos(ph + t * 3.6 * math.pi) * (0.75 - 0.15 * t) + g.uniform(-0.06, 0.06),
                       REN[1] + math.sin(ph + t * 3.6 * math.pi) * (0.75 - 0.15 * t) + g.uniform(-0.06, 0.06), 0.15 + t * 2.5 + g.uniform(-0.05, 0.05)))
               for t in [i / 36 for i in range(37)]]
        _tube(pts, 0.012, L_HOT); _tube(pts, 0.05, L_RED)
    for k in range(10):
        a = g.uniform(0, 2 * math.pi); d = Vector((math.cos(a), math.sin(a), g.uniform(0.1, 0.9))).normalized(); s = Vector((REN[0] + math.cos(a) * 0.5, REN[1] + math.sin(a) * 0.5, g.uniform(0.3, 2.2)))
        side = d.cross(Vector((0, 0, 1))).normalized(); L = g.uniform(0.4, 1.0)
        pts = [s + d * L * j / 6 + side * (0 if j in (0, 6) else g.uniform(-1, 1) * L * 0.1) for j in range(7)]
        _tube(pts, 0.008, L_HOT); _tube(pts, 0.035, L_RED)
import random as _rnd
_sets = []
for v, g in enumerate((rng, _rnd.Random(5100), _rnd.Random(5200))):   # three drawings of the lightning, redrawn on 2s
    _b = set(bpy.data.objects); _lightning(g); e = RR.group(set(bpy.data.objects) - _b, f"roadBolts{v}")
    if v: e.scale = (0, 0, 0)
    _sets.append(e)
RR.VARS.append(_sets)
_b = set(bpy.data.objects)
for k in range(18):                                                                              # his white light: small sparks rising off him
    a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0.7, 1.5)
    B((0.018, 0.018, 0.018), (REN[0] + math.cos(a) * r, REN[1] + math.sin(a) * r, rng.uniform(0.2, 2.6)), P("#ffffff", emit="#ffffff", strength=6), bevel=0)
RR.SPINS.append((RR.group(set(bpy.data.objects) - _b, "roadSparks", (REN[0], REN[1], 0.0)), 0.09))
RR.PULSE.append(bpy.data.objects["renWhite"])
ppl = [("royal_guard", GX + s * 2.4, GY - 1.5, 0, "stand", "stern", rz(GY - 1.5) + 0.3) for s in (-1, 1)]
ppl += [(("gold_student_a", "gold_student_b")[k % 2], (GX - 30 + k * 2.4) if k < 10 else (GX + 8 + (k - 10) * 2.4), GY - 0.4, 0, ("stand", "pointSide", "talkHands")[k % 3],
         ("smug", "laugh", "shocked", "neutralTalk")[k % 4], CZ + 10.0) for k in range(20)]
RW.extras(cast, ppl, seed=99)

RW.populate(cast, (GX, 200.0), radius=60, seed=98, limit=15) if not DAY else RW.populate(cast, (GX, 268.0), radius=36, seed=99, limit=22, avoid=((GX + 3.5, 261.9), (GX, 198.0)))

if DARK:   # the whole city goes dark: every gold window and lamp out; only the crystal keeps burning
    for k_, m in RW._M.items():
        if k_[1] in ("#ffc461", "#ffb040", "#ffc050"): m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.0
    for o in list(scn.objects):
        if o.type == "LIGHT" and o.name.startswith(("lampL", "torchL")): o.data.energy = 0.0

if __name__ == "__main__":
    VIEWS = {"wide":  ((REN[0] - 1.0, REN[1] - 5.0, 1.1), (GX, 230.0, CZ + 14.0), 22, 0),
             "gate":  ((GX + 6.0, RAMP0 + 18.0, rz(RAMP0 + 18) + 3.0), (GX, GY, CZ + 7.0), 24, 0),
             "front": ((REN[0] + 0.3, REN[1] + 4.2, 1.3), (REN[0], REN[1], 1.2), 35, 2.8),
             "high":  ((GX + 26.0, 92.0, 34.0), (GX + 30.0, 250.0, CZ + 10.0), 20, 0),
             "land":  ((390.0, 120.0, 85.0), (190.0, 320.0, 20.0), 18, 0)}   # aerial: the royal plateau, the lake under its cliff, the mountains behind
    if DAY:   # the royal town by day: the fountain plaza and market ring, the avenue of carriages
        Z_ = RW.CITY_Z + 0.2   # the plateau; cameras placed from royal_grounds' layout (plaza at (GX, 268), stalls at r 16.5, benches r 9, carriages at GX +-2.8)
        VIEWS = {"plaza":  ((GX, 244.0, Z_ + 12.0), (GX, 268.0, Z_), 22, 0),                 # high over the avenue end: fountain, ring of stalls
                 "market": ((GX + 3.5, 261.9, Z_ + 1.7), (GX + 15.7, 273.1, Z_ + 1.3), 24, 0),   # eye level by the fountain, looking at the stalls
                 "avenue": ((GX, 198.0, Z_ + 1.7), (GX, 268.0, Z_ + 3.0), 26, 0)}               # down the avenue centre, between the carriages
    base = os.path.splitext(OUT)[0] + ("_dark" if DARK else "_day" if DAY else "")
    for v in VIEW.split(","):
        p_, a_, l_, fs = VIEWS[v]
        RR.face_aura(p_)                                                                          # his aura turns to this shot's camera
        W.render(f"{base}_{v}.png", SCALE, W.camera(p_, a_, lens=l_, fstop=fs), samples=32, exposure=0.8, save_blend=False)

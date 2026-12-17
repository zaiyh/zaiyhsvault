"""Graveyard with a chapel. x east (away from the train), y north. Rerun any time; python cemetery.py shots -> pictures only."""
import sys; sys.path.insert(0, ".."); from stoplib import Stop; s = Stop("cemetery", 0, 2)
import json, random; random.seed(4)
DB = json.load(open("_pal_cem.json"))
def P(n, k=0): return [v[0] for q, v in DB.items() if len(v) == 3 and (q.replace("PPID_", "").rsplit("_", 1)[0].endswith(n) or q.endswith(n))][k]
GATE, WARM, GREEN, BLUE = "(R=1.0,G=0.55,B=0.2,A=1.0)", "(R=1.0,G=0.6,B=0.25,A=1.0)", "(R=0.35,G=1.0,B=0.4,A=1.0)", "(R=0.3,G=0.5,B=1.0,A=1.0)"
CAMS = [[(-1120, 0, 170, 4, 12), (-700, 100, 170, 8, 35), (-300, -1000, 170, 2, 20), (1750, -100, 170, 6, 150)],
        [(150, 1062, 170, 2, 0), (1150, -1150, 170, 0, -35), (-900, -1800, 170, 3, 50), (1750, 1850, 170, 2, -120)],
        [(0, -2300, 3500, -60, 90), (300, 250, 170, 4, -125), (-900, 1750, 170, 2, -10), (-1150, -700, 170, 6, 30)]]
def shots(): [s.shots(f"cemetery_{i + 1}.png", c) for i, c in enumerate(CAMS)]
if "shots" in sys.argv: shots(); sys.exit()
WALL, WIN, DOOR, GABLE = P("Crypt_Wall_02b"), P("GothicRuins_WindowC_01"), P("GothicRuins_DoorC", -1), P("GothicRuins_RoofWall")
ROOF, SPIRE, PIL = P("GothicRuins_RoofS"), P("GothicRuins_RoofC_2"), P("Crypt_Corner_02_Three")
# ---- ground
GR, DI, MUD, FLAG = P("GroundFloors_CP_ColorGrass_Solid"), DB["PPID_CR_Legacy_BP_Dirt_Temp_Solid"][0], P("Dirt_Mud_Straight_a_SM"), P("Cemetery_Floor_05")
for i in range(4):
    for j in range(4): s.put("Ground", DI if i == 0 else GR, -2304 + 1152 * (i + .5), -2304 + 1152 * j, -2, 0, (2.25, 2.25, 1))
for k, (x, y, w, sx, sy, m) in enumerate([(-700, -350, 4, 2, 1.4, 0), (330, -330, -3, 2, 1.5, 1), (1400, -420, 5, 2.4, 1.9, 0), (1750, -1300, 3, 1.1, 1.6, 1), (60, -1500, -8, .9, 2.4, 0), (1180, -1550, 6, .7, 2.3, 1),
                        (-520, -2000, 9, 1.8, .7, 1), (-880, 600, 4, .8, 2.4, 1), (-300, 1640, -4, 2.2, .7, 0), (900, 1650, 3, 2.2, .65, 1), (1830, 700, -4, .75, 2.4, 0)]):
    s.put("Path", MUD if m else DI, x, y, k % 3 * .7, w, (sx, sy, 1))
for k, (x, y, w) in enumerate([(-980, 60, 2), (-460, 40, -3), (60, 60, 3), (590, 30, -2), (1120, 60, 4), (-650, 560, -35), (-640, 900, 8)]): s.fit("Flags", FLAG, x, y, -4, None, 90 if y < 100 else 0)
# ---- border: 580 high crypt wall, buttresses, dark pines behind
for i in range(6):
    c = -1920 + 768 * i
    s.put("Border", WALL, c, 2200, -6, 0, 1.5); s.put("Border", WALL, c, -2200, -6, 180, 1.5); s.put("Border", WALL, 2200, c, -6, 90, 1.5)
    e = c + 384
    if i in (0, 2, 4): s.fit("Border", PIL, e, 2170, 0, 640); s.fit("Border", PIL, e, -2170, 0, 640); s.fit("Border", PIL, 2170, e, 0, 640)
PINE, PINE2 = P("Asteria_DarkPine_Tree"), P("DarkPine_2_Tree1")
for i, c in enumerate((-1900, -950, 0, 950, 1900)):
    for x, y in ((c, 2420), (c + 200, -2420), (2420, c)): s.put("Pines", (PINE, PINE2)[i % 2], x, y, -60, i * 70, (1.05, .72)[i % 2] + .1 * (i % 3))
# ---- chapel: tower x -512..0, y 550..1062; nave x 0..1536, y 550..1574
for i in range(3):
    x = 256 + 512 * i
    s.put("Chapel", DOOR if i == 2 else WIN, x, 550, 0, 0); s.put("Chapel", WIN, x, 1574, 0, 180)
    s.put("Chapel", ROOF, x, 1062, 384, 0); s.put("Chapel", ROOF, x, 1062, 384, 180)
for y, p in ((806, DOOR), (1318, WIN)): s.put("Chapel", p, 0, y, 0, 90)
for y, p in ((806, WALL), (1318, WIN)): s.put("Chapel", p, 1536, y, 0, 90)
for x in (0, 1536): s.put("Chapel", GABLE, x, 806, 384, 90); s.put("Chapel", GABLE, x, 1318, 384, -90)
s.put("Chapel", DOOR, -512, 806, 0, 90); s.put("Chapel", WIN, -256, 550, 0, 0); s.put("Chapel", WIN, -256, 1062, 0, 180)
for x, y, w in ((-512, 806, 90), (0, 806, 90), (-256, 550, 0), (-256, 1062, 0)): s.put("Chapel", WIN, x, y, 384, w)
s.fit("Chapel", SPIRE, -256, 806, 768)
for x, y in ((-512, 550), (-512, 1062), (0, 1574), (1536, 550), (1536, 1574)): s.fit("Chapel", PIL, x, y, 0, 400)
DF = P("CAS_Dungeon_Floor_05"); s.fit("Chapel", DF, -256, 806, -24)
for i in range(3): s.put("Chapel", DF, 256 + 512 * i, 550, -2, 0); s.put("Chapel", DF, 256 + 512 * i, 1062, -2, 0)
s.fit("Chapel", DF, -256, 806, 378); s.fit("Chapel", P("ChurchBell"), -256, 806, 406)
BENCH = P('TRV_Bench_02')
for x, y, w in ((300, 840, 90), (520, 840, 90), (740, 850, 70), (300, 1290, 90), (560, 1330, 120)): s.put("Chapel", BENCH, x, y, 4, w, 1.1)
s.fit("Chapel", P("Mansion_Deco_Statue_06"), 1440, 1062, 4, 340, 90)
COF, COFB, CAND = P("WildWest_Coffin"), P("WildWest_Coffin_Body"), P("SDP_LightSource_Candles_A")
s.put("Chapel", P("Catacombs_Coffin_02"), 1270, 1062, 10, 90)
for x, y, z, k in ((1270, 1240, 4, 2.2), (1270, 890, 4, 2.2), (60, 640, 4, 2), (420, 1500, 4, 2)): s.put("Candles", CAND, x, y, z, 0, k)
# ---- gate: pillars, guardians, iron fence, gaps left for the beast
IRON, CROOK = P("IronFenceATall_A"), P("HAF_Mansion_Fence_03")
for y in (-330, 330): s.fit("Gate", PIL, -850, y, 0, 420); s.fit("Gate", P("GothicRuins_Grave_06"), -850, y, 412, 170, 0)
for y in (610, 1140, -610, -1140): s.put("Gate", IRON if abs(y) < 900 else CROOK, -850, y, 0, 90)
# ---- angel, crypts, hiding places
s.fit("Angel", P("Planter_Round"), 450, -330, 0, 95); s.fit("Angel", P("GardenStatueWings_A"), 450, -330, 80, 640, 90)
CAP, CR, TOMB = P("Crypt_Roof_01_Cap"), P("Crypt_Roof_01"), P("CAS_GothicGrave")
def crypt(x, y, w, k=.62):
    """small sealed family crypt; the barred door looks west (w=90) or south (w=0)"""
    h = 256 * k
    s.put("Crypt", P("Crypt_Wall_Door_03b"), *((x - h, y) if w else (x, y - h)), 0, w, k); s.put("Crypt", WALL, *((x + h, y) if w else (x, y + h)), 0, w, k)
    for a in (-h, h): s.put("Crypt", WALL, *((x, y + a) if w else (x + a, y)), 0, 90 - w, k)
    s.put("Crypt", CR, *((x, y - h) if w else (x + h, y)), 384 * k, 0 if w else 90, k); s.fit("Crypt", CAP, *((x - h, y) if w else (x, y - h)), 378 * k, 288 * k, w)
    s.cover.append([x, y, round(h), round(h), 400])
for c in ((-450, -780, 90), (1050, -800, 0), (-600, 1560, 0)): crypt(*c)
for x, y, w in ((-680, -1720, 90), (800, -1780, 0), (1880, 1200, 90), (300, -1000, 90)): s.put("Tombs", TOMB, x, y, 0, w, 1, True)
X, Y = 1600, -1500
s.put("Crypt", DOOR, X - 256, Y, 0, 90); s.put("Crypt", DOOR, X, Y + 256, 0, 0); s.put("Crypt", WALL, X, Y - 256, 0, 0); s.put("Crypt", WALL, X + 256, Y, 0, 90)
s.put("Crypt", P("Crypt_Roof_01"), X, Y - 256, 384); s.fit("Crypt", P("Crypt_Roof_01_Cap"), X - 270, Y, 378, None, 90); s.fit("Crypt", P("Crypt_Roof_01_Cap"), X + 270, Y, 378, None, -90)
for a in (-256, 256):
    for b in (-256, 256): s.fit("Crypt", PIL, X + a, Y + b, 0, 395)
s.fit("Crypt", DF, X, Y, -24); s.fit("Crypt", P("Catacombs_Coffin_02"), X + 150, Y - 60, 6, None, 90); s.put("Candles", CAND, X - 170, Y - 180, 8); s.put("Crypt", P("TRV_Lantern_Neutral"), X, Y, 420)
for p, x, y, w, k in ((P("GothicRuins_Solid_03"), 1330, -520, 25, 1), (WALL, -120, -1500, 90, .8), (P("GothicRuins_Solid_03"), 620, -1330, 0, 1), (P("GothicRuins_Solid_03"), 1830, 720, 90, 1), (WALL, -880, 1780, 100, .7), (P("GothicRuins_Solid_03"), 1800, -850, 80, 1), (WALL, 1200, 1830, 90, .55)): s.put("Ruins", p, x, y, 0, w, k, True)
for p, x, y, w in ((P("GothicRuins_Grave_02"), -600, 470, 90), (P("GothicRuins_Grave_02"), -120, -620, 80), (P("GothicRuins_Grave_02"), 1150, -1900, 120), (P("GothicRuins_Grave_06"), 250, 1860, 0), (P("GothicRuins_Grave_06"), 1150, 330, 90)): s.put("BigGraves", p, x, y, 0, w, 1.25, True)
# ---- rows of graves
T = [P("Prop_Tombstone_04"), P("Prop_Tombstone_08"), P("Prop_Tombstone_04"), P("Prop_Tombstone_08"), P("Prop_Tombstone_04"), P("Prop_Tombstone_08")]; HUMP = P("EarthMound_Row_A")
rows = [(-700, -950), (-700, -1200), (-700, -1430), (-420, -1060), (-420, -1310), (-420, -1900), (150, -1300), (150, -1550), (400, -1560), (420, -1850), (850, -1050), (850, -1300), (850, -1500), (1060, -1200), (1060, -1430),
        (-650, 1250), (-200, 1250), (-200, 1480), (-250, 1800), (550, 1880), (800, 1800), (1500, 1880), (1650, 1600), (1950, 1700), (1900, -1950), (1350, -1950), (0, -1900), (-1000, -1350), (-1000, -1650), (-1000, 1450)]
for i, (x, y) in enumerate(rows):
    s.put("Graves", T[i % 6], x + random.randint(-25, 25), y + random.randint(-25, 25), 0, 90 + random.randint(-14, 14), 1.15 + .1 * (i % 3))
    if i % 5 == 0: s.put("Graves", HUMP, x - 190, y, 6, 90)
    if i % 7 == 1: s.put("Candles", CAND, x - 70, y + 40, 1, 0, 2)
# ---- the gravedigger left in a hurry
SH = P("Outdoor_FlatShovel_A"); CART = P("CR_Legacy_CartWithWheels")
s.put("Story", COFB, -330, -1620, 0, 20); s.put("Story", COF, -290, -1500, 10, 55)
s.fit("Story", P("DirtPile_A"), 360, -1720, -15, 110); s.put("Story", SH, 330, -1650, 60, 30)
s.put("Story", CART, -560, -420, 0, 70); s.put("Story", COF, -380, -320, 2, 115); s.put("Story", CART, 1750, 1600, 0, 200); s.put("Story", COF, 1750, 1640, 95, 110); s.put("Story", SH, 1600, 1480, 0, 80)
s.put("Story", P("GothicRuins_Bench_04"), 100, 380, 0, 0); s.put("Story", P("TRV_Lantern_Neutral"), -230, -330, 35)
# ---- dead trees, mist
TR = [P("DeadTree_SaltLake_E"), P("HadesTree_A"), P("DeadTree_SaltLake_E")]
for i, (x, y, k) in enumerate([(-780, 200, .9), (-950, -900, 1.1), (80, -1120, .9), (1250, -330, .9), (1900, 1950, 1.2), (-750, 1950, 1.1), (600, -1980, 1.1), (1950, -1150, 1.1), (-950, -1950, 1.2), (-960, 1150, .9), (820, -520, .8)]): s.put("Trees", TR[i % 3], x, y, 5, i * 67, k * (1.1, .95, 1.4)[i % 3])
# ---- light
s.light(700, 1062, 330, WARM, 2, 50); s.light(-256, 806, 300, WARM, 1.5, 30, "Flicker"); s.light(X, Y, 330, GREEN, 2, 45, "Flicker")
s.light(-850, 0, 520, GATE, 1.5, 45); s.light(-200, -1300, 700, BLUE, 2, 70); s.light(1750, 900, 700, BLUE, 2, 65)
for p in [(-600, -950), (-250, -1250), (-450, -1500), (-800, -1850), (150, -1950), (600, -1600), (950, -1600), (1500, -1500), (1950, -1800), (1350, -900), (1900, -300), (750, -150), (400, 1062), (1150, 900), (1950, 500), (1700, 1800), (600, 1750), (-100, 1700), (-400, 1250), (700, -800)]: s.seed(*p)
for p in [(-600, -100), (-300, 400), (-750, -1300), (250, -650), (1000, -1750), (1450, -1650), (1350, 1400), (1200, 1650), (-600, 1700), (950, 250), (-700, 1050)]: s.bottle(*p)
s.finish(); shots()

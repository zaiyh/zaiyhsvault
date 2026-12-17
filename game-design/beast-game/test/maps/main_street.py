"""Small town main street. x east (away from the train), street runs along y=0, shops at y=+-650, alleys behind. `python main_street.py shots` = pictures only."""
import sys; sys.path.insert(0, ".."); from stoplib import Stop; s = Stop("main_street", 1, 2)
import json
DB = json.load(open("_pal_town.json"))
def P(n, k=0, h=""): return [v[0] for q, v in DB.items() if (q.rsplit("_", 1)[0].endswith(n) or q.endswith(n)) and q.endswith(h)][k]
WARM, RED, COLD, GREEN = "(R=1.0,G=0.6,B=0.25,A=1.0)", "(R=1.0,G=0.22,B=0.12,A=1.0)", "(R=0.35,G=0.55,B=1.0,A=1.0)", "(R=0.45,G=1.0,B=0.45,A=1.0)"
CAMS = [[(-1150, 0, 170, 6, 0), (-1100, -500, 170, 8, 35), (50, 580, 170, 6, -15), (1650, 300, 170, 6, 190)],
        [(-150, 1080, 170, 0, -130), (-200, 1500, 170, 2, 10), (-700, -780, 170, 0, -20), (150, -1850, 170, 2, 20)],
        [(0, -2300, 3500, -60, 90), (1300, 0, 170, 12, 0), (1800, 1700, 170, 4, -120), (1800, -1800, 170, 4, 130)]]
def shots(): [s.shots(f"main_street_{i + 1}.png", c) for i, c in enumerate(CAMS)]
if "shots" in sys.argv: shots(); sys.exit()
DOORA, DOORB, WINR, WINT = P("Business_Shop_A_Doorway_A"), P("Business_Shop_B_Doorway_A"), P("Business_Shop_A_Window_B"), P("Business_Shop_A_Window_B", 1)
UPA, UPE, UPD, PLAIN = P("Residential_Window_A_B"), P("Residential_Window_E"), P("Residential_Window_D"), P("Business_Wall_A_A")
FLOOR, CHECK, TRIM = P("Tilted_Business_Floor_A"), P("Blockout_Floor_A_A", -1), P("Roof_Trim_E_Str")
# ---- ground
ROAD, SIDE, ALLEY = P("TrolleyHills_Street"), P("RRails_Comp_FNEC_Artemis_Sidewalk_1x2_A_NoCurb"), P("Alley_Road6")
s.floor(ROAD, -2304, -2304, 2304, 2304, 0)
for x0, y0, x1, y1, z in ((-1300, -2050, -950, 2050, 2), (-930, 420, 1568, 650, 10), (-930, -650, 1568, -420, 10), (1820, -2050, 2060, 2050, 10)): s.floor(SIDE, x0, y0, x1, y1, z, "Sidewalk")
for y0, y1 in ((1162, 2090), (-2090, -1162)): s.floor(ALLEY, -930, y0, 1820, y1, 4, "Alley")
s.put("Street", P("Road_Crosswalk"), 90, 420, 2, 0, (.95, .82, 1))
# ---- buildings: 2 wide, 1 deep, 2 floors. yaw 0 looks north(+y), 180 south, 90 west, -90 east
def block(kind, x0, y0, ground, upper, floors):
    """ground/upper = [south W, south E, north W, north E, west, east]"""
    spot = [(x0 + 256, y0, 180), (x0 + 768, y0, 180), (x0 + 256, y0 + 512, 0), (x0 + 768, y0 + 512, 0), (x0, y0 + 256, 90), (x0 + 1024, y0 + 256, -90)]
    for z, L in ((0, ground), (384, upper)):
        for (x, y, w), p in zip(spot, L): s.put(kind, p, x, y, z, w)
    for z, p in floors:
        for x in (x0 + 256, x0 + 768): s.put(kind, p, x, y0, z)
block("Grocery", -930, 650, [WINR, DOORA, DOORA, PLAIN, WINR, PLAIN], [UPA] * 4 + [PLAIN] * 2, [(0, CHECK), (384, FLOOR), (768, FLOOR)])
block("Tailor", 544, 650, [WINT, WINT, PLAIN, PLAIN, PLAIN, PLAIN], [UPE] * 4 + [PLAIN] * 2, [(768, FLOOR)])
block("Diner", -930, -1162, [PLAIN, DOORB, DOORB, WINT, WINT, PLAIN], [UPD] * 4 + [PLAIN] * 2, [(0, CHECK), (384, FLOOR), (768, FLOOR)])
block("Garage", 544, -1162, [PLAIN] * 6, [UPA] * 4 + [PLAIN] * 2, [(768, FLOOR)])
SHUT = P("LazyLinks_Garage_Door_03")
for x in (800, 1312): s.fit("Garage", SHUT, x, -632, 10, 300)
s.put("Garage", P("Sign_PawnShop_3"), 1056, -600, 330, 0, 1.9); s.put("Tailor", P("Sign_PawnShop_3"), 1056, 610, 330, 180, 1.9)
# ---- border: brick backs, plain below, windows above
for i in range(6):
    c = -1920 + 768 * i
    s.put("Border", PLAIN, c, 2110, 0, 180, 1.5); s.put("Border", UPA, c, 2110, 576, 180, 1.5)
    s.put("Border", PLAIN, c, -2110, 0, 0, 1.5); s.put("Border", UPA, c, -2110, 576, 0, 1.5)
    if abs(c) > 768: s.put("Border", PLAIN, 2110, c, 0, 90, 1.5); s.put("Border", UPA, 2110, c, 576, 90, 1.5)
# ---- cinema with clock tower at the end of the street
for y, p in ((-1024, PLAIN), (-512, WINR), (0, DOORB), (512, WINR), (1024, PLAIN)):
    s.put("Cinema", p, 2070, y, 0, 90); s.put("Cinema", PLAIN if abs(y) < 600 else UPE, 2070, y, 384, 90)
    if abs(y) < 600: s.put("Cinema", PLAIN, 2290, y, 0, 90)
for z in (768, 1152): s.put("Cinema", PLAIN if z == 1152 else UPE, 2070, 0, z, 90); s.put("Cinema", PLAIN, 2190, 256, z, 0, (.45, 1, 1)); s.put("Cinema", PLAIN, 2190, -256, z, 180, (.45, 1, 1))
s.put("Cinema", P("WildWest_TowerClock"), 2035, 0, 1340, 90, 1.7)
s.put("Cinema", P("Prop_BM_Theater_Marquee_3"), 2070, 0, 560, -90, .9)
for y in (-380, 380): s.fit("Cinema", P("Shogun_Comp_BP_Commerce_TicketKiosk_A"), 1990, y, 10, None, 90)
pass  # billboard piece missing from _pal_town.json
# ---- street furniture and wrecks
BUS, CAR1, CAR2, JUNK = P("CityBus"), P("Car_Stocker"), P("Car_Stocker", 1), P("StandardCar_Junker")
s.fit("Bus", BUS, 430, -90, 0, None, 90, True)
s.fit("Cars", CAR1, -650, 310, 0, 190, 90, True); s.fit("Cars", CAR2, 1100, 300, 0, 190, 75, True); s.fit("Cars", JUNK, -520, -300, 0, 185, 100, True)
s.fit("Cars", CAR2, 420, -1500, 0, 190, 0, True); s.fit("Cars", CAR1, 900, -1850, 0, 190, 180, True)
LIGHTS = P("Dvoyager_Comp_BP_Street_TrafficLight_A"); LAMP = P("Street_Streetlight_A")
for x, y, w in ((50, 440, 90), (590, -440, -90)): s.put("Signals", LIGHTS, x, y, 10, w)
for x, y, w in ((-880, 445, 180), (-420, -445, 0), (1000, 445, 180), (1300, -445, 0), (1840, 1250, 90), (1840, -1250, 90)): s.put("Lamps", LAMP, x, y, 10, w)
s.fit("Street", P("Harbor_Comp_FNEC_BP_Street_ModernBusStopAlt_A"), -420, 530, 10, None, 180, True)
s.fit("Street", P("NeoTilted_Newstand_01"), 320, 900, 0, None, 180, True); s.fit("Street", P("Commerce_NewspaperStand_B"), 1500, -330, 0, None, 90, True)
for x, y, w in ((170, 480, 200), (620, 600, 180), (-900, -480, 20)): s.put("Street", P("Athena_Prop_Mailbox_02"), x, y, 10, w)
for x, y, w in ((700, -600, 0), (1640, 480, 120)): s.put("Street", P("Apollo_Street_PayPhone_01"), x, y, 12, w)
BAR, JER = P("AlleyT_Comp_Apollo_Street_Barricade_03"), P("Covert_Apollo_TaskForce_Barrier_01")
for x, y, w in ((-780, -120, 80), (-760, 20, 100), (-800, 140, 85), (1150, -40, 10), (320, 1250, 5), (200, -1230, 0)): s.put("Barricades", BAR, x, y, 2, w)
for x, y, w in ((-250, 60, 70), (-240, -330, 100), (1480, 250, 60), (330, 1420, 20)): s.put("Barricades", JER, x, y, 2, w)
AWN = P("THills_Comp_Apollo_Commerce_Awning_01")
for x, y, w in ((-674, 640, 180), (800, 640, 180), (1312, 640, 180), (-162, -640, 0), (-674, -640, 0)): s.put("Awnings", AWN, x, y, 290, w)
# ---- shops inside
SH, SH2, FR, CHK, BOOTH = P("Shelve_Food_04"), P("ShelfFood_C"), P("StoreShelves_10"), P("CheckoutCounter01"), P("Kitchen_Booth_01")
s.fit("Grocery", SH, -760, 900, 12, None, 90); s.fit("Grocery", SH, -560, 900, 12, None, -90); s.fit("Grocery", SH2, 40, 900, 12, None, 90); s.fit("Grocery", FR, -250, 1090, 12, None, 180); s.fit("Grocery", CHK, -330, 760, 12, None, 90)
for x in (670, 930, 1190, 1440): s.fit("Tailor", SH if x in (670, 1440) else SH2, x, 740, 0, None, 180)
for x, w in ((-820, 90), (-620, -90)):
    for y in (-780, -900): s.fit("Diner", BOOTH, x, y, 12, None, w)
s.fit("Diner", CHK, -80, -980, 12, None, 90); s.fit("Diner", FR, 20, -800, 12, None, 90)
# ---- alleys
DUMP, CONT, BAGS, CASE = P("SlappyShores_CP_Dumpster_01"), P("ShippingContainer_01_Closed"), P("Outdoor_TrashBags_A_A"), P("Commerce_Luggage_A_E")
for x, y, w in ((-560, 1270, 0), (900, 1270, 0), (-300, -1260, 180), (1250, -1270, 180)): s.fit("Alley", DUMP, x, y, 4, 190, w, True)
for x, y, w in ((-250, 1780, 0), (1000, 1780, 90), (-450, -1750, 90)): s.fit("Alley", CONT, x, y, 4, None, w, True)
s.fit("Alley", P("Commerce_FoodTruckClosed_A"), 1420, -1600, 4, None, 70, True)
for x, y, w in ((-400, 1250, 0), (760, 1250, 90), (-130, -1260, 40), (1400, -1290, 0), (30, 600, 70)): s.fit("Alley", BAGS, x, y, 4, None, w)
for x, y, w in ((-1000, 250, 30), (-960, 330, 80), (60, 130, 10), (1900, 420, 60), (-450, 800, 20)): s.fit("LeftBehind", CASE, x, y, 4, None, w)
for x, y in ((350, 1850), (100, -1850)): s.put("Fires", P("AlleyT_Comp_BP_Outdoor_BurnBarrel_A_AlleyTown"), x, y, 4)
for x, y in ((600, 2000), (-900, 2000), (-900, -2000), (1600, -2000)): s.put("Poles", P("TelephonePole_B"), x, y, 0, 90)
for x, y, w in ((-100, 2090, 180), (700, -2090, 0)): s.fit("Alley", P("FireEscape_02"), x, y - 70 if y > 0 else y + 70, 330, 620, w)
# ---- light
s.light(1750, 0, 560, RED, 2, 60); s.light(-400, 900, 350, COLD, 1, 34, "Flicker"); s.light(-400, -900, 350, WARM, 1, 34)
s.light(300, 250, 600, WARM, 2, 60); s.light(400, 1600, 560, GREEN, 1, 60); s.light(400, -1600, 560, COLD, 2, 60, "ShortCircuit")
for p in ((-700, 100), (-60, 300), (-100, -330), (1250, -60), (1300, -150), (1950, 0), (1900, 800), (1900, -800), (-450, 1000), (-480, -900), (-800, 1500), (150, 1600), (700, 1900), (1500, 1500), (1950, 1950), (-800, -1500), (-100, -1950), (1100, -1500), (1950, -1950), (320, -850)): s.seed(*p)
for p in ((-500, 60), (1400, 100), (320, 1100), (-700, 1900), (1300, 1950), (600, -1300), (-850, -1950), (1700, -1400), (-250, 900), (-350, -1080)): s.bottle(*p)
s.finish(); print("assets", len(s.paths), "skipped", sorted({x[1] for x in s.skipped})); shots()

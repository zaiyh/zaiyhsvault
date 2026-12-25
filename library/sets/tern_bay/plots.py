"""Tern Bay (Memory Shop): every building's plot, the one list the map (projects/memory-shop/studio/draw_plan.py) and
the layout pass (layout.luau, through run_bay.py) are both made from. Plan coordinates: x east, z north, studs; the sea
is south (z < 0). face = the way the FRONT looks (N, S, E, W). w runs along the street, d is the depth, h the eaves.
kind: shop, home, story (a place the story uses), com (communal), shed."""

LEVELS = [(0, 26, 3), (66, 200, 10), (216, 300, 16), (316, 560, 22)]   # (z from, z to, ground y); ramps between

PLOTS = []


def _p(name, kind, x, z, w, d, h, face, who):
    PLOTS.append(dict(name=name, kind=kind, x=x, z=z, w=w, d=d, h=h, face=face, who=who))


# Shop Street, west side: fronts on the line x = -11, looking east (the morning sun comes in the windows)
_p("W1_Chandler", "shop", -18, 98, 16, 14, 12, "E", "Hale's Chandlery: rope, lamps, oilskins")
_p("W2_TeaRoom", "shop", -18, 116, 16, 14, 11, "E", "The Kettle tea room")
_p("W3_Dunns", "story", -23, 134, 16, 24, 13, "E", "DUNN'S: the memory shop (deeper than its neighbours: jars to the back wall)")
_p("W4_Cobbler", "shop", -18, 152, 16, 14, 11, "E", "Last & Sole, cobbler")
_p("W5_PostOffice", "shop", -18, 170, 16, 14, 12, "E", "post office")
_p("W6_Barber", "shop", -18, 188, 16, 14, 11, "E", "barber")
# Shop Street, east side: fronts on x = +11, looking west
_p("E1_Fishmonger", "shop", 18, 98, 16, 14, 11, "W", "fishmonger, FRESH TODAY")
_p("E2_Greengrocer", "shop", 18, 116, 16, 14, 12, "W", "greengrocer, crates on the pavement")
_p("E3_WoolShop", "shop", 18, 134, 16, 14, 11, "W", "Purl, the wool shop: what Dunn's window looks at")
_p("E4_Bookshop", "shop", 18, 152, 16, 14, 12, "W", "bookshop")
_p("E5_Ironmonger", "shop", 18, 170, 16, 14, 11, "W", "ironmonger, buckets and brooms outside")
_p("E6_SweetShop", "shop", 18, 188, 16, 14, 11, "W", "sweet shop")
# Sea Row: homes on the edge of the first terrace, fronts on z = 74, looking south over the bank to the bay
for i, (x, h, who) in enumerate([(-30, 11, "net mender"), (-52, 10, "retired pilot"), (-74, 12, "boat builder's family"),
                                 (-96, 10, "an old widow"), (-118, 11, "two brothers, crab men"),
                                 (30, 12, "harbour master"), (52, 10, "schoolteacher"), (74, 11, "a young couple"),
                                 (96, 10, "the trawler's mate"), (118, 12, "fish market keeper")]):
    _p(f"Sea{i + 1}", "home", x, 81, 20, 14, h, "S", who)
# High Row, second terrace: south side fronts on z = 228 looking north, north side fronts on z = 246 looking south
for i, x in enumerate([-126, -100, -74, -48, -22, 22, 48, 74, 100, 126]):
    _p(f"HighS{i + 1}", "home", x, 222, 20, 12, 10 + (i % 3), "N", "home")
for i, x in enumerate([-126, -100, -74, -48, -22, 22, 48, 74]):
    _p(f"HighN{i + 1}", "home", x, 253, 20, 14, 10 + ((i + 1) % 3), "S", "home with a long back garden")
_p("BoysHouse", "story", 120, 253, 22, 14, 11, "S", "the boy and his mum: kitchen at the back, window looking at the shed")
_p("DadsShed", "story", 120, 287, 32, 18, 14, "S", "Dad's shed: 32 x 18 x 14, forty red bikes inside")
for i, x in enumerate([-126, -74, -22, 48]):
    _p(f"GardenShed{i + 1}", "shed", x + 5, 288, 8, 6, 6, "S", "an ordinary garden shed, so Dad's reads as the big one")
# Hill Row, third terrace
_p("Chapel", "com", -40, 356, 18, 30, 16, "S", "chapel, its bell tower the top of the skyline")
_p("ChapelTower", "com", -40, 336, 8, 8, 30, "S", "bell tower")
for i, x in enumerate([20, 48, 76]):
    _p(f"Hill{i + 1}", "home", x, 349, 18, 12, 10, "S", "cottage")
# The quay
_p("FishMarket", "com", -62, 16, 40, 12, 7, "S", "open fish market: a roof on posts, tables, scales")
_p("NetLoft", "com", 92, 18, 14, 10, 12, "S", "net loft: the three fishermen mend nets in front of it")
_p("BoatShed1", "com", 132, 15, 18, 14, 9, "S", "boat shed, doors to the water")
_p("BoatShed2", "com", 154, 15, 18, 14, 9, "S", "boat shed")

PIER = dict(x0=36, x1=46, z0=-72, head=(26, 56, -84, -72))   # deck x0..x1 from the quay (z = 0) out to z0; T-head x from, x to, z from, z to
CLOCK = (26, 9)                                                 # harbour clock tower, at the pier's root
EMPTY_MOORING = (31, -36)                                       # west side of the pier, half way out: Dad's
BOATS = [(51, -14, "rowing boat"), (51, -34, "rowing boat"), (51, -54, "sailing dinghy"), (31, -14, "rowing boat"),
         (31, -56, "rowing boat"), (41, -92, "trawler"), (-12, -5, "rowing boat"), (4, -5, "rowing boat")]
LIGHTHOUSE = (-8, -262)                                          # on its own rock island, in line with Shop Street, so it closes the view down it
RULERS = [(-9, 134, "Dunn's door"), (0, 134, "middle of Shop Street"), (41, -60, "on the pier"), (120, 270, "garden path"),
          (0, 46, "on the slope to the quay"), (80, 8, "fishermen's corner")]


def lua():
    """the plots as a Luau table for layout.luau"""
    rows = ["  { name = \"%(name)s\", kind = \"%(kind)s\", x = %(x)s, z = %(z)s, w = %(w)s, d = %(d)s, h = %(h)s, face = \"%(face)s\" }," % p for p in PLOTS]
    extra = [
        "local PIER = { x0 = %(x0)s, x1 = %(x1)s, z0 = %(z0)s, head = { %(a)s, %(b)s, %(c)s, %(e)s } }" % dict(PIER, a=PIER["head"][0], b=PIER["head"][1], c=PIER["head"][2], e=PIER["head"][3]),
        "local CLOCK = { %s, %s }" % CLOCK, "local EMPTY_MOORING = { %s, %s }" % EMPTY_MOORING,
        "local BOATS = { " + ", ".join("{ %s, %s, \"%s\" }" % b for b in BOATS) + " }",
        "local LIGHTHOUSE = { %s, %s }" % LIGHTHOUSE,
        "local RULERS = { " + ", ".join("{ %s, %s }" % r[:2] for r in RULERS) + " }",
    ]
    return "local PLOTS = {\n" + "\n".join(rows) + "\n}\n" + "\n".join(extra) + "\n"


if __name__ == "__main__":
    kinds = {}
    for p in PLOTS:
        kinds[p["kind"]] = kinds.get(p["kind"], 0) + 1
    print(len(PLOTS), "plots", kinds)

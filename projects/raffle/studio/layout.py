"""Raffle's town on paper: one map in studs, and a check that the long views in the shot plan fit the camera kit.
Run: .venv\\Scripts\\python.exe projects/raffle/studio/layout.py   -> prints the check, writes projects/raffle/layout.jpg
x east, y north (toward the hill), z up. River Street's ground is z 0. Kit limits: tilt 6 degrees; lens 40 (wide), 38 (ots)."""
import math, sys
import cv2, numpy as np
TILT = 6
GUTTER, RIDGE = 14, 21                          # our house: gutter = flood level, ridge 7 above it
SQUARE = 16                                     # ground of the square: 2 above the water, stays dry
GATE, HOUSE = (-70, 40, GUTTER), (0, 60, 28)    # gate ground is at gutter height; the big house's ground
HOUSE_H, BALC = 20, (0, 44, 39)                 # big house 20 tall; balcony floor 11 above its ground
ROOF = (0, 0, RIDGE)
MID = tuple((a + b) / 2 for a, b in zip(GATE, HOUSE))      # half way up the road
SQ = (-44.5, 69.4, SQUARE)                        # Mum in the square, looking south-east at the road
S1 = (-72, 92, SQUARE)                          # the boy in the crowd in shot 1
d2 = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
up = lambda lens, z, d: math.degrees(math.atan2(z - lens, d))
bad = 0
def check(name, val, lo, hi, unit=""):
    global bad
    ok = lo <= val <= hi; bad += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {val:.2f}{unit} (allowed {lo:g} to {hi:g})")
top = lambda fov: TILT + fov / 2
size = lambda h, d, fov: h / (2 * d * math.tan(math.radians(fov / 2)))
check("s1 top of the big house over the stage, angle", up(SQUARE + 3, HOUSE[2] + HOUSE_H, d2(S1, HOUSE)), 0, top(40))
check("s1 stage roof stays under the house's roof line, angle", up(SQUARE + 3, SQUARE + 10, 28), 0, up(SQUARE + 3, HOUSE[2] + HOUSE_H, d2(S1, HOUSE)) - 4)
check("s5 top of the big house from the gate, angle", up(GATE[2] + 2.6, HOUSE[2] + HOUSE_H, d2(GATE, HOUSE)), 0, top(40))
check("s5 child 15 studs from the lens, share of the picture", size(3.75, 15.4, 40), 0.30, 0.40)
dd = d2(SQ, MID); print(f"     s12 Mum's lens to the road: {dd:.1f} studs; road there is {MID[2] - SQUARE:.0f} above the square")
check("s12 Mrs. Pike's share of the picture", size(5, dd, 38), 0.30, 0.40)
check("s12 top of Mrs. Pike's head, angle", up(SQUARE + 3.8, MID[2] + 5, dd), 0, top(38))
print(f"     s12: a 10-stud stage roof on that line, 12 studs off, would reach {up(SQUARE + 3.8, SQUARE + 10, 12):.0f} degrees and hide her (her feet are at {up(SQUARE + 3.8, MID[2], dd):.0f}), so the stage stands clear of the line")
ux, uy = (MID[0] - SQ[0]) / dd, (MID[1] - SQ[1]) / dd
clear = min(abs((x - SQ[0]) * uy - (y - SQ[1]) * ux) if (x - SQ[0]) * ux + (y - SQ[1]) * uy > 0 else 99 for x in (-58, -42) for y in (77, 84))
check("s12 stage corner to the sight line, studs (99 = behind the lens)", clear, 10, 99)
db = d2(ROOF, BALC)
check("s30 waving figure's share of the picture", size(5, db, 40), 0.15, 0.3)
check("s30 her head from our ridge, angle", up(RIDGE + 2.8, BALC[2] + 5, db), 0, top(40))
check("water under the square's ground, studs", SQUARE - GUTTER, 1, 9); check("s24 roof showing over the water, studs", RIDGE - GUTTER, 5, 9)

# the drawing: map (left), cut from the river to the house (right)
W, H = 1500, 900; im = np.full((H, W, 3), 245, np.uint8); K = 5.0
def P(x, y): return int(560 + x * K), int(620 - y * K)
def txt(s, p, c=(30, 30, 30), z=0.55): cv2.putText(im, s, p, cv2.FONT_HERSHEY_SIMPLEX, z, c, 1, cv2.LINE_AA)
def rect(x0, y0, x1, y1, c): cv2.rectangle(im, P(x0, y1), P(x1, y0), c, -1)
rect(-105, 22, 32, 118, (150, 200, 150)); rect(-105, -50, 32, -14, (200, 160, 90)); rect(-105, -14, 32, 22, (225, 200, 160))
rect(-96, 62, -34, 112, (190, 190, 190)); txt("TOWN SQUARE  +16, dry", P(-94, 107))
for i in range(-6, 1): rect(i * 16 - 6, -6, i * 16 + 6, 6, (120, 130, 160) if i else (60, 90, 200))
txt("RIVER STREET  0, floods to +14", P(-100, 14)); txt("RIVER", P(-60, -30)); txt("our house, ridge +21", P(-22, -13), z=0.5)
cv2.line(im, P(*GATE[:2]), P(*HOUSE[:2]), (120, 150, 190), 14); txt("HILL GATE +14", P(-100, 36), z=0.5); txt("hill road", P(-27, 47), z=0.5)
rect(-9, 52, 9, 68, (90, 200, 230)); txt("BIG HOUSE +28", P(-9, 71), z=0.5); rect(-4, 44, 4, 52, (0, 215, 255)); txt("balcony +39", P(5, 47), z=0.5)
rect(-58, 77, -42, 84, (80, 80, 150)); txt("stage", P(-56, 86), z=0.5)
for a, b, n in ((S1, HOUSE, "s1"), (SQ, MID, "s12"), (ROOF, BALC, "s30")):
    cv2.arrowedLine(im, P(*a[:2]), P(*b[:2]), (40, 40, 220), 2, cv2.LINE_AA, tipLength=0.06); q = P(*a[:2]); txt(n, (q[0] - 34, q[1] + 6), (40, 40, 220), 0.6)
def Q(y, z): return int(860 + (y + 40) * 5.4), int(700 - z * 5.4)
g = [(-40, 0), (-14, 0), (22, 0), (34, 12), (44, 26), (50, 28), (75, 28)]
cv2.rectangle(im, Q(-40, GUTTER), Q(36, 0), (215, 180, 120), -1)
cv2.fillPoly(im, [np.array([Q(*p) for p in g] + [Q(75, -8), Q(-40, -8)])], (150, 200, 150))
cv2.fillPoly(im, [np.array([Q(-6, 0), Q(-6, 14), Q(0, 21), Q(6, 14), Q(6, 0)])], (60, 90, 200)); cv2.rectangle(im, Q(52, 48), Q(68, 28), (90, 200, 230), -1); cv2.rectangle(im, Q(44, 39.8), Q(52, 39), (0, 215, 255), -1)
cv2.line(im, Q(0, RIDGE + 2.8), Q(44, BALC[2] + 2.5), (40, 40, 220), 2, cv2.LINE_AA)
txt("After the flood, cut through our house and the hill", (870, 330), z=0.6); txt("water +14 = our gutters", Q(-39, 15.5), z=0.45); txt("roof", Q(-3, 22.5), z=0.5); txt("s30", Q(16, 34), (40, 40, 220), 0.6)
txt("Raffle: layout on paper (studs; a grown-up is 5 tall)", (30, 34), z=0.8)
cv2.imwrite("projects/raffle/layout.jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 88])
sys.exit(0 if not bad else 1)

"""Class Photo's two sets as plain blocks: one list of boxes used for the sight-line check, the map and the Studio block-out.
Run: .venv\\Scripts\\python.exe projects/class-photo/studio/layout.py
  -> prints the check, writes projects/class-photo/layout.jpg and projects/class-photo/studio/blockout.luau
Studs. x east, y north, z up; Roblox is (x, z, -y). Classroom: board north, windows west, door wall east.
(0, 0) = Junie's chair. Hall: photo wall east, classroom door at y 0. Kit limits: tilt 6 degrees, 9:16 picture."""
import math, sys
import cv2, numpy as np

B = {"CLASSROOM": [], "HALLWAY": []}            # name, centre, size, colour
def box(s, name, x, y, z0, sx, sy, sz, c): B[s].append((name, (x, y, z0 + sz / 2), (sx, sy, sz), c))
CREAM, WOOD, GREY, SKIN, NAVY, RED = (236, 228, 206), (178, 134, 90), (128, 130, 136), (240, 200, 160), (40, 52, 92), (200, 40, 40)
GREEN, GLASS, DARK, COAT, FLOOR = (70, 120, 84), (200, 224, 240), (90, 66, 48), (120, 128, 150), (196, 160, 116)

def person(s, name, x, y, face, c, k=0.75, sit=False):
    """R6 blocks, k = scale; face = compass degrees (0 north, 90 east). A seated child's straight legs point ahead."""
    fx, fy = math.sin(math.radians(face)), math.cos(math.radians(face)); side = abs(fy) > 0.7
    def b(part, along, z0, wide, deep, tall, col):
        box(s, f"{name} {part}", x + fx * along, y + fy * along, z0, *((wide, deep) if side else (deep, wide)), tall, col)
    hip = 1.0 if sit else 2 * k                  # seated eyes at 2.8, standing 3.3 (cast.md)
    if sit: b("legs", k, hip - 0.25, 2 * k, 2 * k, 0.5, GREY)
    else: b("legs", 0, 0, 2 * k, k, 2 * k, GREY)
    b("body", 0, hip, 4 * k, k, 2 * k, c); b("head", 0, hip + 2 * k, 1.2 * k, 1.2 * k, 1.2 * k, SKIN)

# ---- classroom
W, E, S, N, H = -3.75, 32, -28, 21, 13           # inside faces of the walls; W leaves 2 studs beside Junie's chair
COLS, ROWS = (0, 8, 14, 20, 26), (0, -8, -14, -20)   # 4.5 clear beside Junie, 4 clear behind the front row
PHOTO, CARD, PEG, DOOR = 11, 8.8, 13.2, (14.6, 18.6)
PEGS = [7.2 - 1.6 * i for i in range(20)]
HALE = (23, 16)                                  # nearer the door: from x 14 no lens gets her and the boy in shot 1
C = "CLASSROOM"
box(C, "floor", (W + E) / 2, (S + N) / 2, -0.5, E - W, N - S, 0.5, FLOOR); box(C, "ceiling", (W + E) / 2, (S + N) / 2, H, E - W, N - S, 0.5, CREAM)
box(C, "board wall", (W + E) / 2, N + 0.3, 0, E - W, 0.6, H, CREAM); box(C, "back wall", (W + E) / 2, S - 0.3, 0, E - W, 0.6, H, CREAM)
box(C, "board", 14, N - 0.1, 3.2, 16, 0.2, 5.5, GREEN)
WIN = [(-3.2, 3.2), (-13, -7), (-23, -17), (9, 15)]       # tall windows; the first is Junie's
ys = [S] + sorted(v for w in WIN for v in w) + [N]
for a, b in zip(ys[::2], ys[1::2]): box(C, "window wall", W - 0.3, (a + b) / 2, 0, 0.6, b - a, H, CREAM)
for a, b in WIN: box(C, "sill", W - 0.3, (a + b) / 2, 0, 0.6, b - a, 1.6, CREAM); box(C, "window head", W - 0.3, (a + b) / 2, 11, 0.6, b - a, H - 11, CREAM)
box(C, "door wall", E + 0.3, (S + DOOR[0]) / 2, 0, 0.6, DOOR[0] - S, H, CREAM); box(C, "door wall", E + 0.3, (DOOR[1] + N) / 2, 0, 0.6, N - DOOR[1], H, CREAM)
box(C, "door head", E + 0.3, sum(DOOR) / 2, 7.5, 0.6, 4, H - 7.5, CREAM); box(C, "open door", E - 2, DOOR[1] + 0.2, 0, 4, 0.3, 7.4, WOOD)
box(C, "hall beyond floor", E + 7.6, 16, -0.5, 14, 24, 0.5, (184, 188, 180)); box(C, "hall beyond ceiling", E + 7.6, 16, H, 14, 24, 0.5, CREAM)
box(C, "hall beyond wall", E + 14.9, 16, 0, 0.6, 24, H, CREAM)
for y in (3.7, 28.3): box(C, "hall beyond end", E + 7.6, y, 0, 14, 0.6, H, CREAM)
for a, b in WIN: box(C, "pane", W - 0.5, (a + b) / 2, 1.6, 0.1, b - a, 9.4, GLASS)
box(C, "class photo", E - 0.1, PHOTO, 2.3, 0.2, 2.4, 1.7, (250, 214, 120)); box(C, "card", E - 0.06, CARD, 3.7, 0.1, 1.3, 1.0, (255, 255, 255))
box(C, "bare peg", E - 0.2, PEG, 4.2, 0.4, 0.2, 0.2, DARK)
for i, y in enumerate(PEGS): box(C, f"coat {i + 1}", E - 0.3, y, 2.0, 0.6, 1.2, 2.3, COAT)
for r, y in enumerate(ROWS):
    for k, x in enumerate(COLS):
        n = f"r{r + 1}c{k + 1}"
        box(C, f"{n} seat", x, y, 0.45, 3.5, 1.8, 0.3, WOOD); box(C, f"{n} chair back", x, y - 0.9, 0.75, 3.5, 0.2, 1.5, WOOD)
        box(C, f"{n} desk", x, y + 2.4, 1.7, 4.2, 1.9, 0.2, DARK)
        # Junie sits on the window half of her chair
        person(C, "Junie" if n == "r1c1" else f"kid {n}", x - 0.8 if n == "r1c1" else x, y, 0, (226, 190, 70) if n == "r1c1" else GREY, sit=True)
box(C, "teacher desk", HALE[0], HALE[1] - 2.2, 0, 6.5, 2.4, 2.6, DARK); person(C, "Miss Hale", *HALE, 180, GREEN, 1.0, True)
person(C, "Boy", E - 1.6, PHOTO, 90, NAVY)

# ---- hallway
D = "HALLWAY"; HE, HW, HS, HN, HH = 7, -7, -14, 44, 12
HALL = [10 + 2.8 * i for i in range(5)]          # photo centres, newest (last year) first; 0.4 apart
box(D, "floor", 0, (HS + HN) / 2, -0.5, 14, HN - HS, 0.5, (184, 188, 180)); box(D, "ceiling", 0, (HS + HN) / 2, HH, 14, HN - HS, 0.5, CREAM)
box(D, "photo wall", HE + 0.3, (2 + HN) / 2, 0, 0.6, HN - 2, HH, CREAM); box(D, "classroom door", HE + 0.3, 0, 0, 0.6, 4, 7.5, WOOD); box(D, "door head", HE + 0.3, 0, 7.5, 0.6, 4, HH - 7.5, CREAM)
box(D, "end wall", 0, HN + 0.3, 0, 14, 0.6, HH, CREAM); box(D, "crossing corridor wall", 0, HS - 0.3, 0, 40, 0.6, HH, CREAM)
box(D, "window wall", HW - 0.3, (HS + 12 + HN) / 2, 0, 0.6, HN - HS - 12, 6.5, CREAM); box(D, "window wall top", HW - 0.3, (HS + 12 + HN) / 2, 10.5, 0.6, HN - HS - 12, HH - 10.5, CREAM)
for i in range(5): box(D, "pier", HW - 0.3, HS + 12 + i * 11.4, 6.5, 0.6, 1.4, 4, CREAM)
for x in (-14, 14): box(D, "crossing corridor floor", x, HS + 6, -0.5, 14, 12, 0.5, (184, 188, 180)); box(D, "crossing corridor ceiling", x, HS + 6, HH, 14, 12, 0.5, CREAM); box(D, "crossing corridor side", x * 1.021 + (0.3 if x > 0 else -0.3), HS + 12.3, 0, 12.8, 0.6, HH, CREAM); box(D, "crossing corridor end", x * 1.5 + (0.3 if x > 0 else -0.3), HS + 6, 0, 0.6, 12, HH, CREAM)
for i in range(4): box(D, "pane", HW - 0.5, HS + 12 + 5.7 + i * 11.4, 6.5, 0.1, 10, 4, GLASS)
for i, y in enumerate(HALL):
    box(D, f"hall photo {i + 1}", HE - 0.1, y, 2.3, 0.2, 2.4, 1.7, (250, 214, 120)); box(D, f"red boy {i + 1}", HE - 0.24, y + 1.0, 3.2, 0.08, 0.2, 0.42, RED)
box(D, "OUR CLASSES sign", HE - 0.1, sum(HALL) / 5, 6.2, 0.2, 9, 1.4, GREEN)
box(D, "bench", HW + 1, 14, 0, 1.6, 6, 1.6, WOOD); box(D, "lockers", HW + 0.8, 30, 0, 1.6, 12, 6, (120, 140, 160))
for y in (4, 16, 28, 40): box(D, "lamp", 0, y, 8.6, 1.6, 1.6, 0.8, (255, 240, 200))
person(D, "Boy", HE - 1.6, HALL[0], 90, NAVY)
for i in range(4): person(D, f"far class {i + 1}", -5 + 3.4 * i, HS + 4, 90, GREY)

# ---- the check: what a lens can really see
def sees(s, lens, p, skip):
    """True when no box stands between lens and point p; skip = names (starts) that belong to the target or the lens."""
    o = np.array(lens, float); d = np.array(p, float) - o; d[d == 0] = 1e-9
    for name, c, sz, _ in B[s]:
        if name.startswith(skip) or name == "pane": continue
        lo, hi = (np.array(c) - np.array(sz) / 2 - o) / d, (np.array(c) + np.array(sz) / 2 - o) / d
        if max(np.minimum(lo, hi).max(), 0) < min(np.maximum(lo, hi).min(), 0.98): return False
    return True
def bearing(a, b): return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))
def half(fov): return math.degrees(math.atan(math.tan(math.radians(fov / 2)) * 9 / 16))
def spread(lens, pts):
    b0 = bearing(lens, pts[0]); r = [(bearing(lens, p) - b0 + 180) % 360 - 180 for p in pts]; return max(r) - min(r)
def share(h, d, fov): return h / (2 * d * math.tan(math.radians(fov / 2)))
def head(s, who): return next(c for n, c, _, _ in B[s] if n == who + " head")
bad = []
def check(name, ok, detail):
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {detail}"); bad.extend([] if ok else [name])
WIDE, FULL = 62, 38                              # OSCam.wide default, OSCam full size
boy, hale, junie = head(C, "Boy"), head(C, "Miss Hale"), head(C, "Junie")
kids = [n[:-5] for n, *_ in B[C] if n.startswith("kid") and n.endswith("head")]
def seen_kids(lens, mid, hw): return [k for k in kids if abs((bearing(lens, head(C, k)) - mid + 180) % 360 - 180) < hw and sees(C, lens, head(C, k), k)]
def free(lens, r=0.4): return all(any(abs(lens[i] - c[i]) > sz[i] / 2 + r for i in range(3)) for _, c, sz, _ in B[C])

def best_wide(z, ok_lens, want, fov=WIDE, small=0.0):
    """Search the room for a lens at height z that sees every wanted head in one 9:16 picture; most classmates wins.
    small = the least share of the picture's height the boy may be."""
    top = None; hw = half(fov)
    for x in np.arange(W + 0.8, E - 0.8, 0.8):
        for y in np.arange(S + 0.8, N - 0.8, 0.8):
            L = (x, y, z)
            if not ok_lens(L) or not free(L): continue
            if share(3.75, math.dist(L[:2], boy[:2]), fov) < small: continue
            pts = [head(C, w) for w in want]
            if not all(sees(C, L, (boy[0], boy[1], z0), "Boy") for z0 in (2.2, 0.8)): continue   # the whole boy, not only his head
            if spread(L, pts) > 2 * hw - 5 or not all(sees(C, L, head(C, w), w) for w in want): continue
            b = [(bearing(L, p) - bearing(L, pts[0]) + 180) % 360 - 180 for p in pts]; mid0 = bearing(L, pts[0])
            for m in np.arange(max(b) - hw + 2.5, min(b) + hw - 2.4, 3):
                k = seen_kids(L, mid0 + m, hw)
                if top is None or len(k) > len(top[1]): top = (L, k, mid0 + m)
    return top
def wall_angle(L): a = abs(bearing(L, boy)) % 180; return min(a, 180 - a)
def say(t): return "no such lens in the room" if t is None else f"lens x {t[0][0]:.1f} y {t[0][1]:.1f} z {t[0][2]:.1f}, {len(t[1])} classmates' heads clear, the boy {share(3.75, math.dist(t[0][:2], boy[:2]), WIDE):.2f} of the picture high"

if __name__ == "__main__":
    at40 = lambda L: 30 <= wall_angle(L) <= 50
    t = best_wide(2.4, at40, ("Boy", "Miss Hale"), small=0.15); check("s1 boy + Miss Hale + a classmate, knee 2.4, 40 degrees to the door wall (+-10)", bool(t and len(t[1]) >= 1), say(t))
    for note, z, ok, want in (("without Miss Hale", 2.4, at40, ("Boy",)), ("lens at 3.4", 3.4, at40, ("Boy", "Miss Hale")), ("any angle", 2.4, lambda L: True, ("Boy", "Miss Hale")), ("any angle, without Miss Hale", 2.4, lambda L: True, ("Boy",))):
        print(f"     s1, {note}:", say(best_wide(z, ok, want, small=0.15)))
    t = best_wide(2.8, lambda L: L[1] < ROWS[-1] - 2, ("Boy", "Miss Hale")); check("s3 boy + Miss Hale from the back of the room, hip 2.8", bool(t), say(t))
    B[C] = [b for b in B[C] if not b[0].startswith("Boy")]; person(C, "Boy", E - 1.6, PEG, 270, RED); boy = head(C, "Boy")
    t = best_wide(2.6, lambda L: L[0] < 6 and L[1] > 5, ("Boy", "Miss Hale")); check("s21 boy by the peg + Miss Hale from the front window corner, knee 2.6", bool(t), say(t))
    B[C] = [b for b in B[C] if not b[0].startswith("Boy")]; person(C, "Boy", 3.4, 0, 270, RED); boy = head(C, "Boy")
    L = (W - 9, 1.0, 2.6); check("s25 Junie through the tall window from outside", sees(C, L, junie, "Junie"), f"lens 9 studs outside, she is {share(2.25, 9 + junie[0] - W, WIDE):.2f} of the picture high")
    L = (-2.6, -1.6, 3.0); door = (E, sum(DOOR) / 2, 4); a = spread(L, [boy, door])
    check("s32 past Junie's window-side shoulder: the boy's face and the open door in one picture", sees(C, L, boy, ("Boy", "Junie")) and a < 2 * half(FULL), f"{a:.0f} degrees apart, picture {2 * half(FULL):.0f} wide, face clear: {sees(C, L, boy, ('Boy', 'Junie'))}")
    B[C] = [b for b in B[C] if not b[0].startswith("Boy")]
    L = (14, -3.2, 3.0); seat = (0.9, 0, 0.8); check("s33 Junie and the empty half of her seat from 14 studs down the aisle", sees(C, L, junie, "Junie") and sees(C, L, seat, ("r1c1", "Junie")), f"her head clear: {sees(C, L, junie, 'Junie')}, seat clear: {sees(C, L, seat, ('r1c1', 'Junie'))}, window behind her: {W - 0.6 < W and WIN[0][0] < 0.9 < WIN[0][1]}")
    check("s5 bare peg and door follow the photo toward the front", CARD < PHOTO < PEG < DOOR[0], f"card {CARD}, photo {PHOTO}, peg {PEG}, door {DOOR[0]}")
    check("twenty named pegs fit before the back wall", PEGS[-1] - 0.6 > S and PEGS[0] + 0.6 < CARD - 0.65, f"last coat {PEGS[-1] - 0.6 - S:.1f} from the back wall")
    check("walking room, studs", min(COLS[1] - 1.75 - 1.75, ROWS[0] - 1 - (ROWS[1] + 3.35)) >= 3, f"beside Junie {COLS[1] - 3.5:.1f}, behind the front row {ROWS[0] - 1 - ROWS[1] - 3.35:.1f}; a child with arms is 3.0")
    print(f"     s6-s7: gap between Junie's chair and the window wall {-1.75 - W:.1f}; she is 3.0 wide with arms, so she stands there side-on or with arms in front")
    a = share(3.75, HALL[-1] + 1.2 + 8 - HALL[0], WIDE); check("s9 the boy small in the hall, share of the picture", 0.15 <= a <= 0.4, f"{a:.2f}")
    for d in (2.0,): check("s16 last frame: the red boy in the oldest photo, share of the picture", share(0.42, math.hypot(d, 0.2), WIDE) > 0.12, f"{share(0.42, d, WIDE):.2f} at {d} studs")
    a = 2 * math.degrees(math.atan(1.35 / 2.5)); check("s18 picture 1.2 to 3.9 up the wall from 2.5 studs", 45 <= a <= 65, f"needs a {a:.0f} degree lens, 1.5 wide")
    check("s12 lens across the hall, studs to the boy", 14 - 1.6 - 0.8 >= 0.6 * 1.1 * 8.25 / (2 * math.tan(math.radians(19))), f"{14 - 2.4:.1f} there")

    # Studio block-out, in the 'before' state (boy at the photo). Everything goes in one model per set, 200 studs apart
    person(C, "Boy", E - 1.6, PHOTO, 90, NAVY)
    out = ["-- Written by layout.py: change numbers there, not here. Plain blocks only, no dressing.",
           "assert(workspace:GetAttribute('ClassPhoto'), 'not Class Photo\\'s own place: set the workspace attribute ClassPhoto first')"]
    for i, (s, rows) in enumerate(B.items()):
        out += [f"do local old = workspace:FindFirstChild('LAYOUT_{s}'); if old then old:Destroy() end",
                f"local m = Instance.new('Model'); m.Name = 'LAYOUT_{s}'; local O = Vector3.new({i * 200}, 0, 0)",
                "for _, b in {"] + ["{" + f"'{n}',{c[0]:.3f},{c[2]:.3f},{-c[1]:.3f},{z[0]:.3f},{z[2]:.3f},{z[1]:.3f},{k[0]},{k[1]},{k[2]}" + "}," for n, c, z, k in rows] + [
                "} do local p = Instance.new('Part'); p.Name = b[1]; p.Anchored = true; p.Position = O + Vector3.new(b[2], b[3], b[4]); p.Size = Vector3.new(b[5], b[6], b[7])",
                "p.Color = Color3.fromRGB(b[8], b[9], b[10]); p.Material = Enum.Material.SmoothPlastic; if b[1] == 'pane' then p.Transparency = 0.85; p.CastShadow = false end p.Parent = m end", "m.Parent = workspace end"]
    out.append(f"return 'built {sum(map(len, B.values()))} blocks'")
    open("projects/class-photo/studio/blockout.luau", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")

    # the map
    K = 15; im = np.full((900, 1330, 3), 245, np.uint8)
    for s, ox, oy in ((C, 90, 370), (D, 1010, 700)):
        P = lambda x, y: (int(ox + x * K * (1 if s == C else 0.9)), int(oy - y * K * (1 if s == C else 0.9)))
        for n, c, z, k in B[s]:
            if n in ("OUR CLASSES sign", "pane") or "ceiling" in n or "beyond" in n or "head" in n and not n.endswith(" head"): continue
            cv2.rectangle(im, P(c[0] - z[0] / 2, c[1] + z[1] / 2), P(c[0] + z[0] / 2, c[1] - z[1] / 2), k[::-1], -1)
            if n == "floor" or "desk" in n: cv2.rectangle(im, P(c[0] - z[0] / 2, c[1] + z[1] / 2), P(c[0] + z[0] / 2, c[1] - z[1] / 2), (90, 90, 90), 1)
        def txt(t, x, y): cv2.putText(im, t, P(x, y), 0, 0.45, (20, 20, 20), 1, cv2.LINE_AA)
        if s == C:
            for t, x, y in (("board", 11, 19.4), ("Miss Hale", 17.6, 17.4), ("open door", 26.5, 19.6), ("bare peg", 27.6, 12.9), ("PHOTO", 26, 10.7), ("card", 28.8, 8.5), ("20 pegs", 28.2, -3.6), ("Junie", -2.6, -2.2), ("tall window", -3.4, 5), ("wide aisle", 2.4, 3.6)): txt(t, x, y)
        else:
            for t, x, y in (("classroom door", -1.6, -0.3), ("last year", 0.6, 9.7), ("oldest", 1.8, 21), ("other class crosses", -6, -12.6), ("lockers", -4.6, 30), ("bench", -4.6, 14), ("far end", -2, 42)): txt(t, x, y)
    cv2.putText(im, "Class Photo: layout on paper (studs; a grown-up is 5 tall, a child 3.75)", (24, 32), 0, 0.7, (20, 20, 20), 1, cv2.LINE_AA)
    cv2.putText(im, f"classroom {E - W:.0f} x {N - S} x {H}", (90, 850), 0, 0.6, (20, 20, 20), 1, cv2.LINE_AA); cv2.putText(im, f"hallway 14 x {HN - HS} x {HH}", (900, 80), 0, 0.6, (20, 20, 20), 1, cv2.LINE_AA)
    cv2.imwrite("projects/class-photo/layout.jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 88])
    print(f"{len(bad)} FAIL" if bad else "all pass"); sys.exit(1 if bad else 0)

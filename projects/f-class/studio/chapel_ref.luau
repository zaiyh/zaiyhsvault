-- MIRROR CHAPEL. Plan and reasons: projects/f-class/places.md. x -9..9, z -20..26, pointed, 22 high. Names: MIRROR_ CRADLE0_ (the one being read) CRADLE1_..6_ RIBBON1_.. LECTERN_ TRAY_ BELL_ BOARD_ ROPE_
open("CHAPEL") local RN, CYL = Random.new(5), Enum.PartType.Cylinder local BACK = A(0, math.pi, 0)
local ST, ST2, SIL, NAVY = C(176, 184, 200), C(138, 148, 170), C(206, 212, 222), C(78, 96, 130)
local function sh(c, k) return Color3.new(math.clamp(c.R * k, 0, 1), math.clamp(c.G * k, 0, 1), math.clamp(c.B * k, 0, 1)) end
local lib = {} local PM, tmp = require(SS.PaintedMesh:Clone()), Instance.new("Folder") for _, set in { "chapel_kit", "hall_kit", "class_badge", "class_mirror" } do for name, l in PM.build(SS.MeshData[set], tmp) do lib[name] = l end end
local function M(key, as, cf, k, mat, col) k = k or 1 for _, q in lib[key] do local p = q:Clone() p.Name = as p.Anchored = true p.CanCollide = false p.Size *= k p.CFrame = CF(O) * cf * CF(q:GetAttribute("Mid") * k) if mat then p.Material = mat end if mat == MT.Neon then p.CastShadow = false end if col then p.Color = col end p.Parent = K end end
-- floor: worn slabs, a silver strip on each side of the free middle
for zi = 0, 11 do for xi = 0, 4 do local x, z = -10 + xi * 4, -20 + zi * 4 B("Floor", x, x + 3.95, -.5, RN:NextNumber(-.03, 0), z, z + 3.95, sh((xi + zi) % 2 == 0 and ST or ST2, RN:NextNumber(.88, 1.08)), MT.Slate) end end B("FloorBed", -10.5, 10.5, -.8, -.08, -20.5, 28.5, C(30, 34, 48)) for _, x in { -2.6, 2.6 } do B("Strip", x - .09, x + .09, -.3, .02, -12.15, 27.5, SIL, MT.Metal) end
-- walls in courses, then the vault: boards follow the ribs' line
for _, s in { -1, 1 } do for zi = 0, 11 do for yi = 0, 3 do local z = -20 + zi * 4 - (yi % 2) * 2 B("Wall", s > 0 and 9.5 or -10.5, s > 0 and 10.5 or -9.5, yi * 2.5, yi * 2.5 + 2.45, math.max(z, -20), math.min(z + 3.95, 28), sh(ST2, RN:NextNumber(.82, 1.05)), MT.Sandstone) end end B("WallBed", s > 0 and 9.7 or -10.6, s > 0 and 10.6 or -9.7, .06, 9.9, -20.2, 28.2, C(36, 42, 60))
	local pts = { V(s * 9.9, 9.6, 0) } for i = 0, 12 do local a = 1.31 * i / 12 pts[#pts + 1] = V(s * (-3.1 + 12.1 * math.cos(a) + .5), 11.3 + 11 * math.sin(a) / math.sin(1.31), 0) end
	for i = 1, #pts - 1 do local a, b = pts[i], pts[i + 1] local p = B("Vault", 0, 1, 0, 1, 0, 1, sh(NAVY, i % 2 == 0 and .92 or 1.02)) p.Size = V(.4, (b - a).Magnitude + .12, 48.5) p.CFrame = CF(O) * CF((a + b) / 2 + V(0, 0, 4)) * A(0, 0, math.atan2(b.Y - a.Y, b.X - a.X) - rad(90)) end
	B("Rail", s > 0 and 9.2 or -9.5, s > 0 and 9.5 or -9.2, 4.1, 4.35, -20, 28, SIL, MT.Metal) B("Skirt", s > 0 and 9.1 or -9.5, s > 0 and 9.5 or -9.1, 0, .55, -20, 28, sh(ST2, .7), MT.Slate)
	for i = 0, 5 do M("rib", "RIB", CF(0, 0, -18 + i * 8) * (s > 0 and CF() or BACK), 1.02) end end
B("WallEnd", -10.5, 10.5, 0, 23, -21, -20, sh(ST2, .8), MT.Sandstone) B("WallBack", -10.5, 10.5, 0, 23, 28.02, 29, sh(ST2, .7), MT.Sandstone)
B("Ridge", -1.3, 1.3, 21.95, 22.6, -19.95, 27.95, sh(NAVY, .8)) B("RidgeTrim", -.22, .22, 21.7, 21.94, -19.9, 27.9, SIL, MT.Metal)
-- the moonlit window over the way in: the bright end when we look back at the parents
M("window_arch", "WINDOW", CF(0, 4.6, 27.7), .76, nil, C(170, 184, 214)) local wp = B("PANE", -2.35, 2.35, 4.7, 16.2, 27.9, 27.98, C(92, 128, 152), MT.Neon) wp.CastShadow = false for i = 1, 16 do local w = 2.3 * math.sqrt(math.max(0, 1 - (i / 16.5) ^ 1.7)) B("PANE", -w, w, 15.97 + i * .23, 16.2 + i * .23, 27.9, 27.98, C(92, 128, 152), MT.Neon).CastShadow = false end light("SpotLight", "WindowGlow", 0, 13, 26, 1.1, 34, C(150, 178, 240), false, 70, V(0, 2, 6))
-- three round steps, the mirror, the one cradle before it
for i = 0, 2 do local p = B("STEP", -1, 1, 0, 1, -1, 1, sh(ST, 1.15 - i * .05), MT.Slate) p.Shape = CYL p.Size = V(.5, 17 - i * 2.4, 17 - i * 2.4) p.CFrame = CF(O) * CF(0, .25 + i * .5, -17.5) * A(0, 0, rad(90)) end
for _, n in { "base", "frame", "letters", "glass", "crown" } do M("mirror_" .. n, "MIRROR_" .. n, CF(0, 1.5, -18) * BACK, 1.02) end
local function crib(n, kind, cf, letter, k) k = k or 1 M(kind, n, cf, k) M("baby", n .. "Baby", cf * CF(0, 1.34 * k, -.52 * k) * A(rad(-26), 0, 0), .98 * k) if letter then M("badge_" .. letter, n .. "Badge", cf * CF(0, 1.16 * k, -1.5 * k), .95 * k) end end
crib("CRADLE0_", "cradle_open", CF(0, 1.5, -11.9) * A(0, 0, 0), nil, 1)
-- the row: head to the wall, badge to the aisle. Number 3 is the rich one
local LET = { "D", "B", "S", "F", "C", "E", "A" } for i = 1, 7 do crib("CRADLE" .. i .. "_", i == 3 and "cradle_gold" or "cradle", CF(-6.2, 0, 24.5 - i * 4.1) * A(0, rad(-90) + RN:NextNumber(-.05, .05), 0), LET[i], i == 3 and 1.18 or 1) end
-- ribbons with letters over the row and over the queue, F low and S high
local UP = { "F", "E", "D", "C", "B", "A", "S" } for i, l in UP do local z, y = 23 - i * 4.6, 10.6 + i * .75 for _, x in { -4.6, 4.6 } do M("ribbon", "RIBBON" .. i .. "_", CF(x, y, z) * A(0, RN:NextNumber(-.25, .25), 0), .8) M("badge_" .. l, "RIBBON" .. i .. "_Badge", CF(x, y - 1.5, z + .22) * BACK, .9) local w = B("RibbonCord", x - .03, x + .03, y, 19.5, z - .03, z + .03, C(40, 46, 66)) w.CastShadow = false end end
-- the clerk's corner, right of the mirror
M("lectern", "LECTERN_", CF(5.0, 0, -7.6) * A(0, rad(118), 0), 1) M("tray", "TRAY_", CF(7.4, 0, -5.2), 1) for i, l in { "F", "C", "E", "B", "D" } do M("badge_" .. l, "TRAY_Badge", CF(7.4 + math.cos(i * 1.25) * .5, 3.02 + (i % 2) * .12, -5.2 + math.sin(i * 1.25) * .5) * A(rad(84), i, 0), .7) end
M("chapel_bell", "BELL_", CF(9.45, 8.2, -9.9) * A(0, rad(90), 0), 1.3)
-- the queue: posts and rope on the right, leading to the mirror
for i = 0, 5 do local z = 22 - i * 4.05 M("queue_post", "ROPE_Post", CF(2.9, 0, z), .95) if i < 5 then M("queue_rope", "ROPE_", CF(2.9, .08, z - 2.02) * A(0, rad(90), 0), 1) end end
-- tall candles: small lights that go back into the dark
for i = 0, 5 do for _, s in { -1, 1 } do local z = 18 - i * 5.4 if s > 0 or i % 2 == 0 then local x = s > 0 and 8.1 or -8.7 M("candle_stand", "CANDLE", CF(x, 0, z), .95) M("candle_stand_flame", "CANDLEFlame", CF(x, 0, z), 1, MT.Neon) end end end for _, x in { -5.6, 5.6 } do M("candle_stand", "CANDLE", CF(x, .5, -14.2), 1.15) M("candle_stand_flame", "CANDLEFlame", CF(x, .5, -14.2), 1.15, MT.Neon) end
-- LIGHT: blue-black; one cold shaft on the cradle, one along the row, silver from the glass
light("SpotLight", "SHAFT_Key", 1.5, 19.5, -6, .65, 30, C(240, 244, 255), true, 28, V(0, 2.4, -12)) light("SpotLight", "RowKey", 2.5, 15, 19, 1.25, 38, C(240, 240, 244), true, 50, V(-7, 1, 8)) light("SpotLight", "QueueKey", -2, 15, 17, .5, 34, C(170, 210, 220), false, 50, V(5.5, 2, 5))
light("SpotLight", "MirrorWash", 0, 13, -4, .75, 26, C(222, 230, 248), false, 74, V(0, 8, -19)) light("PointLight", "MIRROR_Light", 0, 8.6, -13.2, .5, 18, C(236, 240, 255), false) light("SpotLight", "ParentsKey", -2.4, 8.5, -14.6, .3, 14, C(255, 246, 236), true, 60, V(0, 4, -7))
light("SpotLight", "VaultCool", 0, 5, 20, .9, 34, C(120, 190, 214), false, 90, V(0, 20, 4)) light("SpotLight", "FloorMoon", 0, 17, 26.5, .4, 40, C(190, 222, 240), true, 34, V(0, 0, 10))
for _, q in { { 7.6, 12 }, { 7.6, 1.4 }, { -7.4, 7 } } do light("PointLight", "CandleGlow", q[1], 6.2, q[2], .6, 11, C(224, 230, 255), false) end
-- the moon from the back window: three pale beams that reach the aisle
for i = -1, 1 do local a, b = V(i * 1.3, 14, 27), V(i * 2.2, .2, 7) local p = B("BEAM", 0, 1, 0, 1, 0, 1, C(206, 230, 244), MT.Neon) p.Size = V(1.0, .5, (b - a).Magnitude) p.CFrame = CF(O) * CFrame.lookAt((a + b) / 2, b) p.Transparency = .95 p.CastShadow = false p.CanCollide = false end
grade({ clock = 0, sun = 0, amb = C(86, 91, 106), out = C(86, 91, 106), env = 0, exp = .1, tint = C(248, 250, 255), con = .12, sat = .04, bloom = { .5, 24, 1.5 } }) tmp:Destroy() local a = lib.mirror_crown[1] return string.format("chapel %d, mirror top %.1f", #K:GetChildren(), 1.5 + 1.02 * (a:GetAttribute("Mid").Y + a.Size.Y / 2))

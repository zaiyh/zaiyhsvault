-- DUNN'S, the memory shop, inside and front (Memory Shop set 1, 2026-12-25). Run: run_bay.py dunns
-- Local frame b: front (street) is -Z, +X is plan south. Room 15 x 23 x 12, floor top 0.35 = the pavement.
-- Hand-placed: a small shop one man has kept for forty years. RED only on the bike. Needs ServerStorage.MS_Kit.
local Lay = root:FindFirstChild("Layout"); local bl = Lay and Lay:FindFirstChild("W3_Dunns"); if bl then bl:Destroy() end
local S = reset("Dunns")
local kit = game:GetService("ServerStorage").MS_Kit
local b = plotCF({ x = -23, z = 134, face = "E" })
local FY = 0.35
local function at_(x, y, z, yaw) return b * CF(x, y, z) * A(0, math.rad(yaw or 0), 0) end
local function put(name, parent, cf, scale) local m = kit[name]:Clone(); if scale then m:ScaleTo(scale) end; m:PivotTo(cf); m.Parent = parent; return m end
local cream2, green, oak, oakD, brassC = C(232, 222, 198), C(108, 140, 122), C(150, 104, 66), C(98, 66, 42), C(196, 152, 66)
-- ===== shell: four walls, floor, ceiling, roof =====
local sh = G("Shell", S)
P(sh, "Floor", V(16, 0.5, 24), at_(0, FY - 0.25, 0), C(150, 112, 78), M.WoodPlanks)
P(sh, "Ceiling", V(15, 0.4, 23), at_(0, 12.2, 0), cream2, M.Plaster)
for _, z in { -8, -3, 2, 7 } do P(sh, "Beam", V(15, 0.7, 0.8), at_(0, 11.7, z), oakD, M.Wood) end
P(sh, "WallBack", V(16, 13, 0.5), at_(0, 6.5, 11.75), cream2, M.Plaster)
for _, s in { -1, 1 } do
  P(sh, "WallSide", V(0.5, 13, 23), at_(s * 7.75, 6.5, 0), cream2, M.Plaster)
  P(sh, "Wainscot", V(0.16, 3.2, 14.6), at_(s * 7.42, FY + 1.6, -4.2), green, M.WoodPlanks)
  P(sh, "DadoRail", V(0.3, 0.22, 14.6), at_(s * 7.36, FY + 3.3, -4.2), oak, M.Wood)
end
-- front wall: door on the south end, the big window beside it
wall(sh, "WallFront", at_(0, 0, -11.75, 180), 16, 13, 0.5, { { -6.6, -3.2, 0, 6.75 }, { -1.8, 6.6, 1.5, 7.7 } }, C(172, 204, 226), M.WoodPlanks)
do
  local rise = 6
  Wd(sh, "RoofF", V(17, rise, 12.6), b * CF(0, 13 + rise / 2, -6.25), slate, M.Slate)
  Wd(sh, "RoofB", V(17, rise, 12.6), b * CF(0, 13 + rise / 2, 6.25) * A(0, math.pi, 0), slate, M.Slate)
end
-- ===== window: frame, bars, glass; ledge with the red bike's place =====
local wn = G("Window", S)
for _, x in { -6.6, -2.4, 1.8 } do P(wn, "Post", V(0.32, 6.4, 0.7), at_(x, 4.6, -11.75), white, M.Wood) end
for _, y in { 1.5, 5.9, 7.7 } do P(wn, "Rail", V(8.7, y == 5.9 and 0.2 or 0.34, 0.7), at_(-2.4, y, -11.75), white, M.Wood) end
for _, x in { -4.5, -0.3 } do P(wn, "Bar", V(0.14, 1.7, 0.4), at_(x, 6.8, -11.75), white, M.Wood) end
local gl = P(wn, "Glass", V(8.2, 6, 0.08), at_(-2.4, 4.6, -11.85), C(214, 232, 238), M.Glass); gl.Transparency = 0.86; gl.CastShadow = false
P(wn, "Ledge", V(8.6, 1.15, 2.6), at_(-2.4, FY + 0.57, -10.15), oak, M.WoodPlanks); P(wn, "LedgeTop", V(8.8, 0.14, 2.8), at_(-2.4, FY + 1.2, -10.15), oakD, M.Wood)
P(wn, "LedgeCloth", V(6.4, 0.05, 2.2), at_(-2.4, FY + 1.3, -10.15), C(238, 232, 214), M.Fabric)
-- ===== door: its own model, hinged at local x = 6.5 (attribute Hinge), glass above, card, handle =====
local dr = G("Door", S)
do
  local c = at_(4.9, FY, -11.75)
  for _, x in { -1.5, 1.5 } do P(dr, "Stile", V(0.36, 6.3, 0.28), c * CF(x, 3.15, 0), green, M.Wood) end
  for _, y in { 0.35, 2.75, 6.1 } do P(dr, "Rail", V(2.7, y == 0.35 and 0.7 or 0.4, 0.28), c * CF(0, y, 0), green, M.Wood) end
  P(dr, "Panel", V(2.66, 2, 0.14), c * CF(0, 1.65, 0), C(92, 122, 106), M.Wood)
  local g = P(dr, "DoorGlass", V(2.66, 3, 0.06), c * CF(0, 4.45, 0), C(214, 232, 238), M.Glass); g.Transparency = 0.86; g.CastShadow = false
  P(dr, "Bar", V(0.1, 3, 0.16), c * CF(0, 4.45, 0), green, M.Wood)
  for _, z in { -0.32, 0.32 } do ball(dr, "Handle", 0.3, c * CF(-1.45, 3.0, z), brassC, M.Metal) end
  P(dr, "HandlePlate", V(0.24, 0.8, 0.36), c * CF(-1.45, 3.0, 0), brassC, M.Metal)
  local card = P(dr, "Card", V(1.5, 0.95, 0.05), c * CF(0.25, 4.7, -0.2), C(246, 240, 222), M.SmoothPlastic)
  label(gui(card, Enum.NormalId.Front, 120), "OPENS AT NINE", 0.5, 0.5, 0.86, 0.7, C(60, 52, 46), Enum.Font.Fondamento)
  label(gui(card, Enum.NormalId.Back, 120), "OPEN", 0.5, 0.5, 0.86, 0.7, C(60, 52, 46), Enum.Font.Fondamento)
  dr:SetAttribute("Hinge", c * CF(1.65, 0, 0))
  for _, e in { { V(0.3, 6.7, 0.8), 3.15, 3.35 }, { V(0.3, 6.7, 0.8), 6.65, 3.35 } } do P(sh, "DoorPost", e[1], at_(e[2], e[3], -11.75), white, M.Wood) end
  P(sh, "DoorHead", V(3.8, 0.35, 0.8), at_(4.9, 6.85, -11.75), white, M.Wood)
  P(sh, "Mat", V(3, 0.08, 1.8), at_(4.9, FY + 0.04, -10.2), C(118, 98, 70), M.Fabric)
end
local bell = put("ShopBell", S, at_(4.9, 7.25, -11.48, 180))                         -- over the door, reaching into the room
-- ===== counter =====
local ct = G("Counter", S)
P(ct, "Body", V(10.6, 2.45, 1.6), at_(-2.1, FY + 1.22, 4.2), oak, M.WoodPlanks)
P(ct, "Plinth", V(10.7, 0.35, 1.8), at_(-2.1, FY + 0.18, 4.2), oakD, M.Wood)
P(ct, "Top", V(11.1, 0.24, 2.3), at_(-2.05, FY + 2.58, 4.1), oakD, M.Wood); P(ct, "TopEdge", V(11.2, 0.1, 2.4), at_(-2.05, FY + 2.44, 4.1), oak, M.Wood)
for i = 0, 4 do P(ct, "PanelFrame", V(1.8, 1.8, 0.12), at_(-6.45 + i * 2.17, FY + 1.35, 3.36), oakD, M.Wood); P(ct, "PanelIn", V(1.4, 1.4, 0.14), at_(-6.45 + i * 2.17, FY + 1.35, 3.34), C(166, 118, 78), M.Wood) end
local topY = FY + 2.7
-- ===== the wall of jars =====
local NAMES = { "ANNA", "BEN", "CLARA", "DOT", "EDDIE", "FERN", "GUS", "HOLLY", "IVOR", "JUNE", "KIT", "LENA", "MAX", "NELL", "OTIS", "PEARL", "QUINN", "ROSA", "SAM", "TESS", "UNA", "VIC", "WREN", "YAN", "ADA", "BRAM", "CORA", "DEAN", "ELSIE", "FRED", "GRETA", "HUGH", "IDA", "JACK", "KAY", "LEO", "MABEL", "NED", "OLIVE", "PIP", "RUBY", "SID", "TILLY", "WALT", "ZOE", "ALMA", "BERT", "CECIL", "DAISY", "EWAN" }
local jn = 0
local function jar(parent, cf, name, fill, lit)
  local g = G("Jar_" .. name, parent)
  local j = put("Jar", g, cf); j.Name = "Glass"
  -- marbles are real round Parts: the imported marble meshes came in with ragged fins where the balls touch (seen up close)
  local n, blue, r = ({ MarblesFew = 4, MarblesSome = 10, MarblesFull = 33 })[fill], fill == "MarblesFull", 0.155
  local mm = G("Marbles", g)
  for q = 0, n - 1 do
    local lay, k = q // 7, q % 7; local a = k * math.pi / 3 + lay * 0.52 + jn; local d = k == 6 and 0.04 or 0.36
    if n == 4 then d = 0.27; a = k * 1.57 + jn end
    local c = blue and (q % 3 == 0 and C(52, 84, 196) or C(26, 44, 132)) or ({ C(255, 170, 70), C(255, 206, 92), C(255, 236, 196) })[(q + jn) % 3 + 1]
    local b_ = ball(mm, "Marble", r * 2, cf * CF(math.cos(a) * d, 0.13 + r + lay * 0.262 + (k == 6 and 0.05 or 0) + ((q * 7) % 5) * 0.006, math.sin(a) * d), c, blue and M.Glass or M.SmoothPlastic)
    b_.Reflectance = blue and 0.06 or 0; b_.CastShadow = false
    if lit and q == n // 2 then light(b_, blue and C(90, 130, 255) or c, lit, 3.2) end
  end
  local pc, pw = V(0, 0.78, -0.7), V(0.56, 0.36, 0)
  for _, d in j:GetDescendants() do if d:IsA("BasePart") and d.Name:lower():find("^paper") then pc = cf:PointToObjectSpace(d.Position); pw = d.Size end end
  local lb = P(g, "Label", V(math.max(pw.X, pw.Z) * 0.9, 0.34, 0.02), cf * CF(pc.X, pc.Y, pc.Z - math.min(pw.X, pw.Z) / 2 - 0.012), C(240, 230, 205), M.SmoothPlastic); lb.Transparency = 1; lb.CastShadow = false
  label(gui(lb, Enum.NormalId.Front, 130), name, 0.5, 0.5, 0.92, 0.8, C(58, 48, 42), Enum.Font.PatrickHand)
  jn += 1; if jn % 20 == 0 then task.wait() end
  return g
end
local function nextName() return NAMES[(jn * 7) % #NAMES + 1] end
local wl = G("JarWall", S)
local ROWS = { 1.0, 3.15, 5.3, 7.45, 9.6 }
P(wl, "Back", V(15, 11.2, 0.1), at_(0, 6, 11.42), C(104, 138, 126), M.WoodPlanks)   -- painted sea green: the gold jars stand off it
for i, y in ROWS do
  P(wl, "Shelf", V(15, 0.18, 1.7), at_(0, y - 0.09, 10.6), oak, M.Wood); P(wl, "ShelfLip", V(15, 0.12, 0.1), at_(0, y + 0.02, 9.74), brassC, M.Metal)
  for c = 0, 8 do
    if not (i == 3 and c == 5) then                                    -- the gap where Toby's jar lives (eye height, right of the middle)
      jar(wl, at_(-6.6 + c * 1.65, y, 10.5, ((i * 5 + c * 3) % 7 - 3) * 2.5), nextName(), (i * 3 + c * 5) % 4 == 0 and "MarblesSome" or "MarblesFew", (i + c) % 3 == 0 and 0.9 or nil)
    end
  end
end
for _, x in { -7.4, -2.5, 2.45, 7.4 } do P(wl, "Upright", V(0.2, 11.2, 1.7), at_(x, 5.8, 10.6), oakD, M.Wood) end
S:SetAttribute("TobyShelf", at_(-6.6 + 5 * 1.65, ROWS[3], 10.5))
-- jars on both side walls behind and before the counter
local sw = G("JarSides", S)
for _, s in { -1, 1 } do
  for _, y in { 5.3, 7.45, 9.6 } do
    P(sw, "Shelf", V(1.6, 0.18, 14.5), at_(s * 6.7, y - 0.09, 1.2), oak, M.Wood); P(sw, "ShelfLip", V(0.1, 0.12, 14.5), at_(s * 5.9, y + 0.02, 1.2), brassC, M.Metal)
    for _, z in { -5.6, -1, 3.4, 8 } do P(sw, "Bracket", V(1.3, 0.12, 0.2), at_(s * 6.8, y - 0.25, z), oakD, M.Wood) end
    for c = 0, 7 do if (c * 3 + y * 10 // 1) % 9 ~= 0 then jar(sw, at_(s * 6.7, y, -5.2 + c * 1.72, s * 90 + (c % 3 - 1) * 4), nextName(), (c + s) % 4 == 0 and "MarblesSome" or "MarblesFew", c % 3 == 1 and 0.8 or nil) end end
  end
end
-- a jar shelf over the street window: the wall behind the boy in his close-up (lifts out with the wall in s1)
local jo = G("JarWindow", S)
P(jo, "Shelf", V(6.9, 0.18, 1.3), at_(-2.75, 7.92, -10.85), oak, M.Wood); P(jo, "ShelfLip", V(6.9, 0.12, 0.1), at_(-2.75, 8.03, -10.18), brassC, M.Metal)
for _, x in { 0.4, -2.75, -5.9 } do P(jo, "Bracket", V(0.2, 0.5, 1.1), at_(x, 7.6, -10.95), oakD, M.Wood) end
for c = 0, 3 do jar(jo, at_(-0.15 - c * 1.65, 8.01, -10.85, 180 + (c % 3 - 1) * 5), nextName(), c % 2 == 0 and "MarblesSome" or "MarblesFew", c % 2 == 0 and 0.8 or nil) end
for i = 0, 8 do P(jo, "Flag", V(0.5, 0.42, 0.03), at_(0.45 - i * 0.8, 7.5 - (i % 2) * 0.06, -10.16) * A(0, 0, math.rad(45)), ({ C(196, 74, 60), C(240, 226, 196), C(70, 128, 150) })[i % 3 + 1], M.Fabric) end
-- two jars that act: Toby's (dark, full) and the lady's (almost empty) stand on the counter
local act = G("Acting", S)
local tj = jar(act, at_(-0.4, topY, 3.7), "TOBY", "MarblesFull", 0.7); tj.WorldPivot = at_(-0.4, topY, 3.7); tj:ScaleTo(0.85)
P(ct, "KidStep", V(2.6, 0.18, 1.7), at_(-1.5, FY + 0.61, 2.05), oak, M.WoodPlanks); for _, x in { -2.6, -0.4 } do P(ct, "KidStepSide", V(0.2, 0.52, 1.6), at_(x, FY + 0.26, 2.05), oakD, M.Wood) end   -- the step children stand on
-- ===== south wall by the queue: bread, tins, kettles (what people come in for) =====
local gd = G("Goods", S)
P(gd, "Dresser", V(1.5, 2.6, 7.6), at_(6.65, FY + 1.3, -3.6), oak, M.WoodPlanks); P(gd, "DresserTop", V(1.7, 0.16, 7.8), at_(6.6, FY + 2.68, -3.6), oakD, M.Wood)
for i, col in { C(108, 150, 166), C(226, 190, 96), C(120, 150, 112), C(222, 214, 196), C(92, 116, 150) } do
  local c = at_(6.7, FY + 2.76, -6.9 + i * 0.62)
  cyl(gd, "Tin", 0.5, 0.72, c * CF(0, 0.36, 0), col, M.Metal); cyl(gd, "TinLid", 0.54, 0.09, c * CF(0, 0.74, 0), brassC, M.Metal); cyl(gd, "TinBand", 0.515, 0.24, c * CF(0, 0.36, 0), cream2, M.SmoothPlastic)
end
for _, d in { -5.9, -3.6, -1.3 } do P(gd, "Drawer", V(0.1, 0.8, 1.9), at_(5.86, FY + 1.9, d), C(166, 118, 78), M.Wood); ball(gd, "Knob", 0.18, at_(5.76, FY + 1.9, d), brassC, M.Metal) end
if kit:FindFirstChild("Loaf") then for i, q in { { -2.9, 0.1, 80 }, { -2.0, 0.1, 96 }, { -1.1, 0.1, 85 }, { -2.45, 0.72, 92 }, { -1.55, 0.72, 78 } } do put("Loaf", gd, at_(6.55, FY + 2.76 + q[2], q[1], q[3])) end end
if kit:FindFirstChild("Scales") then put("Scales", ct, at_(-5.6, topY, 4.2, 0)) end
-- ===== the room's small life =====
local lf = G("Life", S)
P(lf, "Rug", V(6, 0.06, 9), at_(0.6, FY + 0.03, -3.4), C(96, 122, 140), M.Fabric); P(lf, "RugBorder", V(5.2, 0.07, 8.2), at_(0.6, FY + 0.035, -3.4), C(196, 186, 156), M.Fabric); P(lf, "RugIn", V(4.7, 0.08, 7.7), at_(0.6, FY + 0.04, -3.4), C(110, 138, 152), M.Fabric)
local bd = P(lf, "PriceBoard", V(0.14, 3.0, 3.6), at_(-7.28, FY + 5.0 - 3.0 + 1.2, -7.6), C(46, 58, 54), M.SmoothPlastic)
P(lf, "BoardFrame", V(0.1, 3.3, 3.9), at_(-7.34, FY + 3.2, -7.6), oak, M.Wood)
do local g = gui(bd, Enum.NormalId.Right, 90)
  label(g, "TODAY", 0.5, 0.14, 0.8, 0.17, C(244, 236, 214), Enum.Font.PatrickHand)
  for i, t in { "LOAF . . . one happy day", "KITE . . . a snow day", "JAM . . . a good joke" } do label(g, t, 0.5, 0.2 + i * 0.2, 0.88, 0.13, C(232, 226, 206), Enum.Font.PatrickHand) end end
sign(lf, "PAY WITH A MEMORY", V(6.4, 1.0, 0.14), at_(-1.2, 10.55, 1.52), C(98, 66, 42), C(250, 226, 160))
for _, x in { -4, 1.6 } do P(lf, "SignChain", V(0.07, 0.7, 0.07), at_(x, 11.3, 1.52), brassC, M.Metal) end
for _, q in { { -3.6, -3 }, { 2.4, -5 }, { -0.6, 6.4 } } do                                 -- hanging lamps: shade, rim, bulb, cord
  local c = at_(q[1], 9.0, q[2])
  P(lf, "Cord", V(0.07, 2.6, 0.07), c * CF(0, 1.6, 0), C(40, 38, 36), M.Fabric)
  cyl(lf, "ShadeCap", 0.5, 0.3, c * CF(0, 0.42, 0), brassC, M.Metal); cyl(lf, "ShadeTop", 1.0, 0.22, c * CF(0, 0.2, 0), green, M.Metal); cyl(lf, "Shade", 1.7, 0.2, c, green, M.Metal); cyl(lf, "ShadeRim", 1.76, 0.07, c * CF(0, -0.12, 0), brassC, M.Metal)
  local bu = ball(lf, "Bulb", 0.5, c * CF(0, -0.2, 0), C(255, 226, 168), M.Neon); bu.CastShadow = false; light(bu, C(255, 228, 190), 0.7, 14)
end
do   -- stool, crate of kindling, umbrella stand by the door, a wall clock
  local c = at_(-6.2, FY, 0.9); cyl(lf, "StoolSeat", 1.4, 0.22, c * CF(0, 2.0, 0), oak, M.Wood); for a = 0, 270, 90 do P(lf, "StoolLeg", V(0.16, 2.1, 0.16), c * A(0, math.rad(a + 45), 0) * CF(0, 1.0, 0.5) * A(math.rad(-7), 0, 0), oakD, M.Wood) end
  cyl(lf, "StoolRing", 1.15, 0.08, c * CF(0, 0.7, 0), oakD, M.Wood)
  local k = at_(1.9, 8.9, -11.38, 180); cyl(lf, "ClockRim", 1.7, 0.2, k * A(math.rad(90), 0, 0), brassC, M.Metal)
  local f = cyl(lf, "ClockFace", 1.46, 0.24, k * A(math.rad(90), 0, 0), C(248, 242, 226), M.SmoothPlastic)
  P(lf, "HandH", V(0.09, 0.42, 0.04), k * A(0, 0, math.rad(-88)) * CF(0, 0.2, -0.15), C(40, 38, 36)); P(lf, "HandM", V(0.06, 0.6, 0.04), k * CF(0, 0.3, -0.16), C(40, 38, 36))
end
-- no dust in the air: tiny drifting dots read as grain on a phone (zaiyh, V1, 2026-12-26)
-- ===== outside front: sign, bench, step, planter =====
local fr = G("Front", S)
sign(fr, "DUNN'S", V(13, 1.7, 0.4), at_(-0.6, 8.85, -12.2), C(52, 84, 108), C(250, 226, 160)); P(fr, "SignTop", V(13.4, 0.25, 0.8), at_(-0.6, 9.8, -12.25), white, M.Wood)
P(fr, "Step", V(4, 0.24, 1), at_(4.9, 0.3, -12.4), stone, M.Slate)
for _, y in { 1.75, 2.75, 3.35 } do P(fr, "BenchBoard", V(4.6, y == 1.75 and 0.16 or 0.34, y == 1.75 and 1.3 or 0.14), at_(-4, y + FY - 0.2, y == 1.75 and -13.0 or -12.42), oak, M.Wood) end
for _, x in { -6, -2 } do P(fr, "BenchEnd", V(0.22, 1.75, 1.3), at_(x, FY + 0.75, -13.0), iron, M.Metal); P(fr, "BenchBack", V(0.22, 2, 0.2), at_(x, FY + 2.4, -12.4), iron, M.Metal) end
do   -- front half of the room: pictures and a coat rail on the south wall, a kite and net floats up by the beams, sacks and a basket
  for _, q in { { 6.4, -8.9, 1.5, 1.9, C(126, 166, 186) }, { 8.7, -9.0, 1.2, 1.2, C(214, 190, 140) }, { 6.9, -6.9, 1.2, 1.5, C(158, 176, 140) } } do
    local c = at_(7.42, q[1], q[2]); P(lf, "PicFrame", V(0.14, q[4] + 0.3, q[3] + 0.3), c, oak, M.Wood); P(lf, "PicMount", V(0.16, q[4], q[3]), c * CF(-0.02, 0, 0), C(244, 238, 222), M.SmoothPlastic)
    P(lf, "PicSea", V(0.18, q[4] * 0.36, q[3] - 0.3), c * CF(-0.03, -q[4] * 0.2, 0), C(74, 120, 146), M.SmoothPlastic); P(lf, "PicSky", V(0.18, q[4] * 0.36, q[3] - 0.3), c * CF(-0.03, q[4] * 0.16, 0), q[5], M.SmoothPlastic)
  end
  local k = at_(3.6, 10.2, -7.2, 20) * A(math.rad(62), 0, math.rad(45)); P(lf, "Kite", V(1.7, 1.7, 0.06), k, C(240, 224, 168), M.Fabric); P(lf, "KiteBar", V(2.4, 0.08, 0.1), k * A(0, 0, math.rad(45)), oak, M.Wood); P(lf, "KiteSpar", V(0.08, 2.4, 0.1), k * A(0, 0, math.rad(45)), oak, M.Wood)
  for i = 1, 5 do P(lf, "KiteBow", V(0.42, 0.2, 0.05), k * CF(-0.85 - i * 0.3, -0.85 - i * 0.34, 0) * A(0, 0, i * 0.7), i % 2 == 0 and C(108, 150, 166) or C(238, 236, 226), M.Fabric) end
  for i, q in { { -6.4, -5.2, 1.5 }, { -6.5, -3.9, 1.25 } } do local c = at_(q[1], FY, q[2]); cyl(lf, "Sack", 1.35, q[3], c * CF(0, q[3] / 2, 0), C(196, 176, 134), M.Fabric); ball(lf, "SackTop", 1.3, c * CF(0, q[3], 0), C(196, 176, 134), M.Fabric); cyl(lf, "SackTie", 0.6, 0.16, c * CF(0, q[3] + 0.6, 0), oakD, M.Fabric); cyl(lf, "SackNeck", 0.75, 0.4, c * CF(0, q[3] + 0.78, 0), C(204, 186, 146), M.Fabric) end
  local u = at_(2.7, FY, -10.9); cyl(lf, "BrollyStand", 0.95, 1.5, u * CF(0, 0.75, 0), C(92, 116, 150), M.Metal); cyl(lf, "BrollyRim", 1.02, 0.1, u * CF(0, 1.5, 0), brassC, M.Metal)
  for i, col in { C(60, 84, 78), C(190, 160, 96) } do local c = u * A(0, i * 2.4, 0) * CF(0.15, 1.6, 0) * A(0, 0, math.rad(-7)); cyl(lf, "Brolly", 0.3, 2.2, c, col, M.Fabric); P(lf, "BrollyGrip", V(0.1, 0.6, 0.1), c * CF(0, 1.35, 0), oakD, M.Wood) end
end
do   -- shop front: striped awning, flower box, planter, wall lamp, number
  for i = 0, 8 do local c = at_(-6.85 + i * 1.06, 7.72, -13.05) * A(math.rad(-20), 0, 0); P(fr, "Awning", V(1.06, 0.1, 2.5), c, i % 2 == 0 and C(238, 236, 226) or C(74, 116, 134), M.Fabric)
    P(fr, "AwningDrop", V(1.06, 0.5, 0.08), at_(-6.85 + i * 1.06, 7.06, -14.24), i % 2 == 0 and C(238, 236, 226) or C(74, 116, 134), M.Fabric) end
  for _, x in { -7.3, 2.1 } do P(fr, "AwningArm", V(0.1, 0.1, 2.5), at_(x, 7.1, -13.05), iron, M.Metal) end
  local t = at_(7.25, FY, -12.75); cyl(fr, "Pot", 1.3, 1.2, t * CF(0, 0.6, 0), C(186, 180, 168), M.Slate); cyl(fr, "PotRim", 1.45, 0.18, t * CF(0, 1.2, 0), C(200, 194, 182), M.Slate)
  for i = 1, 13 do local a = i * 2.4; local d = 0.12 + (i % 4) * 0.15; ball(fr, "Leaf", 0.5 + (i % 3) * 0.12, t * CF(math.cos(a) * d, 1.35 + (i % 5) * 0.17, math.sin(a) * d), C(84 + i % 3 * 10, 128, 74), M.Grass); if i % 2 == 0 then ball(fr, "Bloom", 0.26, t * CF(math.cos(a) * 0.55, 1.65 + (i % 5) * 0.14, math.sin(a) * 0.55), i % 4 == 0 and C(248, 240, 214) or C(240, 208, 110), M.SmoothPlastic) end end
end
-- Clean but not plain (zaiyh on V1, 2026-12-26: "super grainy effect", "focus on the sharpness", "textures looked plain and rounded"):
-- walls, ceiling and cloth are clean paint with modelled board lines; furniture keeps a wood surface; the jar is clear plastic,
-- because Roblox bends and tears whatever is seen through Glass.
local WOOD_VARIANT = "Wood Floor MV"   -- fine board lines, no speckle (beat plain Wood and LIB_Timber side by side)
for _, p in S:GetDescendants() do
  if p:IsA("BasePart") and not p:IsDescendantOf(fr) then
    if p.Name == "WallFront" or p.Name:find("^Wall") or p.Name == "Ceiling" or p.Name == "Back" or p.Name == "Wainscot" or p.Material == M.Fabric then p.Material = M.SmoothPlastic
    elseif p.Material == M.Wood or (p.Material == M.WoodPlanks and p.Name ~= "Floor") then p.Material = M.Wood; p.MaterialVariant = WOOD_VARIANT; p.Color = C(math.min(255, p.Color.R * 255 * 1.4), math.min(255, p.Color.G * 255 * 1.38), math.min(255, p.Color.B * 255 * 1.34)) end   -- the variant draws darker than plain Wood
    if p:IsA("MeshPart") and p.Name == "jarglass" then p.Material = M.SmoothPlastic; p.Transparency = p:IsDescendantOf(act) and 0.84 or 0.68; p.Color = C(168, 206, 214); p.Reflectance = 0.1; p.CastShadow = false end
  end
end
for _, p in fr:GetDescendants() do if p:IsA("BasePart") and p.Material == M.Fabric then p.Material = M.SmoothPlastic end end   -- the awning shows through the window
for _, x in { -1.5, 1.5 } do P(lf, "RugStripe", V(0.12, 0.085, 7.7), at_(0.6 + x, FY + 0.042, -3.4), C(196, 186, 156), M.SmoothPlastic) end   -- a woven pattern drawn, not speckled
for y = 8.35, 11.6, 0.85 do P(jo, "BoardLine", V(15, 0.05, 0.04), at_(0, y, -11.49), C(134, 166, 190), M.SmoothPlastic) end   -- street wall, lifts out with it in s1
for i = 1, 15 do P(wl, "BoardLine", V(0.05, 11.2, 0.03), at_(-7.5 + i, 6, 11.36), C(80, 110, 100), M.SmoothPlastic) end          -- behind the jars
for _, s in { -1, 1 } do for i = 0, 15 do P(sh, "BoardLine", V(0.03, 3.1, 0.05), at_(s * 7.33, FY + 1.6, -11.2 + i * 0.92), C(82, 112, 96), M.SmoothPlastic) end end
local jj = act:GetChildren()[1]; local pp = jj.Glass:FindFirstChild("paper", true)
return "paper " .. tostring(pp and pp.Size) .. " label off by " .. tostring(pp and (pp.Position - jj.Label.Position)) .. " Dunn's: " .. jn .. " jars, " .. #S:GetDescendants() .. " instances; sun direction now " .. tostring(game.Lighting:GetSunDirection())

-- TERN BAY TOWN (Memory Shop set 2, 2026-12-26): the eleven other shops of Shop Street, the homes of Sea Row, High Row and
-- Hill Row, the chapel, street furniture. Run: run_bay.py town. Replaces the layout blocks of the same names.
-- Clean paint with MODELLED board lines, no speckled materials (zaiyh, V1). No red anywhere. Nothing stands in the road.
-- Everything that moves is a Model named Sway_* with its WorldPivot on the hinge; Shots code swings it.
-- @plots
local Lay = root:FindFirstChild("Layout")
local S = reset("Town")
local SP = M.SmoothPlastic
local by = {}; for _, p in PLOTS do by[p.name] = p end
local function drop(name) local o = Lay and Lay:FindFirstChild(name); if o then o:Destroy() end end
local function dim(c, k) return Color3.new(math.clamp(c.R * k, 0, 1), math.clamp(c.G * k, 0, 1), math.clamp(c.B * k, 0, 1)) end
local parts = 0
local function breathe() parts += 1; if parts % 6 == 0 then task.wait() end end
local function sway(name, parent, hinge) local m = G("Sway_" .. name, parent); m:SetAttribute("Hinge", hinge); return m end
local function hang(m) m.WorldPivot = m:GetAttribute("Hinge") end
local glassC, dark, leaf = C(196, 220, 230), C(46, 54, 64), C(88, 132, 76)

-- a window standing ON a wall: c = centre on the wall face, looking out along -Z
local function window(m, c, w, h, trim, shut, box)
  local pane = P(m, "NightPane", V(w, h, 0.1), c * CF(0, 0, -0.06), C(112, 142, 158), SP); pane.Reflectance = 0.12
  for _, x in { -w / 2, w / 2 } do P(m, "WinPost", V(0.26, h + 0.3, 0.34), c * CF(x, 0, -0.12), trim) end
  for _, y in { -h / 2, h / 2 } do P(m, "WinRail", V(w + 0.5, 0.26, 0.4), c * CF(0, y, -0.15), trim) end
  P(m, "WinBarV", V(0.12, h, 0.2), c * CF(0, 0, -0.12), trim); P(m, "WinBarH", V(w, 0.12, 0.2), c * CF(0, h * 0.12, -0.12), trim)
  P(m, "Curtain", V(w * 0.2, h - 0.2, 0.04), c * CF(-w * 0.38, 0, -0.12), C(240, 234, 216)); P(m, "Curtain", V(w * 0.2, h - 0.2, 0.04), c * CF(w * 0.38, 0, -0.12), C(240, 234, 216))
  if shut then for _, s in { -1, 1 } do local k = c * CF(s * (w / 2 + 0.72), 0, -0.1); P(m, "Shutter", V(1.05, h + 0.2, 0.18), k, shut)
    for y = -h / 2 + 0.4, h / 2 - 0.3, 0.5 do P(m, "Slat", V(0.8, 0.1, 0.08), k * CF(0, y, -0.11), dim(shut, 0.84)) end end end
  if box then P(m, "WinBox", V(w + 0.3, 0.5, 0.7), c * CF(0, -h / 2 - 0.4, -0.45), dim(trim, 0.72))
    for i = 0, math.floor(w / 0.42) do local x = -w / 2 + 0.2 + i * 0.42; ball(m, "Leaf", 0.5, c * CF(x, -h / 2 - 0.1, -0.45 - (i % 2) * 0.1), leaf); if i % 2 == 0 then ball(m, "Bloom", 0.24, c * CF(x, -h / 2 + 0.16, -0.62), box) end end end
end
local function boards(m, c, w, y0, y1, step, col, skip)   -- modelled weatherboard lines on a wall face
  for y = y0, y1, step do if not (skip and y > skip[1] and y < skip[2]) then P(m, "BoardLine", V(w, 0.07, 0.07), c * CF(0, y, -0.02), col).CastShadow = false end end
end
local function door(m, c, col, trim, num)                   -- c = foot of the door on the wall face
  P(m, "DoorLeaf", V(2.6, 6.2, 0.2), c * CF(0, 3.1, -0.08), col)
  for _, q in { { -0.6, 1.5 }, { 0.6, 1.5 }, { -0.6, 3.6 }, { 0.6, 3.6 } } do P(m, "DoorPanel", V(0.9, 1.6, 0.1), c * CF(q[1], q[2], -0.18), dim(col, 0.86)) end
  P(m, "DoorLight", V(2.0, 0.9, 0.08), c * CF(0, 5.3, -0.18), glassC)
  for _, x in { -1.48, 1.48 } do P(m, "DoorPost", V(0.36, 6.5, 0.4), c * CF(x, 3.25, -0.12), trim) end
  P(m, "DoorHead", V(3.6, 0.4, 0.6), c * CF(0, 6.6, -0.2), trim); ball(m, "Knob", 0.24, c * CF(0.95, 3.0, -0.26), brass, M.Metal)
  P(m, "Doorstep", V(3.4, 0.35, 1.2), c * CF(0, 0.1, -0.6), stone)
  if num then label(gui(P(m, "Number", V(0.6, 0.6, 0.06), c * CF(2.2, 4.6, -0.06), C(60, 72, 92)), Enum.NormalId.Front, 80), num, 0.5, 0.5, 0.8, 0.8, C(244, 238, 220), F) end
end
local function roof(m, b, w, d, h, col, rise)
  rise = rise or math.clamp(d * 0.42, 4, 7)
  Wd(m, "RoofF", V(w + 1, rise, d / 2 + 0.7), b * CF(0, h + rise / 2, -d / 4 - 0.35), col); Wd(m, "RoofB", V(w + 1, rise, d / 2 + 0.7), b * CF(0, h + rise / 2, d / 4 + 0.35) * A(0, math.pi, 0), col)
  local L = math.sqrt(rise ^ 2 + (d / 2 + 0.7) ^ 2); local th = math.atan2(rise, d / 2 + 0.7)
  for _, s in { 1, -1 } do for k = 1, 5 do                 -- slate courses as thin ridges
    local f = k / 6; local c = b * (s == 1 and CF() or A(0, math.pi, 0)) * CF(0, h + rise * f + 0.03, -(d / 2 + 0.7) * (1 - f)) * A(-th, 0, 0); P(m, "Course", V(w + 1.04, 0.07, 0.16), c, dim(col, 0.82)).CastShadow = false end end
  P(m, "Ridge", V(w + 1.2, 0.35, 0.6), b * CF(0, h + rise, 0), dim(col, 0.8)); P(m, "Fascia", V(w + 1.1, 0.4, 0.2), b * CF(0, h - 0.05, -d / 2 - 0.62), white)
  return rise
end
local function chimney(m, c, col) P(m, "Chimney", V(1.8, 4.5, 1.8), c * CF(0, 1.4, 0), col); P(m, "ChimneyCap", V(2.2, 0.4, 2.2), c * CF(0, 3.7, 0), dim(col, 0.8)); for _, x in { -0.4, 0.4 } do cyl(m, "Pot", 0.55, 0.9, c * CF(x, 4.3, 0), C(196, 150, 112)) end end

---------------------------------------------------------------- shops: o = paint, trim, text, two storeys, door side, awning
local FY = 0.35
local function shop(name, o)
  local p = by[name]; drop(name); local b = plotCF(p); local m = G(name, S); local f, w, d = -p.d / 2, p.w, p.d
  local h = p.h + (o.up and 7 or 0); local s = o.door or 1
  P(m, "Body", V(w, h, d - 1.8), b * CF(0, h / 2, 0.9), o.paint); P(m, "Floor", V(w, 0.4, 2), b * CF(0, FY - 0.2, f + 1), C(150, 112, 78))
  local x0, x1 = -6.9 * s, 2.6 * s; if x0 > x1 then x0, x1 = x1, x0 end
  local d0, d1 = s * 5.2 - 1.45, s * 5.2 + 1.45
  wall(m, "Front", b * CF(0, 0, f + 0.25) * A(0, math.pi, 0), w, h, 0.5, { { -x1, -x0, 1.7, 7.5 }, { -d1, -d0, 0, 6.6 } }, o.paint)
  for _, x in { -w / 2 + 0.25, w / 2 - 0.25 } do P(m, "Cheek", V(0.5, h, 1.8), b * CF(x, h / 2, f + 0.9), o.paint) end
  local wx, ww = (x0 + x1) / 2, x1 - x0
  P(m, "DisplayBack", V(ww + 0.6, 6, 0.1), b * CF(wx, 4.6, f + 1.72), dim(o.paint, 0.62)); P(m, "DisplayShelf", V(ww + 0.4, 0.3, 1.6), b * CF(wx, 1.65, f + 1.0), o.trim)
  local g = P(m, "Glass", V(ww, 5.8, 0.08), b * CF(wx, 4.6, f + 0.12), glassC); g.Transparency = 0.82; g.CastShadow = false; g.Reflectance = 0.08
  for i = 0, 3 do P(m, "Mullion", V(0.22, 5.9, 0.5), b * CF(x0 + ww * i / 3, 4.6, f + 0.1), o.trim) end; for _, y in { 1.7, 6.2, 7.5 } do P(m, "Transom", V(ww + 0.3, 0.22, 0.55), b * CF(wx, y, f + 0.08), o.trim) end
  P(m, "StallRiser", V(ww + 0.2, 1.3, 0.2), b * CF(wx, FY + 0.6, f - 0.08), o.trim); for i = 0, 2 do P(m, "RiserPanel", V(ww / 3 - 0.5, 0.8, 0.1), b * CF(x0 + ww * (i + 0.5) / 3, FY + 0.6, f - 0.2), dim(o.trim, 0.85)) end
  door(m, b * CF(s * 5.2, FY, f + 0.2), o.doorC or o.trim, white, nil)
  sign(m, o.text, V(w - 1.6, 1.7, 0.3), b * CF(0, 8.85, f - 0.16), o.signC, o.ink or C(248, 238, 208)); P(m, "SignCornice", V(w - 1, 0.3, 0.8), b * CF(0, 9.85, f - 0.3), white); P(m, "SignSill", V(w - 1.2, 0.2, 0.5), b * CF(0, 7.95, f - 0.2), white)
  for _, x in { -w / 2 + 0.35, w / 2 - 0.35 } do P(m, "Pilaster", V(0.7, 8, 0.35), b * CF(x, 4, f - 0.12), dim(o.trim, 1.06)) end
  boards(m, b * CF(0, 0, f), w, 10.4, h - 0.3, 0.8, dim(o.paint, 0.88))
  if o.up then for _, x in { -4, 4 } do window(m, b * CF(x, 13.7, f), 3, 4, white, o.trim, o.bloom) end end
  for _, side in { -1, 1 } do window(m, b * CF(side * w / 2, 5, 1.5) * A(0, -side * math.pi / 2, 0), 2.6, 3.4, white) end
  local r = roof(m, b, w, d, h, o.roof or slate); chimney(m, b * CF(-s * 5, h + r - 2.2, 1.5), C(196, 178, 156))
  if o.awn then for i = 0, 8 do local ax = x0 + ww * (i + 0.5) / 9; local col = i % 2 == 0 and white or o.awn; P(m, "Awning", V(ww / 9, 0.1, 2.3), b * CF(ax, 7.5, f - 1.15) * A(rad(-18), 0, 0), col); P(m, "AwningDrop", V(ww / 9, 0.45, 0.08), b * CF(ax, 6.93, f - 2.24), col) end end
  -- the hanging sign on its iron arm: it swings
  local hx = b * CF(-s * 7.4, 10.9, f - 0.1); P(m, "Arm", V(0.14, 0.14, 2.3), hx * CF(0, 0, -1.15), iron); P(m, "ArmBrace", V(0.1, 0.1, 1.5), hx * CF(0, -0.42, -0.55) * A(rad(-38), 0, 0), iron)
  local sw = sway("Sign", m, hx * CF(0, -0.05, -1.45)); local c = hx * CF(0, -1.05, -1.45)
  P(sw, "Board", V(0.16, 1.5, 1.7), c, o.signC); P(sw, "BoardEdge", V(0.12, 1.7, 1.9), c, white)
  for _, sd in { Enum.NormalId.Left, Enum.NormalId.Right } do label(gui(sw.Board, sd, 60), o.short, 0.5, 0.5, 0.88, 0.6, o.ink or C(248, 238, 208)) end
  for _, z in { -0.6, 0.6 } do P(sw, "Link", V(0.06, 0.32, 0.06), hx * CF(0, -0.15, -1.45 + z), iron) end; hang(sw)
  breathe(); return m, b * CF(0, FY, f), wx, ww, s       -- frame at the front line, floor height; +y up, -z = the pavement
end
local function crate(m, c, col) P(m, "Crate", V(1.8, 0.9, 1.3), c * CF(0, 0.45, 0), C(188, 148, 98)); for _, y in { 0.22, 0.68 } do P(m, "CrateSlat", V(1.86, 0.2, 1.36), c * CF(0, y, 0), C(206, 166, 114)) end; if col then for i = 0, 7 do ball(m, "Fruit", 0.44, c * CF(-0.62 + (i % 4) * 0.42, 0.98 + (i % 3) * 0.05, -0.3 + (i // 4) * 0.55), col) end end end
local function barrelP(m, c, col) cyl(m, "Barrel", 1.5, 2, c * CF(0, 1, 0), col); for _, y in { 0.35, 1.0, 1.65 } do cyl(m, "Hoop", 1.58, 0.14, c * CF(0, y, 0), iron, M.Metal) end end
local function sandwich(m, c, lines) for _, s in { -1, 1 } do local k = c * CF(0, 1.35, s * 0.35) * A(rad(s * 13), 0, 0); P(m, "ABoard", V(1.9, 2.7, 0.12), k, C(150, 104, 66)); local q = P(m, "ABoardFace", V(1.6, 2.3, 0.14), k * CF(0, 0, s * 0.02), C(46, 58, 54)); local g = gui(q, s < 0 and Enum.NormalId.Front or Enum.NormalId.Back, 70); for i, t in lines do label(g, t, 0.5, (i - 0.5) / #lines, 0.86, 0.8 / #lines, C(244, 236, 214), Enum.Font.PatrickHand) end end end

do local m, c, wx = shop("W1_Chandler", { paint = C(196, 214, 222), trim = C(52, 84, 108), signC = C(38, 62, 84), text = "HALE'S CHANDLERY", short = "ROPE", up = true, bloom = C(250, 226, 120) })
  for i = 0, 2 do local k = c * CF(wx - 2.6 + i * 2.6, 1.5, 1.0); cyl(m, "RopeCoil", 1.3, 0.35, k * CF(0, 0.18, 0), C(206, 182, 134)); cyl(m, "RopeCoil", 1.1, 0.35, k * CF(0, 0.5, 0), C(192, 166, 118)); cyl(m, "RopeEye", 0.5, 0.75, k * CF(0, 0.36, 0), dark) end
  for i = 0, 1 do local k = c * CF(wx - 1.3 + i * 2.6, 4.7, 0.8); cyl(m, "Lantern", 0.7, 0.9, k, C(250, 222, 150)); cyl(m, "LanternCap", 0.85, 0.2, k * CF(0, 0.55, 0), brass, M.Metal); cyl(m, "LanternBase", 0.85, 0.2, k * CF(0, -0.55, 0), brass, M.Metal) end
  local r = c * CF(-3.4, 0, -1.4); P(m, "Rail", V(4, 0.12, 0.12), r * CF(0, 5.2, 0), iron); for _, x in { -1.9, 1.9 } do P(m, "RailPost", V(0.12, 5.2, 0.12), r * CF(x, 2.6, 0), iron) end
  for i = 0, 2 do local k = sway("Oilskin", m, r * CF(-1.2 + i * 1.2, 5.2, 0)); local q = r * CF(-1.2 + i * 1.2, 3.6, 0); P(k, "Coat", V(0.9, 2.5, 0.4), q, ({ C(86, 120, 112), C(222, 206, 160), C(64, 92, 120) })[i + 1]); P(k, "CoatHood", V(0.6, 0.5, 0.45), q * CF(0, 1.4, 0), ({ C(76, 108, 100), C(208, 192, 146), C(54, 80, 106) })[i + 1]); hang(k) end
  barrelP(m, c * CF(1.2, 0, -1.3), C(164, 122, 80)) end
do local m, c, wx = shop("W2_TeaRoom", { paint = C(244, 236, 216), trim = C(112, 158, 142), signC = C(84, 128, 114), text = "THE KETTLE", short = "TEA", awn = C(140, 184, 166), door = -1 })
  for i = 0, 3 do local k = c * CF(wx - 3 + i * 2, 1.5, 1.0); cyl(m, "CakeStand", 0.3, 0.6, k * CF(0, 0.3, 0), white); cyl(m, "CakePlate", 1.3, 0.1, k * CF(0, 0.62, 0), white); cyl(m, "Cake", 0.95, 0.55, k * CF(0, 0.95, 0), i % 2 == 0 and C(248, 232, 196) or C(140, 94, 62)); cyl(m, "Icing", 1.0, 0.14, k * CF(0, 1.27, 0), C(252, 246, 236)) end
  for _, x in { -1.4, 3.4 } do local k = c * CF(x + 1, 0, -1.6); cyl(m, "TableTop", 1.7, 0.14, k * CF(0, 2.5, 0), white); cyl(m, "TableStem", 0.18, 2.4, k * CF(0, 1.2, 0), iron); cyl(m, "TableFoot", 1.0, 0.12, k * CF(0, 0.06, 0), iron); cyl(m, "Cup", 0.34, 0.3, k * CF(0.3, 2.72, 0), C(172, 204, 226)); ball(m, "Teapot", 0.6, k * CF(-0.3, 2.82, 0), C(172, 204, 226))
    for _, s in { -1.35, 1.35 } do cyl(m, "Seat", 1.0, 0.14, k * CF(s, 1.6, 0), C(140, 184, 166)); P(m, "SeatBack", V(0.1, 1.5, 0.9), k * CF(s * 1.36, 2.4, 0), C(140, 184, 166)); for a = 0, 270, 90 do P(m, "SeatLeg", V(0.1, 1.6, 0.1), k * CF(s, 0.8, 0) * A(0, rad(a + 45), 0) * CF(0.35, 0, 0), iron) end end end
  sandwich(m, c * CF(-7, 0, -1.7), { "HOT SCONES", "for one", "good laugh" }) end
do local m, c, wx = shop("W4_Cobbler", { paint = C(216, 196, 160), trim = C(110, 78, 52), signC = C(84, 60, 42), text = "LAST & SOLE", short = "BOOTS", up = true, bloom = C(244, 240, 226) })
  for i = 0, 4 do local k = c * CF(wx - 3.4 + i * 1.7, 1.5, 0.9); local col = ({ C(84, 56, 38), C(46, 46, 52), C(150, 108, 66) })[i % 3 + 1]; for _, x in { -0.25, 0.25 } do P(m, "Boot", V(0.38, 0.9, 0.45), k * CF(x, 0.6, 0.15), col); P(m, "BootToe", V(0.38, 0.4, 0.95), k * CF(x, 0.25, -0.1), col); P(m, "BootSole", V(0.42, 0.1, 1.0), k * CF(x, 0.05, -0.1), dark) end end
  local k = c * CF(-3.2, 0, -1.3); P(m, "Bench", V(4, 0.2, 1.2), k * CF(0, 1.7, 0), C(170, 124, 82)); for _, x in { -1.7, 1.7 } do P(m, "BenchLeg", V(0.2, 1.7, 1.0), k * CF(x, 0.85, 0), C(130, 92, 60)) end; P(m, "LastPost", V(0.2, 1, 0.2), k * CF(1, 2.3, 0), iron); P(m, "Last", V(0.35, 0.25, 0.9), k * CF(1, 2.85, 0), iron) end
do local m, c, wx = shop("W5_PostOffice", { paint = C(232, 236, 234), trim = C(96, 134, 170), signC = C(66, 100, 138), text = "POST OFFICE", short = "POST", door = -1 })
  for i = 0, 4 do local k = c * CF(wx - 3.2 + i * 1.6, 1.5, 1.0) * A(0, rad(i * 17 - 30), 0); local z = 0.8 + (i % 3) * 0.25; P(m, "Parcel", V(1.2, z, 0.9), k * CF(0, z / 2, 0), C(198, 162, 114)); P(m, "String", V(0.08, z + 0.03, 0.93), k * CF(0, z / 2, 0), white); P(m, "String", V(1.23, z + 0.03, 0.08), k * CF(0, z / 2, 0), white) end
  local k = c * CF(1.2, 0, -1.8); cyl(m, "PostBox", 1.5, 4, k * CF(0, 2, 0), C(120, 168, 206)); cyl(m, "PostBoxCap", 1.8, 0.35, k * CF(0, 4.1, 0), C(96, 142, 180)); cyl(m, "PostBoxBase", 1.7, 0.4, k * CF(0, 0.2, 0), dark); P(m, "Slot", V(0.9, 0.14, 0.1), k * CF(0, 3.3, -0.74), dark); P(m, "SlotPlate", V(0.7, 0.8, 0.08), k * CF(0, 2.4, -0.74), white) end
do local m, c = shop("W6_Barber", { paint = C(186, 216, 196), trim = C(238, 236, 226), signC = C(60, 96, 92), text = "BARBER", short = "TRIM", up = true, bloom = C(240, 208, 150), doorC = C(60, 96, 92) })
  local k = c * CF(2.9, 4.6, -0.7); cyl(m, "Pole", 0.6, 3, k, white); for i = 0, 5 do P(m, "PoleStripe", V(0.64, 0.24, 0.64), k * CF(0, -1.2 + i * 0.48, 0) * A(0, 0, rad(18)), C(66, 108, 160)) end; for _, y in { -1.6, 1.6 } do ball(m, "PoleCap", 0.7, k * CF(0, y, 0), brass, M.Metal) end end
do local m, c, wx, ww = shop("E1_Fishmonger", { paint = C(172, 204, 226), trim = C(238, 236, 226), signC = C(44, 88, 116), text = "FRESH TODAY", short = "FISH", awn = C(92, 148, 178), doorC = C(44, 88, 116) })
  P(m, "Slab", V(ww, 0.4, 1.8), c * CF(wx, 2.5, -1.05) * A(rad(-8), 0, 0), C(232, 236, 238)); P(m, "SlabFront", V(ww, 2.2, 1.4), c * CF(wx, 1.1, -0.95), C(206, 222, 230))
  for i = 0, 11 do local k = c * CF(wx - ww / 2 + 0.7 + (i % 6) * 1.5, 2.85, -0.7 - (i // 6) * 0.75) * A(rad(-8), rad(8), 0); P(m, "Fish", V(1.0, 0.2, 0.36), k, i % 3 == 0 and C(150, 176, 190) or C(196, 206, 210)); Wd(m, "FishTail", V(0.08, 0.36, 0.34), k * CF(0.62, 0, 0) * A(0, rad(90), 0), C(130, 152, 168)) end
  crate(m, c * CF(-6.6, 0, -1.6), C(228, 240, 246)) end
do local m, c, wx = shop("E2_Greengrocer", { paint = C(240, 224, 168), trim = C(86, 126, 84), signC = C(66, 104, 66), text = "GREENGROCER", short = "FRUIT", up = true, bloom = C(250, 240, 220), awn = C(120, 164, 110) })
  for i, q in { { -3.2, 0, C(240, 176, 66) }, { -1.2, 0, C(152, 190, 84) }, { 0.8, 0, C(246, 214, 90) }, { -3.2, 0.9, C(128, 92, 146) }, { -1.2, 0.9, C(238, 222, 176) }, { 0.8, 0.9, C(106, 156, 78) } } do crate(m, c * CF(wx + q[1] + 1.2, q[2], q[2] > 0 and -0.9 or -1.6), q[3]) end end
do local m, c, wx = shop("E3_WoolShop", { paint = C(214, 200, 224), trim = C(238, 236, 226), signC = C(108, 88, 134), text = "PURL", short = "WOOL", door = -1, doorC = C(108, 88, 134) })
  for i = 0, 9 do ball(m, "Wool", 0.85, c * CF(wx - 3.6 + (i % 5) * 1.75, 1.95 + (i // 5) * 0.7, 0.9), ({ C(120, 168, 190), C(240, 214, 140), C(170, 146, 194), C(150, 190, 150), C(244, 236, 222) })[i % 5 + 1]) end
  local k = c * CF(wx + 2.6, 1.5, 0.5); ball(m, "CatBody", 0.95, k * CF(0, 0.42, 0), C(92, 88, 92)); ball(m, "CatHead", 0.55, k * CF(0.5, 0.75, -0.1), C(92, 88, 92)); for _, z in { -0.24, 0.06 } do Wd(m, "CatEar", V(0.1, 0.2, 0.18), k * CF(0.5, 1.06, z), C(80, 76, 80)) end
  local q = c * CF(2.0, 0, -1.4); cyl(m, "Basket", 1.6, 1.0, q * CF(0, 0.5, 0), C(196, 160, 108)); for i = 0, 4 do ball(m, "Wool", 0.7, q * CF(math.cos(i * 1.26) * 0.42, 1.1, math.sin(i * 1.26) * 0.42), ({ C(120, 168, 190), C(240, 214, 140), C(170, 146, 194), C(150, 190, 150), white })[i + 1]) end end
do local m, c, wx = shop("E4_Bookshop", { paint = C(108, 140, 122), trim = C(226, 218, 196), signC = C(62, 88, 76), text = "BOOKS", short = "BOOKS", up = true, bloom = C(244, 230, 160), doorC = C(62, 88, 76) })
  local cols = { C(66, 100, 138), C(196, 158, 80), C(226, 218, 196), C(92, 122, 106), C(130, 100, 146), C(84, 60, 42) }
  for i = 0, 17 do local hh = 1.0 + (i * 7 % 5) * 0.12; P(m, "Book", V(0.32, hh, 0.9), c * CF(wx - 4 + i * 0.46, 1.5 + hh / 2, 0.95), cols[i % 6 + 1]) end
  local k = c * CF(-3, 0, -1.4); P(m, "Trestle", V(5, 0.16, 1.6), k * CF(0, 2.3, 0), C(170, 124, 82)); for _, x in { -2, 2 } do P(m, "TrestleLeg", V(0.16, 2.3, 1.4), k * CF(x, 1.15, 0), C(130, 92, 60)) end; for i = 0, 9 do P(m, "Book", V(0.7, 0.22 + (i % 2) * 0.1, 1.0), k * CF(-2 + (i % 5) * 0.95, 2.5 + (i // 5) * 0.27, 0) * A(0, rad(i * 23 % 30 - 15), 0), cols[(i * 5) % 6 + 1]) end end
do local m, c = shop("E5_Ironmonger", { paint = C(206, 206, 200), trim = C(78, 88, 100), signC = C(56, 64, 76), text = "IRONMONGER", short = "TOOLS", door = -1 })
  for i = 0, 3 do local k = c * CF(1.4 + i * 1.35, 0, -1.3); cyl(m, "Bucket", 1.1, 1.0, k * CF(0, 0.5, 0), C(158, 172, 182), M.Metal); cyl(m, "BucketRim", 1.2, 0.1, k * CF(0, 1.0, 0), C(190, 200, 206), M.Metal) end
  for i = 0, 2 do local k = c * CF(-2.6 + i * 0.7, 0, -0.5) * A(rad(-7), 0, rad(i * 4 - 4)); P(m, "Broom", V(0.13, 5, 0.13), k * CF(0, 2.9, 0), C(196, 158, 104)); P(m, "BroomHead", V(1.0, 0.6, 0.35), k * CF(0, 0.35, 0), C(214, 186, 126)) end end
do local m, c, wx = shop("E6_SweetShop", { paint = C(248, 226, 214), trim = C(126, 172, 190), signC = C(86, 134, 156), text = "SWEETS", short = "SWEETS", up = true, bloom = C(250, 220, 120), awn = C(150, 196, 212) })
  for i = 0, 5 do local k = c * CF(wx - 3.7 + i * 1.5, 1.5, 0.9); local j = cyl(m, "SweetJar", 1.0, 1.4, k * CF(0, 0.7, 0), C(220, 236, 240)); j.Transparency = 0.7; cyl(m, "SweetFill", 0.86, 1.0, k * CF(0, 0.52, 0), ({ C(250, 210, 90), C(140, 200, 170), C(240, 170, 90), C(170, 150, 210), C(250, 240, 224), C(120, 170, 210) })[i + 1]); cyl(m, "SweetLid", 0.8, 0.2, k * CF(0, 1.48, 0), brass, M.Metal) end end

---------------------------------------------------------------- homes: siding, porch, windows, one thing its people left outside
local HP = { white, mint, butter, sky, C(236, 214, 196), C(214, 206, 226), C(226, 228, 214) }
local DOORS = { C(66, 100, 138), C(86, 126, 84), C(110, 78, 52), C(126, 172, 190), C(108, 88, 134), C(60, 96, 92), C(196, 158, 80) }
local function home(p, i, left)
  drop(p.name); local b = plotCF(p); local m = G(p.name, S); local w, d, h, f = p.w, p.d, p.h, -p.d / 2
  local col = HP[(i * 3) % 7 + 1]; local dc = DOORS[(i * 5) % 7 + 1]; local two = i % 3 ~= 1; if two then h += 5 end
  P(m, "Body", V(w, h, d), b * CF(0, h / 2, 0), col); P(m, "Footing", V(w + 0.4, 0.8, d + 0.4), b * CF(0, 0.4, 0), stone)
  for _, e in { { 0, 0, f, 0, w }, { 0, 0, -f, math.pi, w }, { w / 2, 0, 0, -math.pi / 2, d }, { -w / 2, 0, 0, math.pi / 2, d } } do boards(m, b * CF(e[1], 0, e[3]) * A(0, e[4], 0), e[5], 1.5, h - 0.3, 1.0, dim(col, 0.88)) end
  for _, x in { -w / 2, w / 2 } do for _, z in { f, -f } do P(m, "Corner", V(0.5, h, 0.5), b * CF(x, h / 2, z), white) end end
  local s = i % 2 == 0 and 1 or -1; door(m, b * CF(s * 5.6, 0.3, f), dc, white, tostring(i))
  for _, x in { -s * 5.4, s * 0.4 } do window(m, b * CF(x, 4.6, f), 3, 3.6, white, dc, ({ C(250, 226, 120), C(244, 240, 226), C(190, 160, 214) })[i % 3 + 1]) end
  if two then for _, x in { -6, 0, 6 } do window(m, b * CF(x, 12, f), 2.6, 3.2, white, dc) end; for _, x in { -5, 5 } do window(m, b * CF(x, 12, -f) * A(0, math.pi, 0), 2.6, 3.2, white) end end
  for _, x in { -5, 5 } do window(m, b * CF(x, 4.8, -f) * A(0, math.pi, 0), 2.8, 3.2, white) end
  for _, x in { -1, 1 } do window(m, b * CF(x * w / 2, 4.8, 0) * A(0, -x * math.pi / 2, 0), 2.6, 3.2, white) end
  local pc = b * CF(s * 5.6, 7.3, f - 1.5); P(m, "PorchRoof", V(5, 0.25, 3), pc * A(rad(-10), 0, 0), slate); for _, x in { -2.2, 2.2 } do P(m, "PorchPost", V(0.28, 7, 0.28), pc * CF(x, -3.6, -1.2), white) end
  local r = roof(m, b, w, d, h, i % 4 == 0 and C(112, 104, 98) or slate); chimney(m, b * CF(-s * 6, h + r - 2, 1), C(196, 178, 156))
  local y = b * CF(-s * 3, 0, f - 2.4)
  if left == 1 then barrelP(m, y, C(150, 118, 84)) elseif left == 2 then crate(m, y, C(120, 160, 176)); crate(m, y * CF(0.4, 0.9, 0))
  elseif left == 3 then P(m, "Bench", V(4.4, 0.2, 1.2), y * CF(0, 1.7, 0), C(170, 124, 82)); P(m, "BenchBack", V(4.4, 1.0, 0.15), y * CF(0, 2.6, 0.6), C(170, 124, 82)); for _, x in { -1.9, 1.9 } do P(m, "BenchLeg", V(0.2, 1.7, 1), y * CF(x, 0.85, 0), C(130, 92, 60)) end
  elseif left == 4 then for k = 0, 2 do P(m, "CrabPot", V(1.8, 1.1, 1.3), y * CF(k == 2 and 0.9 or k * 1.9, k == 2 and 1.7 or 0.56, 0), C(150, 126, 92)); P(m, "PotNet", V(1.5, 0.8, 1.34), y * CF(k == 2 and 0.9 or k * 1.9, k == 2 and 1.7 or 0.56, 0), C(74, 108, 110)) end end
  breathe()
end
local n = 0
for _, p in PLOTS do if p.kind == "home" then n += 1; home(p, n, n % 5) end end
do -- chapel and tower
  drop("Chapel"); drop("ChapelTower"); local p = by.Chapel; local b = plotCF(p); local m = G("Chapel", S); P(m, "Body", V(p.w, p.h, p.d), b * CF(0, p.h / 2, 0), C(214, 208, 194)); roof(m, b * A(0, math.pi / 2, 0), p.d, p.w, p.h, slate, 9)
  for _, s in { -1, 1 } do for z = -10, 10, 5 do window(m, b * CF(s * p.w / 2, 7, z) * A(0, -s * math.pi / 2, 0), 1.8, 6, white); P(m, "Buttress", V(1.2, 12, 1), b * CF(s * (p.w / 2 + 0.5), 6, z + 2.5), stone) end end
  local q = by.ChapelTower; b = plotCF(q); P(m, "Tower", V(8, 30, 8), b * CF(0, 15, 0), C(206, 200, 186)); door(m, b * CF(0, 0.2, -4), C(84, 60, 42), stone); for _, y in { 9, 18, 24, 30 } do P(m, "Band", V(8.6, 0.5, 8.6), b * CF(0, y, 0), stone) end
  for a = 0, 3 do local k = b * A(0, a * math.pi / 2, 0) * CF(0, 26.5, -4.02); P(m, "Louvre", V(3, 4, 0.1), k, dark); for y = -1.5, 1.5, 0.6 do P(m, "LouvreSlat", V(3, 0.14, 0.3), k * CF(0, y, -0.1) * A(rad(25), 0, 0), stone) end end
  for i = 0, 6 do local z = 8 - i * 1.15; P(m, "Spire", V(z, 1.7, z), b * CF(0, 31 + i * 1.6, 0), dim(slate, 1 - (i % 2) * 0.08)) end; P(m, "Vane", V(0.2, 3, 0.2), b * CF(0, 43.5, 0), brass); P(m, "VaneArm", V(2.2, 0.2, 0.2), b * CF(0, 44, 0), brass)
end
---------------------------------------------------------------- the street: kerbs, setts, lamps on the pavement, bunting, tubs
local st = G("Street", S)
for _, e in { -1, 1 } do for z = 90, 196, 6 do local y = gy(e * 9.5, z); P(st, "Kerb", V(0.5, 0.55, 5.94), CF(W(e * 8, z, y + 0.14)), z % 12 == 0 and C(202, 197, 186) or C(190, 185, 174)); P(st, "SlabLine", V(3, 0.04, 0.06), CF(W(e * 9.5, z, y + 0.37)), C(150, 145, 134)) end end
for _, q in { { -8.7, 107 }, { 8.7, 125 }, { -8.7, 143 }, { 8.7, 161 }, { -8.7, 179 }, { 8.7, 89 }, { -9, 60 }, { 9, 48 }, { -9, 36 } } do
  local y = gy(q[1], q[2]); local c = CF(W(q[1], q[2], y + (q[2] > 66 and 0.35 or 0))); cyl(st, "LampFoot", 0.9, 0.7, c * CF(0, 0.35, 0), dark); cyl(st, "LampPost", 0.3, 9, c * CF(0, 4.5, 0), dark); cyl(st, "LampCollar", 0.6, 0.3, c * CF(0, 8.9, 0), dark)
  local g = P(st, "LampGlass", V(0.9, 1.2, 0.9), c * CF(0, 9.7, 0), C(250, 236, 200)); g.Transparency = 0.1; P(st, "LampCap", V(1.3, 0.25, 1.3), c * CF(0, 10.4, 0), dark); ball(st, "LampFinial", 0.35, c * CF(0, 10.7, 0), dark)
end
for k, z in { 98, 125, 152, 179 } do                             -- bunting across the street: each flag swings
  local a, b2 = W(-11, z, gy(-11, z) + 12.6), W(11, z, gy(11, z) + 12.6)
  local last; for i = 0, 16 do local u = i / 16; local p = a:Lerp(b2, u) - V(0, 2.6 * (1 - (2 * u - 1) ^ 2), 0)
    if last then P(st, "Line", V(0.06, 0.06, (p - last).Magnitude), CFrame.lookAt((p + last) / 2, p), white).CastShadow = false end; last = p
    if i > 0 and i < 16 then local f = sway("Flag", st, CF(p)); local col = ({ C(240, 214, 120), C(120, 168, 200), white, C(140, 184, 150) })[(i + k) % 4 + 1]; for r = 0, 2 do P(f, "Cloth", V(0.9 - r * 0.3, 0.34, 0.04), CF(p - V(0, 0.2 + r * 0.32, 0)), col) end; hang(f) end end
end
-- washing on the bank beside the road down (the ride whips past it): posts, line, cloths that swing
local ws = G("Washing", S)
for k, q in { { -15, 58 }, { 15, 52 }, { -15, 44 }, { 15, 36 } } do
  local s = math.sign(q[1]); local x0, x1 = q[1], q[1] + s * 15; local y = math.max((gy(x0, q[2])), (gy(x1, q[2])))
  for _, x in { x0, x1 } do cyl(ws, "Post", 0.3, 7, CF(W(x, q[2], gy(x, q[2]) + 3.5)), white); P(ws, "PostArm", V(0.2, 0.2, 1.6), CF(W(x, q[2], gy(x, q[2]) + 6.8)), white) end
  P(ws, "Line", V(15, 0.06, 0.06), CF(W((x0 + x1) / 2, q[2], y + 6.6)), white)
  for i = 0, 4 do local c = CF(W(x0 + s * (1.8 + i * 2.8), q[2], y + 6.6)); local m = sway("Cloth", ws, c); local wdt, ln = ({ 2.2, 1.5, 2.4, 1.2, 2.0 })[i + 1], ({ 3.0, 2.2, 2.6, 1.8, 3.2 })[i + 1]
    P(m, "Cloth", V(wdt, ln, 0.06), c * CF(0, -ln / 2, 0), ({ white, C(172, 204, 226), C(240, 224, 168), C(186, 216, 196), C(238, 236, 226) })[(i + k) % 5 + 1]); for _, x in { -wdt / 2 + 0.15, wdt / 2 - 0.15 } do P(m, "Peg", V(0.1, 0.3, 0.12), c * CF(x, 0.03, 0), C(206, 166, 114)) end; hang(m) end
end
return ("Tern Bay town: 11 shops, %d homes, %d instances"):format(n, #S:GetDescendants())

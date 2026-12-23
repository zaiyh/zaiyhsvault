-- One More Second (2026-12-22): Eli's house as ONE building: front entry + kitchen strip, photo hall, storage room.
-- Compass used here: +X east, +Z north. Floor top y 0, ceilings 10.5.
-- ENTRY x -10..10, z 0..16. Front door in the south wall (x 0). Kitchen arch (6 wide) in the north wall, stove straight
--   behind it (kitchen z 16..28). Hall mouth in the west wall (z 4.3..10.7). Stairs along the north wall, east end.
--   Living room (TV glow) through a half-open door in the east wall. Outside the door: porch, path, the dusk street.
-- HALL x -42..-10, z 4..11. Photo wall is the NORTH wall: TWO (x -15), FIVE (-18.6), SEVEN (-22), then six small frames.
--   Console + lamp opposite. Two closed doors on the south side. Bedroom door at the west end (x -42).
-- STORAGE ROOM: built in its own frame R (room east = world north; the room's south wall with the door is the hall's
--   west end). Room-local: x -9..9, z 0..20; door at x 0; box bed x 4..9, z 5..14.5 against the east wall; black window
--   in the north wall; closet west. Each wall is its own Model (StoreWallN/E/S/W) so the lens side can come out.
-- Everything in this house counts TWO people, never three. No boy in any photo, no gap between frames.
-- Rigged, by name: FrontDoor, BedroomDoor (hinge pivots), CeilingFan (Blades), Pendulum, Steam anchors, TVGlow, Cat spot,
-- Photo_TWO/FIVE/SEVEN (Picture part with a SurfaceGui ImageLabel "Img"), HallLight, Bulb (cord pivot), BabyMobile, TopBox.
local O = Vector3.new(50000, 0, 0)
local old = workspace:FindFirstChild("SetHouseOMS"); if old then old:Destroy() end
assert(#workspace:GetPartBoundsInBox(CFrame.new(O), Vector3.new(600, 300, 600)) == 0, "spot not empty")
local root = Instance.new("Model"); root.Name = "SetHouseOMS"; root.Parent = workspace
-- @helpers
local CREAM, SAGE, CEILC, TRIM = C(236, 220, 190), C(150, 168, 140), C(232, 226, 214), C(240, 234, 220)
local WOOD, DWOOD, STEEL, DARK, BRASS = C(170, 124, 82), C(92, 62, 46), C(170, 174, 180), C(34, 34, 40), C(200, 164, 90)
local W0 = CF(O)
local function Bf(F, parent, name, sx, sy, sz, x, y, z, col, mat) return P(parent, name, V(sx, sy, sz), F * CF(x, y, z), col, mat) end
local function B(parent, name, sx, sy, sz, x, y, z, col, mat) return Bf(W0, parent, name, sx, sy, sz, x, y, z, col, mat) end
local function txt(part, face, s, col, font, ppu) local g = gui(part, face, ppu or 50); return label(g, s, 0.5, 0.5, 0.94, 0.86, col, font or Enum.Font.GothamBlack) end
local function wallZ(parent, name, F, x, z0, z1, h, holes, col, mat)   -- a wall along Z at x; holes in z, y
  local c = (z0 + z1) / 2; local hs = {}; for _, o in holes or {} do table.insert(hs, { o[1] - c, o[2] - c, o[3], o[4] }) end
  wall(parent, name, F * CF(x, 0, c) * CFrame.Angles(0, rad(-90), 0), z1 - z0, h, 0.6, hs, col, mat or M.Plaster)
end
local function wallX(parent, name, F, z, x0, x1, h, holes, col, mat)   -- a wall along X at z; holes in x, y
  local c = (x0 + x1) / 2; local hs = {}; for _, o in holes or {} do table.insert(hs, { o[1] - c, o[2] - c, o[3], o[4] }) end
  wall(parent, name, F * CF(c, 0, z), x1 - x0, h, 0.6, hs, col, mat or M.Plaster)
end
local function doorLeaf(name, parent, hinge, w, h, col, outside)   -- hinge CFrame at floor; leaf runs along hinge +X
  local d = G(name, parent); local cf = hinge * CF(w / 2, h / 2, 0)
  P(d, "Slab", V(w, h, 0.36), cf, col)
  for _, yy in { h * 0.24, -h * 0.22 } do for _, s in { -1, 1 } do P(d, "Panel", V(w - 1.1, h * 0.36, 0.06), cf * CF(0, yy, s * 0.19), (s < 0 and outside or col):Lerp(C(0, 0, 0), 0.14)) end end
  if outside then P(d, "OutsideFace", V(w, h, 0.05), cf * CF(0, 0, -0.17), outside) end   -- leaf -Z is outdoors
  for _, s in { -1, 1 } do ball(d, "Knob", 0.42, cf * CF(w / 2 - 0.55, -0.3, s * 0.36), BRASS, M.Metal); P(d, "Rose", V(0.5, 0.5, 0.06), cf * CF(w / 2 - 0.55, -0.3, s * 0.2), BRASS, M.Metal) end
  d.WorldPivot = hinge; return d, cf
end
local function lampOn(parent, cf, col, shadeCol, b, r)   -- small table lamp, lit
  local l = G("Lamp", parent); cyl(l, "Base", 0.9, 0.16, cf * CF(0, 0.08, 0), BRASS, M.Metal); cyl(l, "Stem", 0.16, 1.3, cf * CF(0, 0.8, 0), BRASS, M.Metal)
  local sh = cyl(l, "Shade", 1.5, 1.1, cf * CF(0, 1.9, 0), shadeCol or C(244, 220, 170), M.Fabric); sh.CastShadow = false
  local g = cyl(l, "Glow", 0.9, 0.9, cf * CF(0, 1.9, 0), col or C(255, 214, 150), M.Neon); g.CastShadow = false; g.Transparency = 0.2
  if b ~= 0 then light(g, col or C(255, 200, 130), b or 1, r or 14, true) end; return l
end
local function frameOnWall(parent, name, cf, w, h, picCol, plate)   -- cf: wall face, +Z out of the wall
  local f = G(name, parent)
  P(f, "Frame", V(w, h, 0.24), cf * CF(0, 0, 0.12), DWOOD); P(f, "FrameBevel", V(w - 0.3, h - 0.3, 0.3), cf * CF(0, 0, 0.12), C(120, 84, 60))
  P(f, "Mat", V(w - 0.6, h - 0.6, 0.32), cf * CF(0, 0, 0.12), C(240, 232, 214))
  local pic = P(f, "Picture", V(w - 1.1, h - 1.1, 0.34), cf * CF(0, 0, 0.12), picCol or C(170, 160, 140)); pic.CastShadow = false
  local g = gui(pic, Enum.NormalId.Back, 80); g.LightInfluence = 1; local im = Instance.new("ImageLabel"); im.Name = "Img"; im.Size = UDim2.fromScale(1, 1); im.BackgroundTransparency = 1; im.ScaleType = Enum.ScaleType.Crop; im.Parent = g
  local gl = P(f, "Glass", V(w - 0.6, h - 0.6, 0.04), cf * CF(0, 0, 0.31), C(200, 214, 224), M.SmoothPlastic); gl.Transparency = 0.9; gl.Reflectance = 0.1; gl.CastShadow = false   -- NOT Glass: the Glass material hides the SurfaceGui picture behind it
  if plate then local pl = P(f, "Plate", V(1.3, 0.34, 0.08), cf * CF(0, -h / 2 - 0.36, 0.05), BRASS, M.Metal); txt(pl, Enum.NormalId.Back, plate, C(40, 30, 20), Enum.Font.GothamBold, 90) end
  return f
end

-- ============================== ENTRY ==============================
local en = G("Entry")
for x = -10, 8, 2.4 do B(en, "Plank", 2.36, 0.4, 16, math.min(x + 1.2, 8.8), -0.2, 8, C(168, 122, 80):Lerp(C(146, 104, 68), (math.floor(x) % 3) / 3), M.WoodPlanks) end
B(en, "Ceiling", 20, 0.5, 16, 0, 10.75, 8, CEILC, M.Plaster)
wallX(en, "SouthWall", W0, -0.3, -10, 10, 10.5, { { -2.3, 2.3, 0, 8.2 }, { 5, 8.4, 3.6, 7.8 } }, CREAM)
wallX(en, "NorthWall", W0, 16.3, -10, 10, 10.5, { { -3, 3, 0, 8.4 } }, CREAM)
wallZ(en, "WestWall", W0, -10.3, 0, 16, 10.5, { { 4.3, 10.7, 0, 8.8 } }, CREAM)
wallZ(en, "EastWall", W0, 10.3, 0, 16, 10.5, { { 8, 11.6, 0, 8 } }, CREAM)
for _, s in { { -10, -2.3 }, { 2.3, 10 } } do B(en, "PanelS", s[2] - s[1], 3.4, 0.1, (s[1] + s[2]) / 2, 1.7, 0.04, SAGE, M.Plaster); B(en, "RailS", s[2] - s[1], 0.24, 0.2, (s[1] + s[2]) / 2, 3.5, 0.1, TRIM) end
for _, s in { { -10, -3 }, { 3, 4 } } do B(en, "PanelN", s[2] - s[1], 3.4, 0.1, (s[1] + s[2]) / 2, 1.7, 15.96, SAGE, M.Plaster); B(en, "RailN", s[2] - s[1], 0.24, 0.2, (s[1] + s[2]) / 2, 3.5, 15.9, TRIM) end
for _, s in { { 0, 4.3 }, { 10.7, 16 } } do B(en, "PanelW", 0.1, 3.4, s[2] - s[1], -9.96, 1.7, (s[1] + s[2]) / 2, SAGE, M.Plaster); B(en, "RailW", 0.2, 0.24, s[2] - s[1], -9.9, 3.5, (s[1] + s[2]) / 2, TRIM) end
B(en, "PanelE", 0.1, 3.4, 8, 9.96, 1.7, 4, SAGE, M.Plaster); B(en, "RailE", 0.2, 0.24, 8, 9.9, 3.5, 4, TRIM)
-- arch trim (kitchen), hall mouth trim, the height chart on the arch (ONE name)
for _, s in { -1, 1 } do B(en, "ArchPost", 0.5, 8.4, 0.9, s * 3.25, 4.2, 16.3, TRIM) end; B(en, "ArchHead", 7, 0.6, 0.9, 0, 8.7, 16.3, TRIM)
for _, zz in { 4.05, 10.95 } do B(en, "HallPost", 0.9, 8.8, 0.5, -10.3, 4.4, zz, TRIM) end; B(en, "HallHead", 0.9, 0.6, 7.4, -10.3, 9.1, 7.5, TRIM)
do local hc = B(en, "HeightChart", 0.42, 5.4, 0.06, 3.25, 3.5, 15.82, C(250, 244, 226)); local g = gui(hc, Enum.NormalId.Front, 90)
  label(g, "MIA", 0.5, 0.05, 0.9, 0.07, C(200, 70, 110), Enum.Font.PatrickHand)
  for k, age in { 2, 3, 4, 5, 6, 7 } do local y = 0.92 - k * 0.12; frame(g, 0.35, y, 0.6, 0.006, C(60, 60, 70)); label(g, tostring(age), 0.8, y, 0.3, 0.05, C(60, 60, 70), Enum.Font.PatrickHand) end end
-- front door (red outside), letter slot, doormat HOME, the porch and street outside
do
  local d, cf = doorLeaf("FrontDoor", en, W0 * CF(-2.2, 0, -0.3), 4.4, 8.1, C(232, 224, 206), C(170, 40, 46))
  for _, s in { -1, 1 } do P(d, "LetterSlot", V(1.3, 0.24, 0.06), cf * CF(0, -0.9, s * 0.22), BRASS, M.Metal) end
  B(en, "DoorHead", 5.2, 0.5, 0.9, 0, 8.45, -0.3, TRIM); for _, s in { -1, 1 } do B(en, "DoorPost", 0.4, 8.2, 0.9, s * 2.45, 4.1, -0.3, TRIM) end
  local mat = B(en, "Doormat", 3.6, 0.1, 2, 0, 0.05, 1.5, C(150, 104, 66), M.Fabric); local t = txt(mat, Enum.NormalId.Top, "HOME", C(70, 44, 30), Enum.Font.GothamBlack, 40); t.Rotation = 180
  root:SetAttribute("EliMat", (W0 * CF(0, 0, 1.5)).Position); root:SetAttribute("DoorOutside", (W0 * CF(0, 0, -3)).Position)
  local out = G("Outside", root)
  B(out, "Porch", 10, 1.2, 6, 0, -0.8, -3.3, C(150, 140, 128), M.WoodPlanks); for k = 1, 3 do B(out, "Step", 5, 0.4, 1.1, 0, -0.6 - k * 0.4, -6.3 - k, C(128, 120, 114), M.Concrete) end
  for _, s in { -1, 1 } do B(out, "Post", 0.6, 9, 0.6, s * 4.6, 4.3, -5.9, TRIM) end; B(out, "PorchRoof", 11, 0.4, 7, 0, 9, -3.4, C(62, 60, 70), M.Slate)
  B(out, "Ground", 300, 1, 160, 0, -2.3, -84, C(80, 112, 60), M.Grass); B(out, "Path", 4, 0.1, 10, 0, -1.75, -14, C(150, 140, 130), M.Concrete)
  B(out, "Pavement", 200, 0.3, 6, 0, -1.65, -22, C(160, 152, 144), M.Concrete); B(out, "Road", 200, 0.2, 24, 0, -1.75, -37, C(52, 52, 58), M.Concrete)
  for _, s in { -1, 1 } do for px = 2.6, 40, 0.8 do B(out, "Picket", 0.42, 3, 0.14, s * px, -0.3, -18.6, TRIM) end end
  for k = -2, 2 do   -- porch lights across the road
    local x = k * 34; B(out, "FarHouse", 26, 20, 18, x, 8.2, -64, C(150, 84, 66):Lerp(C(120, 96, 110), (k + 2) * 0.15), M.Brick)
    for _, s in { -1, 1 } do Wd(out, "FarRoof", V(28, 8, 10), W0 * CF(x, 22.2, -64 + s * 5) * CFrame.Angles(0, s > 0 and math.pi or 0, 0), C(62, 60, 70), M.Slate) end
    litPane(out, V(4, 4.4, 0.3), W0 * CF(x - 6, 5, -54.9), C(160, 96, 44)); if k % 2 == 0 then litPane(out, V(3, 4, 0.3), W0 * CF(x + 6, 14, -54.9), C(160, 96, 44)) end
    local pl = B(out, "FarPorchLight", 0.7, 0.9, 0.7, x + 3, 6.5, -54.6, C(255, 196, 120), M.Neon); light(pl, C(255, 190, 120), 1, 14)
  end
  for _, x in { -30, 26 } do cyl(out, "LampPole", 0.5, 16, W0 * CF(x, 6.2, -20), DARK, M.Metal); local gl = B(out, "LampGlow", 1, 0.3, 1.8, x, 14, -21.5, C(255, 206, 140), M.Neon); light(gl, C(255, 196, 130), 1.4, 30, true) end
  for _, x in { -14, 12 } do cyl(out, "Trunk", 1.4, 10, W0 * CF(x, 3.2, -20.6), C(74, 56, 46), M.Wood); for j = 1, 6 do ball(out, "Leaves", 7, W0 * CF(x + math.cos(j) * 3, 11 + j % 3, -20.6 + math.sin(j) * 3), ({ C(214, 92, 40), C(232, 150, 44), C(196, 60, 44) })[j % 3 + 1], M.Grass) end end
  local dusk = light(B(out, "DuskSpill", 0.4, 0.4, 0.4, 0, 6, -3, C(140, 130, 190)), C(150, 140, 210), 1.2, 16); dusk.Parent.Transparency = 1; dusk.Name = "DuskSpill"
end
-- south window (street), curtains
do local g = B(en, "WindowGlass", 3.4, 4.2, 0.1, 6.7, 5.7, -0.3, C(120, 130, 180), M.Glass); g.Transparency = 0.6; B(en, "Sill", 4, 0.3, 1, 6.7, 3.5, 0.1, TRIM); B(en, "WinHead", 4, 0.4, 0.9, 6.7, 8, -0.2, TRIM)
  for _, s in { -1, 1 } do B(en, "Curtain", 0.9, 4.8, 0.2, 6.7 + s * 1.7, 5.9, 0.25, C(170, 76, 60), M.Fabric) end; B(en, "CurtainRail", 4.6, 0.14, 0.14, 6.7, 8.4, 0.3, BRASS, M.Metal) end
-- east wall: hooks (5), coats (3), MIA hook label, umbrella, shoe bench with TWO sizes of shoes, school calendar, Mia's drawing
do
  B(en, "HookRail", 0.2, 0.5, 7, 9.9, 6.2, 4, DWOOD, M.Wood)
  for k = 0, 4 do B(en, "Hook", 0.5, 0.14, 0.14, 9.6, 6.1, 1.2 + k * 1.4, BRASS, M.Metal) end
  local coats = G("Coats", en)
  for k, c in { { 0, C(150, 84, 60), 3.6 }, { 1, C(214, 190, 60), 2.4 }, { 3, C(70, 90, 120), 3.6 } } do local co = B(coats, "Coat", 0.7, c[3], 1.5, 9.45, 6 - c[3] / 2, 1.2 + c[1] * 1.4, c[2], M.Fabric); co:SetAttribute("Hook", (W0 * CF(9.6, 6.1, 1.2 + c[1] * 1.4)).Position) end
  local lb = B(en, "MiaLabel", 0.05, 0.4, 1, 9.86, 6.75, 2.6, C(250, 244, 226)); txt(lb, Enum.NormalId.Left, "MIA", C(200, 70, 110), Enum.Font.PatrickHand, 90)
  B(en, "BagHookBag", 0.7, 1.5, 1.3, 9.4, 5, 5.4, C(40, 150, 150), M.Fabric)
  local bench = G("ShoeBench", en); B(bench, "Seat", 1.8, 0.24, 6, 9, 1.7, 4, WOOD, M.Wood); B(bench, "Shelf", 1.7, 0.16, 5.8, 9, 0.5, 4, WOOD, M.Wood); for _, o in { -2.8, 2.8 } do B(bench, "End", 1.8, 1.7, 0.2, 9, 0.85, 4 + o, WOOD, M.Wood) end
  for k, s in { { 2, 1.5, C(120, 70, 60) }, { 2.8, 1.5, C(120, 70, 60) }, { 4.4, 1, C(214, 60, 60) }, { 5, 1, C(214, 60, 60) }, { 6, 1.4, C(60, 60, 70) }, { 6.7, 1.4, C(60, 60, 70) } } do
    B(bench, "Shoe", s[2], 0.4, 0.55, 9, 0.8, s[1], s[3], M.Leather); B(bench, "ShoeHeel", s[2] * 0.45, 0.7, 0.55, 9.3, 0.95, s[1], s[3], M.Leather) end
  cyl(en, "UmbrellaStand", 1.2, 2.2, W0 * CF(9, 1.1, 0.9), C(70, 96, 110), M.Metal); cyl(en, "Umbrella", 0.3, 3.4, W0 * CF(9, 2.4, 0.9) * CFrame.Angles(0, 0, rad(8)), C(170, 50, 60), M.Fabric)
  local cal = B(en, "Calendar", 0.06, 2.2, 1.8, 9.92, 6.3, 13.6, C(250, 246, 236)); local g = gui(cal, Enum.NormalId.Left, 60); label(g, "OCTOBER", 0.5, 0.12, 0.9, 0.16, C(200, 60, 50), Enum.Font.GothamBlack)
  for r = 0, 4 do for c = 0, 6 do frame(g, 0.11 + c * 0.13, 0.32 + r * 0.14, 0.1, 0.1, (r == 0 and c == 1) and C(255, 200, 80) or C(226, 226, 220)) end end
  local dw = B(en, "MiaDrawing", 0.05, 1.6, 2, 9.93, 5.2, 13.6, C(250, 250, 244)); local dg = gui(dw, Enum.NormalId.Left, 60)
  frame(dg, 0.5, 0.2, 0.3, 0.3, C(250, 200, 60), 0.5); frame(dg, 0.3, 0.62, 0.12, 0.4, C(200, 70, 110), 0.2); frame(dg, 0.62, 0.68, 0.09, 0.28, C(240, 190, 70), 0.2); frame(dg, 0.5, 0.92, 0.9, 0.08, C(110, 170, 90))
end
-- west side: console table, key bowl, lamp, mirror, post; pendulum clock; plant; rug; toy pony
do
  local cs = G("Console", en); B(cs, "Top", 1.6, 0.2, 4.4, -9, 3.1, 13.4, DWOOD, M.Wood); for _, o in { -2, 2 } do B(cs, "Leg", 0.24, 3, 0.24, -8.5, 1.5, 13.4 + o, DWOOD, M.Wood); B(cs, "Leg", 0.24, 3, 0.24, -9.5, 1.5, 13.4 + o, DWOOD, M.Wood) end
  B(cs, "Drawer", 0.1, 0.7, 3.6, -8.2, 2.6, 13.4, C(110, 76, 56), M.Wood); ball(cs, "DrawerKnob", 0.2, W0 * CF(-8.1, 2.6, 13.4), BRASS, M.Metal)
  lampOn(cs, W0 * CF(-9, 3.2, 14.6), C(255, 210, 150), C(244, 214, 160), 1.5, 18)
  local bowl = cyl(cs, "KeyBowl", 1, 0.3, W0 * CF(-8.9, 3.35, 12.6), C(70, 130, 150), M.Glass); for k = 0, 1 do B(cs, "Key", 0.5, 0.04, 0.16, -8.9 + k * 0.1, 3.55, 12.6 + k * 0.2, BRASS, M.Metal) end
  for k = 0, 2 do local l = B(cs, "Post", 0.9, 0.03, 1.5, -9, 3.22 + k * 0.03, 11.7, C(244, 240, 228)); l.CFrame *= CFrame.Angles(0, k * 0.25, 0) end
  local mr = B(en, "Mirror", 0.08, 3, 2.2, -9.9, 6.4, 13.4, C(190, 210, 220), M.Glass); mr.Reflectance = 0.45; B(en, "MirrorFrame", 0.1, 3.4, 2.6, -9.95, 6.4, 13.4, BRASS, M.Metal)
  local pc = G("PendulumClock", en); local c0 = W0 * CF(-9.75, 6.2, 2.2)
  P(pc, "Case", V(0.5, 4.2, 1.5), c0, DWOOD, M.Wood); cyl(pc, "Face", 1.2, 0.54, c0 * CF(0, 1.2, 0) * CFrame.Angles(0, 0, rad(90)), C(244, 236, 214)); P(pc, "HandH", V(0.04, 0.34, 0.07), c0 * CF(0.29, 1.3, 0.08) * CFrame.Angles(rad(35), 0, 0), DARK); P(pc, "HandM", V(0.04, 0.5, 0.05), c0 * CF(0.29, 1.4, -0.06) * CFrame.Angles(rad(-20), 0, 0), DARK)
  local pd = G("Pendulum", pc); P(pd, "Rod", V(0.05, 1.5, 0.06), c0 * CF(0.28, -0.6, 0), BRASS, M.Metal); cyl(pd, "Bob", 0.5, 0.08, c0 * CF(0.28, -1.4, 0) * CFrame.Angles(0, 0, rad(90)), BRASS, M.Metal); pd.WorldPivot = c0 * CF(0.28, 0.2, 0)
  local pl = G("Plant", en); cyl(pl, "Pot", 1.6, 1.6, W0 * CF(-8.8, 0.8, 1), C(170, 96, 70), M.Slate); for k = 0, 8 do P(pl, "Leaf", V(0.16, 2.8, 0.9), W0 * CF(-8.8, 1.7, 1) * CFrame.Angles(0, k * 0.7, 0) * CFrame.Angles(rad(30 + (k % 3) * 9), 0, 0) * CF(0, 1.4, 0), C(60, 116, 66):Lerp(C(110, 150, 70), (k % 3) / 3), M.Grass) end
  B(en, "Rug", 8, 0.08, 5.4, -1, 0.04, 8, C(150, 60, 56), M.Fabric); B(en, "RugInner", 6.8, 0.09, 4.2, -1, 0.04, 8, C(214, 170, 110), M.Fabric)
  local pony = G("ToyPony", en); local pcf = W0 * CF(-4.4, 0, 5.2) * CFrame.Angles(0, 0.7, 0)
  P(pony, "Body", V(1, 0.6, 0.5), pcf * CF(0, 0.8, 0), C(240, 170, 200)); P(pony, "Neck", V(0.36, 0.7, 0.4), pcf * CF(0.45, 1.25, 0) * CFrame.Angles(0, 0, rad(-25)), C(240, 170, 200)); P(pony, "Head", V(0.6, 0.36, 0.4), pcf * CF(0.75, 1.55, 0), C(240, 170, 200))
  for _, o in { { -0.35, -0.15 }, { -0.35, 0.15 }, { 0.35, -0.15 }, { 0.35, 0.15 } } do P(pony, "Leg", V(0.16, 0.56, 0.14), pcf * CF(o[1], 0.28, o[2]), C(240, 170, 200)) end
  P(pony, "Mane", V(0.14, 0.7, 0.12), pcf * CF(0.32, 1.35, 0) * CFrame.Angles(0, 0, rad(-25)), C(120, 200, 220)); P(pony, "Tail", V(0.14, 0.6, 0.12), pcf * CF(-0.58, 0.75, 0) * CFrame.Angles(0, 0, rad(25)), C(120, 200, 220))
end
-- stairs along the north wall (east end), rail, runner; the cat's bowl; living room behind the half-open east door
do
  local st = G("Stairs", en)
  for k = 0, 9 do B(st, "Step", 0.7, 0.9 + k * 0.9, 2.8, 4 + k * 0.66, (0.9 + k * 0.9) / 2, 14.5, DWOOD, M.Wood); B(st, "Runner", 0.72, 0.05, 1.6, 4 + k * 0.66, 0.9 + k * 0.9 + 0.02, 14.5, C(150, 50, 50), M.Fabric)
    if k % 2 == 0 then B(st, "Baluster", 0.16, 2.6, 0.16, 4 + k * 0.66, 0.9 + k * 0.9 + 1.3, 13.2, TRIM) end end
  P(st, "Rail", V(9.6, 0.26, 0.3), W0 * CF(7.1, 7.9, 13.2) * CFrame.Angles(0, 0, rad(53.7)), DWOOD, M.Wood); B(st, "Newel", 0.5, 4, 0.5, 3.7, 2, 13.2, DWOOD, M.Wood); ball(st, "NewelBall", 0.7, W0 * CF(3.7, 4.2, 13.2), DWOOD, M.Wood)
  B(st, "StairDark", 6.2, 0.2, 2.8, 7, 10.46, 14.5, C(20, 20, 26))
  root:SetAttribute("CatStairs", (W0 * CF(5.4, 3.6, 14.5)).Position); root:SetAttribute("CatBowlSpot", (W0 * CF(-6.4, 0, 15)).Position)
  cyl(en, "CatBowl", 0.9, 0.3, W0 * CF(-6.4, 0.15, 15.2), C(120, 170, 200), M.Slate); cyl(en, "CatFood", 0.7, 0.1, W0 * CF(-6.4, 0.3, 15.2), C(150, 100, 70))
  doorLeaf("LivingDoor", en, W0 * CF(10.3, 0, 11.6) * CFrame.Angles(0, rad(90 + 55), 0), 3.6, 7.9, C(232, 224, 206))
  local lv = G("LivingRoom", en); B(lv, "Floor", 14, 0.4, 14, 17.4, -0.2, 9.8, C(150, 110, 76), M.WoodPlanks); B(lv, "Back", 0.6, 10.5, 14, 24.4, 5.25, 9.8, C(214, 190, 160), M.Plaster)
  for _, z in { 2.8, 16.8 } do B(lv, "Side", 14, 10.5, 0.6, 17.4, 5.25, z, C(214, 190, 160), M.Plaster) end; B(lv, "Ceil", 14, 0.4, 14, 17.4, 10.7, 9.8, CEILC, M.Plaster)
  B(lv, "Sofa", 3, 1.6, 7, 21.5, 1.2, 10, C(170, 110, 70), M.Fabric); B(lv, "SofaBack", 1, 2, 7, 22.6, 2.6, 10, C(170, 110, 70), M.Fabric); B(lv, "TVStand", 1.6, 1.6, 5, 13.2, 0.8, 4.4, DWOOD, M.Wood); B(lv, "TV", 0.3, 2.8, 4.6, 13.2, 3.1, 4.4, DARK)
  local tv = B(lv, "TVGlow", 0.1, 2.5, 4.2, 13.4, 3.1, 4.4, C(120, 160, 230), M.Neon); tv.CastShadow = false; light(tv, C(130, 170, 240), 1.2, 16, true)
end
-- ceiling fan + pendant
do
  local fan = G("CeilingFan", en); cyl(fan, "Rod", 0.2, 1.2, W0 * CF(0, 9.9, 7), BRASS, M.Metal); cyl(fan, "Hub", 1, 0.5, W0 * CF(0, 9.1, 7), BRASS, M.Metal)
  local bl = G("Blades", fan); for k = 0, 3 do P(bl, "Blade", V(3.2, 0.08, 0.9), W0 * CF(0, 9.1, 7) * CFrame.Angles(0, k * 1.5708, 0) * CF(2, 0, 0), DWOOD, M.Wood) end; bl.WorldPivot = W0 * CF(0, 9.1, 7)
  local gl = ball(fan, "FanLight", 0.9, W0 * CF(0, 8.6, 7), C(255, 224, 170), M.Neon); gl.CastShadow = false; light(gl, C(255, 206, 140), 0.9, 20)
end
task.wait()

-- ============================== KITCHEN STRIP (z 16..28) ==============================
local kt = G("Kitchen")
for x = -10, 8, 2 do for z = 16.6, 26.6, 2 do local t = B(kt, "Tile", 1.96, 0.4, 1.96, x + 1, -0.2, z + 1, ((x + math.floor(z)) / 2) % 2 == 0 and C(236, 226, 204) or C(196, 140, 96), M.SmoothPlastic); t.Reflectance = 0.04 end end
B(kt, "Ceiling", 20, 0.5, 12, 0, 10.75, 22.3, CEILC, M.Plaster); wallX(kt, "NorthWall", W0, 28.6, -10, 10, 10.5, { { -8.6, -4.6, 4.4, 8 } }, C(244, 232, 200))
wallZ(kt, "WestWall", W0, -10.3, 16.6, 28.6, 10.5, {}, C(244, 232, 200)); wallZ(kt, "EastWall", W0, 10.3, 16.6, 28.6, 10.5, {}, C(244, 232, 200))
for x = -10, 9, 1 do for y = 3.4, 5.4, 1 do if not (x >= -9 and x < -4 and y > 4) then local t = B(kt, "WallTile", 0.96, 0.96, 0.08, x + 0.5, y + 0.5, 28.26, ((x + y) % 2 < 1) and C(236, 240, 236) or C(150, 190, 180), M.SmoothPlastic); t.Reflectance = 0.06 end end end
do
  B(kt, "Counter", 16, 3.3, 2.6, -1.5, 1.65, 27, C(96, 130, 124), M.Wood); B(kt, "Worktop", 16.4, 0.3, 2.9, -1.5, 3.45, 26.9, C(226, 214, 190), M.Marble)
  for k = 0, 5 do if k ~= 3 then B(kt, "CupboardDoor", 2.2, 2.6, 0.1, -8.2 + k * 2.6, 1.6, 25.66, C(110, 146, 138), M.Wood); ball(kt, "CupboardKnob", 0.22, W0 * CF(-7.4 + k * 2.6, 2.4, 25.58), BRASS, M.Metal) end end
  -- stove straight behind the arch (x 0)
  local sv = G("Stove", kt); B(sv, "Body", 3.4, 3.5, 2.7, 0, 1.75, 26.95, C(232, 232, 228), M.Metal); B(sv, "Oven", 2.8, 1.8, 0.1, 0, 1.5, 25.56, DARK, M.Glass); B(sv, "OvenBar", 2.6, 0.14, 0.2, 0, 2.6, 25.48, STEEL, M.Metal)
  B(sv, "Hob", 3.4, 0.12, 2.7, 0, 3.56, 26.95, DARK, M.Metal); for _, o in { { -0.8, -0.6 }, { 0.8, -0.6 }, { -0.8, 0.6 }, { 0.8, 0.6 } } do cyl(sv, "Ring", 1, 0.06, W0 * CF(o[1], 3.64, 26.95 + o[2]), C(60, 60, 66), M.Metal) end
  for k = 0, 3 do cyl(sv, "Dial", 0.3, 0.14, W0 * CF(-1.2 + k * 0.8, 3.2, 25.54) * CFrame.Angles(rad(90), 0, 0), DARK, M.Metal) end
  B(sv, "Hood", 3.8, 1, 2.4, 0, 7.4, 27.2, STEEL, M.Metal); B(sv, "HoodDuct", 1.6, 2.4, 1.4, 0, 9.1, 27.7, STEEL, M.Metal); local hl = B(sv, "HoodLight", 2.4, 0.1, 1, 0, 6.86, 27, C(255, 236, 200), M.Neon); light(hl, C(255, 220, 170), 1.1, 12, true)
  local pot = G("Pot", sv); cyl(pot, "Body", 1.4, 1, W0 * CF(-0.8, 4.2, 26.35), C(196, 60, 50), M.Metal); cyl(pot, "Lid", 1.5, 0.14, W0 * CF(-0.8, 4.78, 26.35) * CFrame.Angles(rad(8), 0, 0), C(170, 50, 44), M.Metal); ball(pot, "LidKnob", 0.3, W0 * CF(-0.8, 4.96, 26.35), DARK)
  for _, s in { -1, 1 } do B(pot, "Handle", 0.4, 0.12, 0.3, -0.8 + s * 0.85, 4.5, 26.35, DARK) end; P(pot, "Spoon", V(0.14, 2, 0.14), W0 * CF(-0.3, 5, 26.2) * CFrame.Angles(0, 0, rad(-28)), WOOD, M.Wood)
  local stm = emitter(sv, "Steam", W0 * CF(-0.8, 5, 26.35), V(1, 0.2, 1)); root:SetAttribute("Steam", stm.Position)
  local kettle = G("Kettle", sv); cyl(kettle, "Body", 1, 0.9, W0 * CF(0.9, 4.1, 27.5), C(200, 204, 210), M.Metal); P(kettle, "Spout", V(0.6, 0.2, 0.2), W0 * CF(1.5, 4.3, 27.5) * CFrame.Angles(0, 0, rad(25)), C(200, 204, 210), M.Metal); P(kettle, "Handle", V(0.9, 0.14, 0.14), W0 * CF(0.9, 4.85, 27.5), DARK)
  B(kt, "Towel", 1.2, 1.6, 0.1, 2.4, 2.4, 25.5, C(214, 90, 70), M.Fabric)
  root:SetAttribute("MomStove", (W0 * CF(0, 0, 23.6)).Position)
  -- window over the sink (curtain breathes), fridge with magnets + note, fruit bowl
  local g = B(kt, "WindowGlass", 4, 3.6, 0.1, -6.6, 6.2, 28.6, C(96, 104, 160), M.Glass); g.Transparency = 0.5; B(kt, "WinSill", 4.6, 0.3, 1, -6.6, 4.3, 28.2, TRIM)
  for _, s in { -1, 1 } do local c = B(kt, "KitchenCurtain", 1.1, 3.9, 0.14, -6.6 + s * 1.7, 6.3, 28.05, C(250, 220, 130), M.Fabric); c:SetAttribute("Home", c.CFrame) end
  B(kt, "Sink", 3, 0.2, 1.8, -6.6, 3.5, 26.9, STEEL, M.Metal); P(kt, "Tap", V(0.16, 1, 0.16), W0 * CF(-6.6, 4.1, 27.8), STEEL, M.Metal); P(kt, "TapSpout", V(0.16, 0.16, 0.8), W0 * CF(-6.6, 4.6, 27.4), STEEL, M.Metal)
  local fr = G("Fridge", kt); B(fr, "Body", 3.4, 7.6, 3, 8, 3.8, 26.9, C(236, 236, 230), M.Metal); B(fr, "Split", 3.42, 0.08, 0.1, 8, 5.2, 25.38, C(170, 170, 170)); for _, yy in { 6, 3.6 } do B(fr, "Handle", 0.16, 1.4, 0.2, 6.8, yy, 25.3, STEEL, M.Metal) end
  for k, c in { C(214, 60, 60), C(60, 130, 200), C(250, 200, 60), C(70, 160, 90) } do B(fr, "Magnet", 0.3, 0.3, 0.06, 7.6 + (k % 2) * 1, 6.6 - k * 0.28, 25.36, c) end
  local note = B(fr, "FridgeNote", 1.5, 1.1, 0.04, 8.2, 4.3, 25.37, C(250, 244, 180)); txt(note, Enum.NormalId.Front, "Mia dentist Thu", C(40, 50, 120), Enum.Font.PatrickHand, 90)
  local tb = G("Table", kt); cyl(tb, "Top", 5, 0.24, W0 * CF(-5.6, 3, 20.6), WOOD, M.Wood); cyl(tb, "Leg", 0.6, 2.9, W0 * CF(-5.6, 1.45, 20.6), DWOOD, M.Wood); cyl(tb, "Foot", 2.4, 0.2, W0 * CF(-5.6, 0.1, 20.6), DWOOD, M.Wood)
  for k, a in { 0.4, 3.54 } do local c = W0 * CF(-5.6, 3.13, 20.6) * CFrame.Angles(0, a, 0)   -- TWO places only
    cyl(tb, "Plate", 1.4, 0.08, c * CF(1.5, 0.04, 0), C(244, 240, 232)); cyl(tb, "Glass", 0.4, 0.7, c * CF(1.2, 0.36, 0.95), C(200, 226, 236), M.Glass).Transparency = 0.5
    P(tb, "Fork", V(0.08, 0.03, 0.9), c * CF(1.5, 0.02, -0.95), STEEL, M.Metal); P(tb, "Chair", V(1.8, 0.2, 1.8), c * CF(3.4, -1.2, 0), WOOD, M.Wood); P(tb, "ChairBack", V(0.2, 2.2, 1.8), c * CF(4.2, 0, 0), WOOD, M.Wood)
    for _, o in { { -0.8, -0.8 }, { 0.8, -0.8 }, { -0.8, 0.8 }, { 0.8, 0.8 } } do P(tb, "ChairLeg", V(0.16, 1.9, 0.16), c * CF(3.4 + o[1], -2.2, o[2]), DWOOD, M.Wood) end end
  local fb = cyl(tb, "FruitBowl", 1.3, 0.4, W0 * CF(-5.6, 3.33, 20.6), C(70, 130, 150), M.Glass); for k, c in { C(214, 60, 50), C(250, 200, 60), C(120, 170, 70) } do ball(tb, "Fruit", 0.5, W0 * CF(-5.6 + math.cos(k * 2.1) * 0.3, 3.7, 20.6 + math.sin(k * 2.1) * 0.3), c) end
  local pd = cyl(kt, "Pendant", 2, 0.9, W0 * CF(-5.6, 7.6, 20.6), C(214, 120, 60), M.Metal); B(kt, "PendantCord", 0.08, 2.6, 0.08, -5.6, 9.3, 20.6, DARK); local pg = cyl(kt, "PendantGlow", 1.4, 0.12, W0 * CF(-5.6, 7.14, 20.6), C(255, 226, 170), M.Neon); pg.CastShadow = false; light(pg, C(255, 206, 140), 1.3, 22, true)
  root:SetAttribute("MiaKitchen", (W0 * CF(-2.4, 0, 19.2)).Position)
end
task.wait()

-- ============================== PHOTO HALL (x -42..-10, z 4..11) ==============================
local hl = G("Hall")
for x = -42, -12, 2.4 do B(hl, "Plank", 2.36, 0.4, 7, math.min(x + 1.2, -11.2), -0.2, 7.5, C(140, 98, 64):Lerp(C(120, 84, 56), (math.floor(-x) % 3) / 3), M.WoodPlanks) end
B(hl, "Runner", 30, 0.08, 2.8, -26, 0.04, 7.5, C(150, 44, 44), M.Fabric); for _, s in { -1, 1 } do B(hl, "RunnerEdge", 30, 0.09, 0.2, -26, 0.04, 7.5 + s * 1.2, C(214, 176, 100), M.Fabric) end
B(hl, "Ceiling", 32, 0.5, 7.6, -26, 10.75, 7.5, CEILC, M.Plaster)
wallX(hl, "NorthWall", W0, 11.3, -42, -10.6, 10.5, {}, C(226, 204, 170))
wallX(hl, "SouthWall", W0, 3.7, -42, -10.6, 10.5, { { -14.4, -11.4, 3.6, 8 } }, C(226, 204, 170))
for _, zz in { 4.04, 10.96 } do B(hl, "Panelling", 31.4, 3.4, 0.1, -26.3, 1.7, zz, DWOOD, M.Wood); B(hl, "PanelCap", 31.4, 0.24, 0.24, -26.3, 3.5, zz, C(110, 76, 56), M.Wood)
  for x = -41, -11, 3 do B(hl, "PanelStile", 0.24, 3.2, 0.14, x, 1.7, zz, C(74, 50, 38), M.Wood) end end
-- the photo wall (north): big TWO nearest the entry, then FIVE, SEVEN, then six small frames at even spacing: no gap
local function northFace(x, y) return W0 * CF(x, y, 10.96) * CFrame.Angles(0, math.pi, 0) end
frameOnWall(hl, "Photo_TWO", northFace(-15, 6.1), 3.0, 3.8, C(150, 170, 130), "MIA, 2")
frameOnWall(hl, "Photo_FIVE", northFace(-18.6, 6.1), 2.4, 3.0, C(170, 150, 130), "MIA, 5")
frameOnWall(hl, "Photo_SEVEN", northFace(-22, 6.1), 2.4, 3.0, C(160, 140, 150), "MIA, 7")
for k, n in { "Mom", "Grandma", "HandPrint", "Cat", "Beach", "Certificate" } do
  frameOnWall(hl, "Small_" .. n, northFace(-25.2 - (k - 1) * 2.6, 5.9 + ((k % 2 == 0) and 0.5 or -0.3)), 1.7, 2.1, ({ C(190, 150, 130), C(200, 190, 170), C(240, 200, 210), C(150, 150, 150), C(150, 196, 220), C(244, 238, 214) })[k]) end
do local pl = B(hl, "PictureLight", 2, 0.16, 0.5, -15, 8.5, 10.6, BRASS, M.Metal); local s = Instance.new("SpotLight"); s.Face = Enum.NormalId.Bottom; s.Angle = 70; s.Range = 7; s.Brightness = 1.6; s.Color = C(255, 220, 170); s.Parent = pl; B(hl, "PictureLightArm", 0.1, 0.1, 0.5, -15, 8.55, 10.9, BRASS, M.Metal) end
root:SetAttribute("PhotoTWO", (W0 * CF(-15, 0, 8.6)).Position); root:SetAttribute("PhotoFIVE", (W0 * CF(-18.6, 0, 8.6)).Position); root:SetAttribute("PhotoSEVEN", (W0 * CF(-22, 0, 8.6)).Position)
do   -- south side: window by the entry end, console + lamp + vase + doily + drawer key, two closed doors (light under one)
  local g = B(hl, "WindowGlass", 3, 4.4, 0.1, -12.9, 5.8, 3.7, C(80, 92, 150), M.Glass); g.Transparency = 0.5; B(hl, "Sill", 3.6, 0.3, 0.9, -12.9, 3.5, 4.1, TRIM); B(hl, "WinHead", 3.6, 0.4, 0.8, -12.9, 8.2, 4, TRIM)
  local cu = B(hl, "Curtain", 1, 5, 0.16, -14.2, 6, 4.3, C(120, 60, 70), M.Fabric); cu:SetAttribute("Home", cu.CFrame); B(hl, "CurtainRail", 4, 0.12, 0.12, -12.9, 8.55, 4.3, BRASS, M.Metal)
  local br = G("Branch", hl); for k = 0, 4 do P(br, "Twig", V(0.3, 5 - k * 0.6, 0.3), W0 * CF(-12.9 + k * 0.5, 6 + k * 0.4, 1.4) * CFrame.Angles(0, 0, rad(-30 + k * 22)), C(50, 40, 36), M.Wood) end; br.WorldPivot = W0 * CF(-12.9, 4, 1.4)
  local bl = B(hl, "StreetLampGlow", 0.8, 0.8, 0.8, -9, 9, -1.5, C(255, 206, 140), M.Neon); light(bl, C(255, 200, 140), 1.6, 22, true)
  local cs = G("Console", hl); B(cs, "Top", 4.2, 0.2, 1.4, -18.6, 3.1, 4.9, DWOOD, M.Wood); for _, o in { -1.9, 1.9 } do B(cs, "Leg", 0.22, 3, 0.22, -18.6 + o, 1.5, 4.5, DWOOD, M.Wood); B(cs, "Leg", 0.22, 3, 0.22, -18.6 + o, 1.5, 5.4, DWOOD, M.Wood) end
  B(cs, "Drawer", 3.4, 0.7, 0.1, -18.6, 2.6, 5.62, C(110, 76, 56), M.Wood); B(cs, "DrawerKey", 0.1, 0.4, 0.12, -18.6, 2.6, 5.7, BRASS, M.Metal)
  lampOn(cs, W0 * CF(-19.8, 3.2, 4.9), C(255, 200, 130), C(230, 190, 140), 0.9, 12).Name = "HallLamp"
  cyl(cs, "Doily", 1.4, 0.03, W0 * CF(-17.6, 3.22, 4.9), C(250, 246, 236), M.Fabric); cyl(cs, "Vase", 0.6, 1.2, W0 * CF(-17.6, 3.8, 4.9), C(120, 150, 170), M.Slate)
  for k = 0, 4 do P(cs, "DriedLeaf", V(0.1, 1.6, 0.4), W0 * CF(-17.6, 4.4, 4.9) * CFrame.Angles(0, k * 1.26, rad(18)) * CF(0, 0.8, 0), ({ C(196, 110, 50), C(170, 76, 44), C(214, 160, 70) })[k % 3 + 1]) end
  for k, x in { -26, -36 } do
    B(hl, "DoorCase", 4.4, 8.3, 0.3, x, 4.15, 4.06, TRIM); B(hl, "ClosedDoor", 3.6, 7.8, 0.34, x, 3.9, 4.1, C(226, 216, 196)); ball(hl, "DoorKnob", 0.4, W0 * CF(x + 1.3, 3.8, 4.4), BRASS, M.Metal)
    for _, yy in { 5.8, 2.2 } do B(hl, "DoorPanel", 2.6, 2.8, 0.06, x, yy, 4.3, C(206, 196, 176)) end
    if k == 2 then local ul = B(hl, "LightUnderDoor", 3.4, 0.06, 0.3, x, 0.05, 4.3, C(255, 220, 160), M.Neon); light(ul, C(255, 210, 150), 0.5, 5) end
  end
  -- night-light, sockets, coat rail, laundry basket (Mia's things), pink toy car, umbrella stand, radiator, ceiling lamp, smoke alarm, plant
  local nl = B(hl, "NightLight", 0.4, 0.5, 0.2, -31, 1, 10.8, C(255, 224, 170), M.Neon); light(nl, C(255, 210, 150), 0.6, 7); nl.Name = "NightLight"
  for _, x in { -31, -20.5 } do B(hl, "Socket", 0.5, 0.7, 0.06, x, 1.6, 10.9, C(240, 236, 226)) end
  B(hl, "CoatRail", 4, 0.3, 0.16, -31, 6.4, 4.14, DWOOD, M.Wood); for k = 0, 2 do B(hl, "CoatHook", 0.12, 0.12, 0.4, -32.4 + k * 1.4, 6.3, 4.36, BRASS, M.Metal) end; B(hl, "MiaRaincoatSpare", 1.3, 2.4, 0.5, -32.4, 5, 4.5, C(236, 200, 60), M.Fabric)
  local lb = G("LaundryBasket", hl); cyl(lb, "Basket", 2, 1.8, W0 * CF(-39.6, 0.9, 5.2), C(196, 160, 110), M.Fabric); for k, c in { C(240, 170, 200), C(250, 244, 236), C(236, 200, 60) } do ball(lb, "Clothes", 1.3, W0 * CF(-39.6 + (k - 2) * 0.35, 1.9, 5.2 + (k % 2) * 0.3), c, M.Fabric) end
  local car = G("ToyCar", hl); B(car, "Body", 1, 0.3, 0.5, -29.4, 0.3, 9.6, C(240, 130, 180)); B(car, "Cab", 0.5, 0.26, 0.46, -29.5, 0.56, 9.6, C(240, 130, 180)); for _, o in { { -0.3, -0.26 }, { 0.3, -0.26 }, { -0.3, 0.26 }, { 0.3, 0.26 } } do cyl(car, "Wheel", 0.26, 0.1, W0 * CF(-29.4 + o[1], 0.14, 9.6 + o[2]) * CFrame.Angles(rad(90), 0, 0), DARK) end
  cyl(hl, "UmbrellaStand", 1.1, 2, W0 * CF(-11.6, 1, 10.2), C(96, 70, 60), M.Metal); cyl(hl, "Umbrella", 0.28, 3.2, W0 * CF(-11.6, 2.2, 10.2) * CFrame.Angles(rad(7), 0, 0), C(40, 150, 150), M.Fabric)
  local r = G("Radiator", hl); for k = -5, 5 do B(r, "Fin", 0.42, 2.2, 0.5, -22 + k * 0.5, 1.5, 4.5, C(226, 220, 206), M.Metal) end
  local cl = cyl(hl, "CeilingLamp", 1.6, 0.5, W0 * CF(-26, 10.2, 7.5), C(244, 226, 190), M.Neon); cl.CastShadow = false; cl.Transparency = 0.2; local cll = light(cl, C(255, 206, 150), 0.5, 18); cll.Name = "HallCeiling"
  cyl(hl, "SmokeAlarm", 0.8, 0.2, W0 * CF(-34, 10.4, 7.5), C(240, 240, 236)); B(hl, "SmokeLed", 0.08, 0.04, 0.08, -34, 10.28, 7.7, C(255, 60, 60), M.Neon)
  local pl = G("Plant", hl); cyl(pl, "Pot", 1.3, 1.4, W0 * CF(-40.6, 0.7, 10), C(96, 110, 130), M.Slate); for k = 0, 6 do P(pl, "Leaf", V(0.14, 2.2, 0.7), W0 * CF(-40.6, 1.5, 10) * CFrame.Angles(0, k * 0.9, 0) * CFrame.Angles(rad(28 + (k % 3) * 8), 0, 0) * CF(0, 1.1, 0), C(56, 104, 62), M.Grass) end
end
task.wait()

-- ============================== STORAGE ROOM (frame R) ==============================
local R = W0 * CF(-42, 0, 7.5) * CFrame.Angles(0, rad(-90), 0)   -- room x (east) = world +Z, room z (north) = world -X
local sr = G("Storage")
local function S(parent, name, sx, sy, sz, x, y, z, col, mat) return Bf(R, parent, name, sx, sy, sz, x, y, z, col, mat) end
local PAPERC, STRIPE = C(176, 180, 196), C(160, 166, 186)
S(sr, "Carpet", 18, 0.4, 20, 0, -0.2, 10, C(110, 104, 116), M.Fabric); local ceil = S(sr, "Ceiling", 18.6, 0.5, 20.6, 0, 10.75, 10, C(214, 214, 220), M.Plaster)
for k = 0, 5 do P(sr, "Crack", V(0.05, 0.03, 1.2), R * CF(-2 + k * 0.5, 10.48, 9 + k * 0.9) * CFrame.Angles(0, 0.5 + (k % 2) * 0.5, 0), C(120, 120, 130)) end
local wS, wN, wE, wW = G("StoreWallS", sr), G("StoreWallN", sr), G("StoreWallE", sr), G("StoreWallW", sr)
wallX(wS, "Wall", R, -0.3, -9, 9, 10.5, { { -2.5, 2.5, 0, 8.6 } }, PAPERC); wallX(wN, "Wall", R, 20.3, -9, 9, 10.5, { { -3, 3, 3.4, 8.4 } }, PAPERC)
wallZ(wE, "Wall", R, 9.3, 0, 20, 10.5, {}, PAPERC); wallZ(wW, "Wall", R, -9.3, 0, 20, 10.5, { { 6, 10.6, 0, 8.2 } }, PAPERC)
for x = -8.2, 8.2, 1.64 do if math.abs(x) > 2.6 then S(wS, "Stripe", 0.5, 10.5, 0.04, x, 5.25, 0.03, STRIPE) end; if math.abs(x) > 3.2 then S(wN, "Stripe", 0.5, 10.5, 0.04, x, 5.25, 19.97, STRIPE) end end
for z = 0.8, 19.4, 1.64 do S(wE, "Stripe", 0.04, 10.5, 0.5, 8.97, 5.25, z, STRIPE); if z < 5.8 or z > 10.8 then S(wW, "Stripe", 0.04, 10.5, 0.5, -8.97, 5.25, z, STRIPE) end end
for _, w in { { wS, 0, 0.1, 18, 0.16 }, { wN, 0, 19.9, 18, 0.16 } } do S(w[1], "Skirting", w[4], 0.6, w[5], w[2], 0.3, w[3], C(214, 214, 220)) end
S(wE, "Skirting", 0.16, 0.6, 20, 8.9, 0.3, 10, C(214, 214, 220)); S(wE, "HeadboardMark", 0.03, 3.4, 4.6, 8.95, 3.4, 12.4, C(196, 200, 214)); S(wE, "Socket", 0.06, 0.7, 0.5, 8.94, 1.4, 16.6, C(236, 236, 230))
-- bedroom door (hall side trim, pale outline where a name sign was), opens INTO the room
do
  for _, s in { -1, 1 } do S(wS, "DoorPost", 0.4, 8.6, 0.9, s * 2.7, 4.3, -0.3, TRIM) end; S(wS, "DoorHead", 5.8, 0.5, 0.9, 0, 8.85, -0.3, TRIM)
  local d, cf = doorLeaf("BedroomDoor", root, R * CF(-2.5, 0, -0.3), 5, 8.5, C(226, 216, 196)); local ol = P(d, "NameOutline", V(2.2, 0.8, 0.02), cf * CF(0, 1.9, -0.2), C(238, 230, 212)); ol.CastShadow = false
  local hlp = S(sr, "HallLight", 0.4, 0.4, 0.4, 0, 8.6, -5, C(255, 214, 150), M.Neon); hlp.Transparency = 1; local sp = Instance.new("SpotLight"); sp.Name = "Sliver"; sp.Face = Enum.NormalId.Front; sp.Angle = 50; sp.Range = 34; sp.Brightness = 3; sp.Color = C(255, 206, 140); sp.Shadows = true; sp.Parent = hlp
  hlp.CFrame = CFrame.lookAt(hlp.Position, (R * CF(1, 0.5, 9)).Position)
  root:SetAttribute("StoreDoor", (R * CF(0, 0, 0)).Position); root:SetAttribute("ManDoor", (R * CF(0, 0, 0.6)).Position); root:SetAttribute("EliStore", (R * CF(1.5, 0, 8)).Position); root:SetAttribute("EliCorner", (R * CF(-4, 0, 17.6)).Position)
end
-- the black window (north): frame, glass, curtain + rail, the garden outside with a bare maple, a street lamp, one far lit window
do
  local g = S(wN, "WindowGlass", 6, 5, 0.1, 0, 5.9, 20.3, C(20, 26, 50), M.Glass); g.Transparency = 0.35; g.Reflectance = 0.2; S(wN, "Sill", 6.8, 0.3, 1, 0, 3.3, 19.9, C(214, 214, 220)); S(wN, "WinHead", 6.8, 0.4, 0.8, 0, 8.6, 20, C(214, 214, 220)); S(wN, "Mullion", 0.3, 5, 0.3, 0, 5.9, 20.3, C(214, 214, 220))
  local cu = S(sr, "Curtain", 1.6, 5.8, 0.2, -3.4, 5.9, 19.6, C(96, 104, 140), M.Fabric); cu:SetAttribute("Home", cu.CFrame); S(sr, "CurtainRail", 7.6, 0.14, 0.14, 0, 8.95, 19.6, STEEL, M.Metal)
  local gd = G("Garden", sr); S(gd, "Lawn", 80, 1, 60, 0, -1, 51, C(50, 70, 60), M.Grass); S(gd, "Fence", 80, 5, 0.4, 0, 2, 62, C(70, 60, 60), M.WoodPlanks)
  local tr = G("BareMaple", gd); cyl(tr, "Trunk", 1.4, 12, R * CF(5, 5.6, 32), C(40, 34, 36), M.Wood); for k = 0, 6 do P(tr, "Branch", V(0.4, 7 - k * 0.5, 0.4), R * CF(5, 11 + k * 0.6, 32) * CFrame.Angles(0, k * 0.9, rad(35 + k * 6)) * CF(0, 3, 0), C(40, 34, 36), M.Wood) end; tr.WorldPivot = R * CF(5, 0, 32)
  cyl(gd, "LampPole", 0.5, 16, R * CF(-14, 7.6, 58), DARK, M.Metal); local lg = S(gd, "LampGlow", 1.4, 0.4, 1.4, -14, 15.6, 58, C(210, 220, 255), M.Neon); light(lg, C(190, 206, 255), 1.6, 44, true)
  S(gd, "FarHouse", 26, 22, 14, 14, 10, 84, C(50, 50, 66), M.Brick); litPane(gd, V(3, 3.6, 0.3), R * CF(10, 13, 76.9), C(170, 110, 56))
  local ws = S(sr, "WindowSpill", 0.4, 0.4, 0.4, 0, 6.5, 22.5, C(120, 140, 220)); ws.Transparency = 1; local wl = Instance.new("SpotLight"); wl.Name = "WindowEdge"; wl.Face = Enum.NormalId.Front; wl.Angle = 80; wl.Range = 26; wl.Brightness = 1.3; wl.Color = C(130, 150, 230); wl.Shadows = true; wl.Parent = ws
  ws.CFrame = CFrame.lookAt(ws.Position, (R * CF(0, 2, 8)).Position)
end
-- THE BOX BED: 14 boxes in four sizes shaped like a bed (x 4..9, z 5..14.5), tape, Mom's marker labels, one split corner
local CARD = { C(186, 146, 100), C(176, 136, 92), C(196, 156, 108), C(168, 130, 90) }
local function box(parent, name, sx, sy, sz, cf, lab, face)
  local b = G(name, parent); local body = P(b, "Body", V(sx, sy, sz), cf, CARD[rnd:NextInteger(1, 4)], M.Cardboard)
  P(b, "Tape", V(sx + 0.02, 0.03, 0.34), cf * CF(0, sy / 2, 0), C(214, 190, 140)); P(b, "TapeEnd", V(0.03, sy * 0.3, 0.34), cf * CF(sx / 2, sy * 0.35, 0), C(214, 190, 140)); P(b, "TapeEnd", V(0.03, sy * 0.3, 0.34), cf * CF(-sx / 2, sy * 0.35, 0), C(214, 190, 140))
  P(b, "FlapLine", V(0.03, 0.02, sz), cf * CF(0, sy / 2 + 0.005, 0), C(120, 90, 60))
  if lab then local l = P(b, "Label", V(face == "x" and 0.02 or sx * 0.8, sy * 0.5, face == "x" and sz * 0.8 or 0.02), cf * (face == "x" and CF(-sx / 2 - 0.012, 0, 0) or CF(0, 0, -sz / 2 - 0.012)), body.Color); l.Transparency = 1
    txt(l, face == "x" and Enum.NormalId.Left or Enum.NormalId.Front, lab, C(30, 30, 40), Enum.Font.PermanentMarker, 60) end
  b.PrimaryPart = body; return b
end
local bed = G("BoxBed", sr)
do
  local k = 0
  for i = 0, 1 do for j = 0, 2 do k += 1   -- base: 2 x 3 big boxes (2.5 x 2.0 x 3.15)
    box(bed, "Base" .. k, 2.46, 2, 3.1, R * CF(5.25 + i * 2.5, 1, 6.58 + j * 3.17) * CFrame.Angles(0, rnd:NextNumber(-0.03, 0.03), 0), ({ "TAXES", nil, "XMAS", nil, "SPARE ROOM - SORT", nil })[k], "x") end end
  box(bed, "Mid1", 2.4, 1.3, 2.6, R * CF(5.3, 2.65, 6.6) * CFrame.Angles(0, 0.08, 0), "MIA BABY CLOTHES", "x"); box(bed, "Mid2", 2.2, 1.1, 2.4, R * CF(7.7, 2.55, 6.9) * CFrame.Angles(0, -0.1, 0))
  box(bed, "Mid3", 2.4, 1, 3, R * CF(6.6, 2.5, 10) * CFrame.Angles(0, 0.2, 0)); box(bed, "Pillow1", 2.2, 1.5, 1.7, R * CF(5.3, 2.75, 13.4) * CFrame.Angles(0, 0.05, 0), "XMAS", "x"); box(bed, "Pillow2", 2.3, 1.3, 1.8, R * CF(7.7, 2.65, 13.5) * CFrame.Angles(0, -0.06, 0))
  local top = box(bed, "TopBox", 1.6, 1.2, 1.6, R * CF(5.4, 3.9, 6.5) * CFrame.Angles(0, 0.4, 0)); top:SetAttribute("Tips", true)
  box(bed, "Small1", 1.3, 1, 1.3, R * CF(7.9, 3.6, 6.8) * CFrame.Angles(0, 0.3, 0)); box(bed, "Small2", 1.4, 0.9, 1.4, R * CF(6.8, 3.45, 10.2) * CFrame.Angles(0, -0.3, 0))
  local sc = P(bed, "SplitCorner", V(0.5, 1.2, 0.04), R * CF(3.98, 0.9, 8.1) * CFrame.Angles(0, rad(90), rad(14)), C(150, 114, 78), M.Cardboard)
  -- four carpet dents with a clean rectangle between them (where the real bed stood)
  S(sr, "CleanRect", 5, 0.02, 9.5, 6.5, 0.012, 9.75, C(124, 118, 130), M.Fabric)
  for _, o in { { 4.4, 5.4 }, { 8.6, 5.4 }, { 4.4, 14.1 }, { 8.6, 14.1 } } do cyl(sr, "CarpetDent", 0.7, 0.025, R * CF(o[1], 0.014, o[2]), C(84, 80, 92), M.Fabric) end
  root:SetAttribute("BoxBed", (R * CF(6.5, 0, 9.75)).Position)
end
do   -- nightstand, dead lamp, alarm clock stopped at 8:30 (pillow end)
  local ns = G("Nightstand", sr); S(ns, "Body", 2.4, 2.6, 2, 7.6, 1.3, 16.4, C(150, 130, 120), M.Wood); S(ns, "Drawer", 2, 0.9, 0.1, 7.6, 1.9, 15.36, C(170, 150, 140), M.Wood); ball(ns, "Knob", 0.24, R * CF(7.6, 1.9, 15.28), STEEL, M.Metal)
  lampOn(ns, R * CF(8, 2.6, 16.8), C(120, 120, 130), C(170, 170, 180), 0, 0).Name = "DeadLamp"; for _, d in ns.DeadLamp:GetChildren() do if d.Name == "Glow" then d.Material = M.SmoothPlastic; d.Color = C(110, 110, 120) end end
  local ac = S(ns, "AlarmClock", 1, 0.8, 0.5, 7, 3, 15.9, C(60, 60, 70)); txt(ac, Enum.NormalId.Front, "8:30", C(120, 30, 30), Enum.Font.Code, 80)
end
do   -- everything else on the floor
  local st = G("Stuff", sr)
  local ch = G("SheetedChair", st); S(ch, "Sheet", 3.2, 3.4, 3.2, -5.6, 1.7, 3.4, C(214, 214, 224), M.Fabric); S(ch, "SheetBack", 3.2, 2.2, 0.9, -5.6, 4.4, 4.6, C(214, 214, 224), M.Fabric); for k = 0, 3 do S(ch, "Fold", 0.1, 3 - k * 0.3, 0.1, -7 + k * 0.95, 1.6, 1.78, C(186, 186, 200), M.Fabric) end
  local sm = G("SewingMachine", st); S(sm, "Table", 3.4, 0.2, 1.8, -6.6, 3, 14.4, DWOOD, M.Wood); for _, o in { -1.5, 1.5 } do S(sm, "Leg", 0.2, 3, 1.6, -6.6 + o, 1.5, 14.4, DARK, M.Metal) end
  S(sm, "Base", 2.2, 0.3, 1, -6.6, 3.25, 14.4, DARK, M.Metal); S(sm, "Pillar", 0.6, 1.3, 0.8, -5.8, 4, 14.4, DARK, M.Metal); S(sm, "Arm", 2.2, 0.6, 0.8, -6.6, 4.6, 14.4, DARK, M.Metal); S(sm, "Head", 0.5, 1, 0.7, -7.5, 4.1, 14.4, DARK, M.Metal); cyl(sm, "Wheel", 0.8, 0.16, R * CF(-5.4, 4.5, 14.4) * CFrame.Angles(0, 0, rad(90)), STEEL, M.Metal)
  cyl(st, "RolledRug", 1.2, 7.4, R * CF(-8, 3.8, 17.4) * CFrame.Angles(rad(-8), 0, rad(5)), C(150, 70, 70), M.Fabric)
  local ib = G("IroningBoard", st); P(ib, "Board", V(1.4, 5.6, 0.2), R * CF(-8.4, 3, 1.4) * CFrame.Angles(0, rad(90), rad(8)), C(150, 170, 200), M.Fabric); P(ib, "Legs", V(0.14, 5, 0.14), R * CF(-8.1, 2.6, 1.4) * CFrame.Angles(0, 0, rad(8)), STEEL, M.Metal)
  local xm = G("XmasTreeBag", st); cyl(xm, "Bag", 2.2, 6.4, R * CF(-3.4, 1.1, 18) * CFrame.Angles(0, rad(20), rad(90)), C(40, 90, 60), M.Fabric); P(xm, "Strap", V(0.3, 0.1, 2.3), R * CF(-3.4, 2.24, 18), DARK, M.Fabric); P(xm, "TwigOut", V(0.2, 1, 0.2), R * CF(-0.3, 1.4, 16.9) * CFrame.Angles(rad(40), 0, rad(-50)), C(50, 110, 60), M.Grass)
  local cr = G("CribPanel", st); for k = 0, 9 do P(cr, "Bar", V(0.16, 3, 0.16), R * CF(-1.8 + k * 0.5, 1.7, 19.4) * CFrame.Angles(rad(-10), 0, 0), C(236, 232, 220)) end; for _, yy in { 0.3, 3.2 } do P(cr, "Rail", V(5, 0.24, 0.24), R * CF(0.45, yy, 19.4 + (yy > 1 and -0.26 or 0.26)), C(236, 232, 220)) end
  local bm = G("BabyMobile", st); local bc = R * CF(1.2, 2.2, 17.6); P(bm, "Arm", V(0.1, 0.1, 2), bc * CFrame.Angles(0, 0.6, 0), C(236, 232, 220)); P(bm, "Arm", V(2, 0.1, 0.1), bc * CFrame.Angles(0, 0.6, 0), C(236, 232, 220))
  for k, o in { { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 } } do ball(bm, "Charm", 0.4, bc * CFrame.Angles(0, 0.6, 0) * CF(o[1], -0.5, o[2]), ({ C(250, 200, 80), C(240, 170, 200), C(130, 200, 220), C(250, 250, 240) })[k]) end; bm.WorldPivot = bc; bm:SetAttribute("Home", bc)
  S(st, "BabyClothes", 1.4, 0.3, 1, 2.6, 0.15, 16.4, C(240, 200, 214), M.Fabric); S(st, "BabyClothes", 1, 0.3, 1.2, 3.1, 0.3, 16.9, C(250, 244, 236), M.Fabric)
  local sc = G("Suitcase", st); S(sc, "Body", 3.2, 2.2, 1, -5.9, 1.1, 0.9, C(120, 70, 60), M.Leather); S(sc, "Handle", 1, 0.3, 0.2, -5.9, 2.36, 0.9, DARK, M.Leather); for _, o in { -1, 1 } do S(sc, "Clasp", 0.3, 0.3, 0.08, -5.9 + o, 1.9, 1.44, BRASS, M.Metal) end
  for k = 0, 2 do cyl(st, "PaintTin", 1, 1.1, R * CF(3 + (k % 2) * 1.1, 0.55 + math.floor(k / 2) * 1.1, 1.3 + (k % 2) * 0.2), STEEL, M.Metal); cyl(st, "PaintDrip", 1.04, 0.2, R * CF(3 + (k % 2) * 1.1, 0.95 + math.floor(k / 2) * 1.1, 1.3 + (k % 2) * 0.2), ({ C(176, 180, 196), C(236, 220, 190), C(150, 168, 140) })[k + 1]) end
  local sl = G("Stepladder", st); for _, s in { -1, 1 } do P(sl, "Rail", V(0.2, 6.4, 0.3), R * CF(6.4 + s * 0.9, 3.1, 1.5) * CFrame.Angles(rad(12), 0, 0), C(214, 170, 60), M.Metal) end; for k = 0, 4 do P(sl, "Tread", V(1.8, 0.14, 0.6), R * CF(6.4, 0.9 + k * 1.15, 0.9 + k * 0.25), STEEL, M.Metal) end
  local fh = G("FanHeater", st); S(fh, "Body", 1.6, 1.8, 1, 2.2, 0.9, 19, C(214, 210, 200), M.Plastic); cyl(fh, "Grille", 1.3, 0.1, R * CF(2.2, 1, 18.46) * CFrame.Angles(rad(90), 0, 0), DARK, M.Metal)
  for k = 0, 7 do local m = S(st, "Magazine", 1.6, 0.1, 2.1, 2.9 + rnd:NextNumber(-0.08, 0.08), 0.05 + k * 0.1, 3.6 + rnd:NextNumber(-0.08, 0.08), ({ C(196, 60, 60), C(60, 110, 170), C(240, 220, 170), C(80, 150, 110) })[k % 4 + 1]); m.CFrame *= CFrame.Angles(0, rnd:NextNumber(-0.2, 0.2), 0) end
  for k = 0, 2 do P(st, "FrameFacingWall", V(2.2 - k * 0.3, 2.8 - k * 0.3, 0.2), R * CF(-8.6 + k * 0.24, 1.4 - k * 0.14, 12 - k * 0.1) * CFrame.Angles(0, rad(90), rad(-9)), C(120, 96, 76), M.Wood) end
  local vc = G("Vacuum", st); cyl(vc, "Body", 1.4, 2.2, R * CF(-6.2, 1.1, 8.2), C(170, 60, 60), M.Plastic); P(vc, "Hose", V(0.24, 3.6, 0.24), R * CF(-6.6, 3, 8.2) * CFrame.Angles(0, 0, rad(12)), DARK, M.Plastic); P(vc, "Head", V(1.4, 0.3, 0.6), R * CF(-7.4, 0.15, 7.4), DARK, M.Plastic)
  local cb = box(st, "CableBox", 2, 1.3, 1.6, R * CF(-3.2, 0.65, 6.4) * CFrame.Angles(0, 0.3, 0)); for k = 0, 5 do P(cb, "Cable", V(1.4, 0.1, 0.1), R * CF(-3.2 + math.sin(k) * 0.4, 1.36 + k * 0.03, 6.4 + math.cos(k * 2) * 0.3) * CFrame.Angles(k, k * 1.3, 0.3), DARK, M.Plastic) end
  box(st, "FloorBox1", 2.6, 2, 2.2, R * CF(5.2, 1, 3.6) * CFrame.Angles(0, -0.2, 0), "SPARE ROOM - SORT", "x"); box(st, "FloorBox2", 2, 1.4, 1.8, R * CF(5.3, 2.7, 3.6) * CFrame.Angles(0, 0.3, 0))
  local jar = cyl(st, "ButtonJar", 0.8, 1, R * CF(-6.9, 3.6, 13.8), C(200, 220, 226), M.Glass); jar.Transparency = 0.5; for k = 0, 5 do cyl(st, "Button", 0.2, 0.06, R * CF(-6.9 + math.cos(k) * 0.2, 3.2 + k * 0.08, 13.8 + math.sin(k) * 0.2), ({ C(214, 60, 60), C(60, 110, 170), C(250, 220, 90) })[k % 3 + 1]) end
  S(st, "ToyPony2", 1, 0.6, 0.5, 2.4, 0.5, 15.2, C(240, 170, 200))
  local rf = S(sr, "RoomFill", 0.4, 0.4, 0.4, 0, 6.5, 8, C(120, 140, 220)); rf.Transparency = 1; local rl = Instance.new("PointLight"); rl.Name = "Fill"; rl.Range = 22; rl.Brightness = 0.55; rl.Color = C(128, 146, 214); rl.Shadows = false; rl.Parent = rf   -- dim cool fill: faces and the mask stay readable (look stills 2026-12-22)
  local bulb = G("Bulb", sr); P(bulb, "Cord", V(0.06, 2.6, 0.06), R * CF(0, 9.2, 9), DARK); cyl(bulb, "Socket", 0.3, 0.4, R * CF(0, 7.75, 9), DARK); local gb = ball(bulb, "Glass", 0.6, R * CF(0, 7.3, 9), C(200, 200, 190), M.Glass); gb.Transparency = 0.3; bulb.WorldPivot = R * CF(0, 10.5, 9)
  for k = 0, 5 do local w = P(st, "SpiderWeb", V(0.02, 1.8 - k * 0.2, 0.02), R * CF(-8.9, 9.6, 19.9) * CFrame.Angles(rad(k * 15), 0, rad(40)) * CF(0, 0.8, 0), C(220, 220, 230)); w.Transparency = 0.5; w.CastShadow = false end
end
do   -- closet (west): door ajar, rail, covered coats, hangers
  local cl = G("Closet", sr); S(cl, "Floor", 4, 0.4, 5, -11.6, -0.2, 8.3, C(110, 104, 116), M.Fabric); S(cl, "Back", 0.4, 10.5, 5, -13.6, 5.25, 8.3, C(150, 150, 164), M.Plaster); for _, z in { 5.7, 10.9 } do S(cl, "Side", 4.4, 10.5, 0.4, -11.5, 5.25, z, C(150, 150, 164), M.Plaster) end; S(cl, "Top", 4.4, 0.4, 5.6, -11.5, 8.4, 8.3, C(150, 150, 164), M.Plaster)
  cyl(cl, "Rail", 0.16, 4.6, R * CF(-11.6, 6.8, 8.3) * CFrame.Angles(rad(90), 0, 0), STEEL, M.Metal)
  for k = 0, 3 do S(cl, "CoveredCoat", 2.4, 4.6, 0.8, -11.6, 4.2, 6.6 + k * 1.1, ({ C(60, 60, 76), C(170, 170, 186), C(60, 60, 76), C(96, 80, 90) })[k + 1], M.Fabric); P(cl, "Hanger", V(1.4, 0.1, 0.1), R * CF(-11.6, 6.6, 6.6 + k * 1.1), STEEL, M.Metal) end
  doorLeaf("ClosetDoor", cl, R * CF(-9.3, 0, 6) * CFrame.Angles(0, rad(-90 - 28), 0), 4.6, 8.1, C(214, 214, 224))
end
-- dust in the sliver (driver moves them)
local dust = Instance.new("Folder"); dust.Name = "Dust"; dust.Parent = sr
for i = 1, 24 do local p = P(dust, "Mote", V(0.03, 0.03, 0.03), R * CF(rnd:NextNumber(-1, 3), rnd:NextNumber(1, 7), rnd:NextNumber(1, 12)), C(255, 244, 226)); p.CastShadow = false; p.Transparency = 0.55; p:SetAttribute("Home", p.Position) end   -- not Neon: they only show where the light is

root:SetAttribute("Origin", O); root:SetAttribute("RoomFrame", R)
for _, d in root:GetDescendants() do if d:IsA("BasePart") and d.Material == M.Wood and d.Color == TRIM then d.Material = M.SmoothPlastic end end
local n = 0; for _, d in root:GetDescendants() do if d:IsA("BasePart") then n += 1 end end
return "SetHouseOMS built: " .. n .. " parts"

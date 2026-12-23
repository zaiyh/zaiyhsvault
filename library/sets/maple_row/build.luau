-- One More Second (2026-12-22): Maple Row, a brick-porch street at dusk in October. New set, nothing reused whole.
-- Road along X (x -110..110), 24 wide: z -15.7..8.3. HOME side is +Z: curb z 8.3..8.9, grass strip to 11.4 with maples
-- every 22, pavement 11.4..17.4 (top y 0.6), low walls/pickets z 17.9, yards to z 30, six brick houses fronting z 30.
-- Far side (-Z): curb, pavement z -22..-16.3, five house fronts at z -36, parked cars. -X end: junction + corner shop.
-- +X end: hill and church spire. Behind the home row: gardens, flats with lit windows, water tower.
-- The car drives the near lane (centre z 4) from -X to +X. Lens on the road looking +Z, or at the +X end looking -X.
-- Ground top y 0.3, road top 0.36. No Asphalt/Pavement materials (this place overrides them).
-- Story spots are attributes on the model (see the end). Moving things are named so the shot driver can find them:
-- Model "Maple" (child "Crown" sways), "Leaf" parts in Folder Leaves, "PorchLight"/"LitPane" (come on by Order attribute),
-- "Bird" on the wire, "Pumpkin" (PointLight "Candle"), "Sprinkler", "Smoke" anchors on chimneys.
local O = Vector3.new(48000, 0, 0)
local old = workspace:FindFirstChild("SetMapleRow"); if old then old:Destroy() end
assert(#workspace:GetPartBoundsInBox(CFrame.new(O), Vector3.new(700, 600, 700)) == 0, "spot not empty")
local root = Instance.new("Model"); root.Name = "SetMapleRow"; root.Parent = workspace
-- @helpers
local ASPH, CURB, WALK, JOINT = C(52, 52, 58), C(150, 146, 142), C(160, 152, 144), C(120, 114, 108)
local LINEW, LINEY, TRIM = C(214, 210, 200), C(214, 176, 70), C(236, 228, 212)
local GRASS = C(86, 120, 62)
local BRICK = { C(150, 78, 62), C(164, 92, 70), C(132, 70, 60), C(172, 104, 80), C(142, 86, 72), C(158, 84, 60) }
local ROOF = { C(62, 60, 70), C(84, 62, 56), C(70, 76, 88), C(56, 56, 60) }
local DOORS = { C(170, 40, 46), C(40, 78, 112), C(52, 92, 70), C(214, 160, 60), C(96, 60, 110), C(36, 40, 48) }
local LEAFC = { C(214, 92, 40), C(232, 150, 44), C(196, 60, 44), C(236, 184, 70), C(170, 90, 40) }
local WARM, WARM2 = C(255, 196, 120), C(150, 88, 40)
local function spot(name, x, z, y) root:SetAttribute(name, at(x, z, y or 0.6)) end
local order = 0
local function lit(p) order += 1; p:SetAttribute("Order", order); return p end

-- ===================== ground, road, pavements =====================
local gnd = G("Ground")
P(gnd, "Grass", V(700, 1, 520), CF(at(0, 0, -0.2)), GRASS, M.Grass)
P(gnd, "Road", V(240, 0.2, 24), CF(at(0, -3.7, 0.26)), ASPH, M.Concrete)
P(gnd, "CrossRoad", V(24, 0.2, 400), CF(at(-122, 0, 0.26)), ASPH, M.Concrete)
for x = -104, 104, 9 do P(gnd, "CentreDash", V(4.5, 0.03, 0.32), CF(at(x, -3.7, 0.37)), LINEY) end
for _, z in { 7.4, -14.8 } do P(gnd, "EdgeLine", V(216, 0.03, 0.22), CF(at(-2, z, 0.37)), LINEW) end
for z = -14.2, 7, 1.9 do P(gnd, "Zebra", V(5, 0.03, 1.05), CF(at(-104, z, 0.37)), LINEW) end
P(gnd, "StopBar", V(0.7, 0.03, 11), CF(at(-99, 2.3, 0.37)), LINEW)
for _, s in { 1, -1 } do
  local zc, zp = s > 0 and 8.6 or -16, s > 0 and 14.4 or -19.15
  P(gnd, "Curb", V(220, 0.5, 0.6), CF(at(0, zc, 0.55)), CURB, M.Concrete)
  P(gnd, "Pavement", V(220, 0.3, s > 0 and 6 or 5.7), CF(at(0, zp, 0.45)), WALK, M.Concrete)
  for x = -108, 108, 4 do P(gnd, "Joint", V(0.12, 0.03, s > 0 and 6 or 5.7), CF(at(x, zp, 0.61)), JOINT, M.Concrete) end
end
P(gnd, "LiftedSlab", V(3.9, 0.3, 5.9), CF(at(30, 14.4, 0.56)) * CFrame.Angles(0, 0, rad(3.5)), WALK, M.Concrete)
for _, mx in { -60, 24, 84 } do cyl(gnd, "Manhole", 2.4, 0.06, CF(at(mx, -6, 0.37)), C(44, 44, 48), M.DiamondPlate) end
for x = -92, 100, 38 do P(gnd, "Drain", V(2.2, 0.06, 0.8), CF(at(x, 7.8, 0.37)), C(30, 30, 34), M.DiamondPlate) end
-- tyre-shine patches so the road is not one flat grey
for i = 1, 14 do
  local p = P(gnd, "Patch", V(rnd:NextNumber(6, 16), 0.02, rnd:NextNumber(2, 5)), CF(at(rnd:NextNumber(-100, 100), rnd:NextNumber(-13, 6), 0.365)), C(46, 46, 52), M.Concrete)
  p.Reflectance = 0.06
end
task.wait()

-- ===================== trees, leaves =====================
local leaves = Instance.new("Folder"); leaves.Name = "Leaves"; leaves.Parent = root
local function leaf(pos, lying)
  local p = P(leaves, "Leaf", V(0.42, 0.04, 0.34), CF(pos) * CFrame.Angles(lying and 0 or rnd:NextNumber(-1, 1), rnd:NextNumber(0, 6.28), lying and rnd:NextNumber(-0.15, 0.15) or rnd:NextNumber(-1, 1)), LEAFC[rnd:NextInteger(1, #LEAFC)])
  p.CastShadow = false; p.CanCollide = false; return p
end
local function maple(x, z, s, parent)
  local t = G("Maple", parent); local cf = CF(at(x, z, 0.3)) * CFrame.Angles(0, rnd:NextNumber(0, 6.28), 0)
  cyl(t, "Trunk", 1.5 * s, 10 * s, cf * CF(0, 5 * s, 0), C(74, 56, 46), M.Wood)
  P(t, "Root", V(2.6 * s, 0.5, 2.6 * s), cf * CF(0, 0.2, 0), C(66, 50, 42), M.Wood)
  for k = 1, 3 do
    local a = k * 2.1
    P(t, "Branch", V(0.6 * s, 6 * s, 0.6 * s), cf * CF(math.cos(a) * 1.6 * s, 10.5 * s, math.sin(a) * 1.6 * s) * CFrame.Angles(math.sin(a) * 0.6, 0, -math.cos(a) * 0.6), C(74, 56, 46), M.Wood)
  end
  local crown = G("Crown", t)
  for k = 1, 8 do
    local a, r = k * 0.785, (k % 2 == 0) and 3.8 or 2.4
    ball(crown, "Leaves", rnd:NextNumber(6, 8.5) * s, cf * CF(math.cos(a) * r * s, (13 + rnd:NextNumber(-1.2, 2.4)) * s, math.sin(a) * r * s), LEAFC[(k + math.floor(x)) % #LEAFC + 1]:Lerp(C(190, 96, 44), 0.35), M.Grass)
  end
  ball(crown, "Top", 8 * s, cf * CF(0, 17 * s, 0), C(214, 120, 48), M.Grass)
  crown.WorldPivot = cf * CF(0, 10 * s, 0)
  for i = 1, 26 do local a, r = rnd:NextNumber(0, 6.28), rnd:NextNumber(1, 9) * s; leaf(at(x + math.cos(a) * r, z + math.sin(a) * r * 0.6, 0.33 + (math.abs(z + math.sin(a) * r * 0.6 - 14.4) < 3 and 0.3 or (z + math.sin(a) * r * 0.6 < 8.3 and 0.06 or 0))), true) end
  return t
end
local trees = G("Trees")
for _, x in { -77, -55, -33, -11, 11, 33, 55, 77, 99 } do
  if x ~= -11 then maple(x, 10.1, rnd:NextNumber(0.92, 1.12), trees) end   -- gap at x -11: the open view for s1-s3 and s23
end
for _, x in { -70, -26, 20, 64 } do maple(x, -24.5, rnd:NextNumber(0.9, 1.05), trees) end
for i = 1, 40 do   -- falling leaves on looped paths (the driver moves them; Home = start)
  local l = leaf(at(rnd:NextNumber(-90, 90), rnd:NextNumber(-10, 26), rnd:NextNumber(2, 16)), false); l.Name = "FallLeaf"; l:SetAttribute("Home", l.Position)
end
-- raked leaf piles
local function pile(x, z, d) for k = 1, 4 do ball(root, "LeafPile", d * (1 - k * 0.12), CF(at(x + rnd:NextNumber(-0.8, 0.8), z + rnd:NextNumber(-0.8, 0.8), 0.3 + d * 0.12)), LEAFC[k], M.Grass) end
  for i = 1, 12 do leaf(at(x + rnd:NextNumber(-d, d), z + rnd:NextNumber(-d, d), 0.34), true) end end
task.wait()

-- ===================== houses =====================
local function win(h, F, x, y, w, ht, on, shut)
  P(h, "WinTrim", V(w + 0.7, ht + 0.7, 0.3), F * CF(x, y, 0.1), TRIM, M.Wood)
  if on then
    local g = lit(litPane(h, V(w, ht, 0.3), F * CF(x, y, 0.16), WARM2))
    P(h, "Curtain", V(w * 0.3, ht, 0.08), F * CF(x - w * 0.35, y, 0.34), C(196, 150, 110), M.Fabric)
    P(h, "Curtain", V(w * 0.3, ht, 0.08), F * CF(x + w * 0.35, y, 0.34), C(196, 150, 110), M.Fabric)
  else
    local g = P(h, "WinGlass", V(w, ht, 0.3), F * CF(x, y, 0.16), C(58, 64, 92), M.Glass); g.Reflectance = 0.3; g.CastShadow = false
    P(h, "Curtain", V(w * 0.9, ht * 0.45, 0.06), F * CF(x, y + ht * 0.27, 0.02), C(190, 180, 170), M.Fabric)
  end
  P(h, "WinBar", V(w, 0.16, 0.4), F * CF(x, y, 0.2), TRIM, M.Wood); P(h, "WinBarV", V(0.16, ht, 0.4), F * CF(x, y, 0.2), TRIM, M.Wood)
  P(h, "Sill", V(w + 1.1, 0.3, 0.7), F * CF(x, y - ht / 2 - 0.4, 0.35), TRIM, M.Concrete)
  P(h, "Lintel", V(w + 1.1, 0.5, 0.45), F * CF(x, y + ht / 2 + 0.55, 0.22), C(120, 110, 104), M.Concrete)
  if shut then for _, s in { -1, 1 } do P(h, "Shutter", V(1.1, ht + 0.3, 0.2), F * CF(x + s * (w / 2 + 0.95), y, 0.16), shut, M.Wood) end end
end
local function pumpkin(parent, cf, d, carved)
  local p = G("Pumpkin", parent)
  for k = 0, 2 do local b = ball(p, "Body", d, cf * CF(0, d * 0.42, 0) * CFrame.Angles(0, k * 1.05, 0), C(226, 118, 34)); b.Size = V(d, d * 0.84, d * 0.62) end
  cyl(p, "Stem", d * 0.16, d * 0.3, cf * CF(0, d * 0.92, 0), C(84, 104, 50), M.Wood)
  if carved then
    for _, s in { -1, 1 } do P(p, "Eye", V(d * 0.16, d * 0.16, 0.06), cf * CF(s * d * 0.18, d * 0.52, d * 0.47) * CFrame.Angles(0, 0, rad(45)), WARM, M.Neon) end
    P(p, "Mouth", V(d * 0.46, d * 0.1, 0.06), cf * CF(0, d * 0.3, d * 0.48), WARM, M.Neon)
    local l = light(p.Body, C(255, 170, 80), 0.9, 7); l.Name = "Candle"
  end
  return p
end
local function house(F, w, i, spec)
  spec = spec or {}
  local h = G(spec.name or ("House" .. i), root)
  local bc, rc, dc = BRICK[i % #BRICK + 1], ROOF[i % #ROOF + 1], DOORS[i % #DOORS + 1]
  local H, D, rh = 20, 20, 8
  local dx = ((i % 2 == 0) and -1 or 1) * w / 4
  P(h, "Foundation", V(w + 0.6, 1.6, D + 0.6), F * CF(0, 0.8, -D / 2), C(120, 116, 112), M.Concrete)
  P(h, "Body", V(w, H, D), F * CF(0, 1.6 + H / 2, -D / 2 - 0.2), bc, M.Brick)
  P(h, "Band", V(w + 0.3, 0.5, 0.4), F * CF(0, 1.6 + 10.2, 0), C(120, 110, 104), M.Concrete)
  for _, s in { -1, 1 } do P(h, "Quoin", V(0.9, H, 0.5), F * CF(s * (w / 2 - 0.45), 1.6 + H / 2, 0), bc:Lerp(C(90, 60, 56), 0.4), M.Brick) end
  -- gable roof, ridge along the front; deep eaves
  for _, s in { -1, 1 } do
    Wd(h, "Roof", V(w + 2.4, rh, D / 2 + 1.4), F * CF(0, 1.6 + H + rh / 2, -D / 2 - 0.2 + s * (D / 4 + 0.7)) * CFrame.Angles(0, s > 0 and math.pi or 0, 0), rc, M.Slate)
  end
  P(h, "Eave", V(w + 2.6, 0.4, D + 3.2), F * CF(0, 1.6 + H + 0.05, -D / 2 - 0.2), TRIM, M.Wood)
  P(h, "Ridge", V(w + 2.6, 0.4, 0.7), F * CF(0, 1.6 + H + rh + 0.1, -D / 2 - 0.2), rc:Lerp(C(30, 30, 34), 0.4), M.Slate)
  -- dormer
  P(h, "Dormer", V(5, 4.4, 5), F * CF(-dx, 1.6 + H + 3.2, -3.2), bc, M.Brick)
  Wd(h, "DormerRoof", V(5.8, 1.6, 2.9), F * CF(-dx, 1.6 + H + 6.2, -1.75) * CFrame.Angles(0, math.pi, 0) * CFrame.Angles(0, 0, 0), rc, M.Slate)
  P(h, "DormerCap", V(5.8, 0.3, 5.4), F * CF(-dx, 1.6 + H + 5.4, -3.2), TRIM, M.Wood)
  win(h, F * CF(0, 0, -0.7), -dx, 1.6 + H + 3.1, 2.6, 2.8, i % 3 == 0)
  -- chimney + pots + smoke anchor
  local cx = (i % 2 == 0) and (w / 2 - 3) or (-w / 2 + 3)
  P(h, "Chimney", V(3, 9, 3), F * CF(cx, 1.6 + H + 6.5, -D / 2 - 3), bc:Lerp(C(90, 60, 56), 0.3), M.Brick)
  P(h, "ChimneyCap", V(3.6, 0.5, 3.6), F * CF(cx, 1.6 + H + 11.2, -D / 2 - 3), C(110, 104, 100), M.Concrete)
  for _, o in { -0.8, 0.8 } do cyl(h, "ChimneyPot", 1, 1.4, F * CF(cx + o, 1.6 + H + 12.1, -D / 2 - 3), C(170, 96, 70), M.Brick) end
  local sm = emitter(h, "Smoke", F * CF(cx, 1.6 + H + 13, -D / 2 - 3), V(1, 0.2, 1)); sm:SetAttribute("On", i % 2 == 0)
  -- windows: ground floor one big bay beside the door, three upstairs
  win(h, F, -dx, 1.6 + 5.2, 5.2, 5, spec.lit ~= false and i % 2 == 0, false)
  for k = -1, 1 do win(h, F, k * (w / 3.2), 1.6 + 15, 3.2, 4.6, (i + k) % 3 == 0, i % 2 == 1 and C(40, 52, 60) or false) end
  -- door, fanlight, number, porch
  local py = 1.6
  P(h, "DoorTrim", V(4.7, 8, 0.4), F * CF(dx, py + 4, 0.12), TRIM, M.Wood)
  P(h, "Door", V(3.8, 7.1, 0.35), F * CF(dx, py + 3.55, 0.25), dc, M.Wood)
  for _, yy in { 1.9, 5.1 } do P(h, "DoorPanel", V(2.7, 2.3, 0.1), F * CF(dx, py + yy, 0.45), dc:Lerp(C(0, 0, 0), 0.18), M.Wood) end
  ball(h, "Knob", 0.36, F * CF(dx + 1.4, py + 3.5, 0.55), C(214, 176, 90), M.Metal)
  P(h, "LetterSlot", V(1.2, 0.22, 0.08), F * CF(dx, py + 3.3, 0.47), C(214, 176, 90), M.Metal)
  lit(litPane(h, V(3.4, 0.7, 0.2), F * CF(dx, py + 7.55, 0.25), WARM2)).Name = "Fanlight"
  local np = P(h, "Number", V(1.4, 0.8, 0.1), F * CF(dx + 3.3, py + 5.6, 0.2), C(30, 32, 40), M.Metal)
  label(gui(np, Enum.NormalId.Back, 60), tostring(spec.number or (10 + i * 2)), 0.5, 0.5, 0.9, 0.9, C(236, 228, 212), Enum.Font.GothamBold)
  local pw, pd = 9, 6
  P(h, "Porch", V(pw, py, pd), F * CF(dx, py / 2, pd / 2), C(142, 132, 122), M.WoodPlanks)
  for k = 1, 3 do P(h, "Step", V(4.6, py - k * 0.4, 1), F * CF(dx, (py - k * 0.4) / 2, pd + k - 0.5), C(128, 120, 114), M.Concrete) end
  for _, s in { -1, 1 } do
    P(h, "Post", V(0.6, 8, 0.6), F * CF(dx + s * (pw / 2 - 0.4), py + 4, pd - 0.4), TRIM, M.Wood)
    P(h, "RailTop", V(0.3, 0.25, pd - 0.6), F * CF(dx + s * (pw / 2 - 0.4), py + 2.7, pd / 2 - 0.2), TRIM, M.Wood)
    for z = 0.5, pd - 1.2, 0.75 do P(h, "Baluster", V(0.18, 2.5, 0.18), F * CF(dx + s * (pw / 2 - 0.4), py + 1.4, z), TRIM, M.Wood) end
    for _, o in { -1, 1 } do if not (s * o < 0 and false) then end end
  end
  for _, s in { -1, 1 } do   -- front rail either side of the steps
    local x0 = dx + s * 2.5; local x1 = dx + s * (pw / 2 - 0.4)
    P(h, "RailTop", V(math.abs(x1 - x0), 0.25, 0.3), F * CF((x0 + x1) / 2, py + 2.7, pd - 0.4), TRIM, M.Wood)
    for x = math.min(x0, x1) + 0.3, math.max(x0, x1) - 0.2, 0.75 do P(h, "Baluster", V(0.18, 2.5, 0.18), F * CF(x, py + 1.4, pd - 0.4), TRIM, M.Wood) end
  end
  Wd(h, "PorchRoof", V(pw + 1.2, 1.8, pd + 1), F * CF(dx, py + 8.9, pd / 2) * CFrame.Angles(0, math.pi, 0), rc, M.Slate)
  P(h, "PorchBeam", V(pw + 0.6, 0.5, 0.5), F * CF(dx, py + 7.8, pd - 0.4), TRIM, M.Wood)
  P(h, "PorchCeil", V(pw + 0.6, 0.2, pd), F * CF(dx, py + 8.05, pd / 2), TRIM, M.Wood)
  local pl = lit(P(h, "PorchLight", V(0.7, 0.9, 0.7), F * CF(dx - 2.9, py + 6.3, 0.5), WARM, M.Neon)); pl.CastShadow = false
  P(h, "PorchLightCap", V(0.9, 0.2, 0.9), F * CF(dx - 2.9, py + 6.85, 0.5), C(30, 30, 34), M.Metal)
  light(pl, C(255, 190, 120), 1.1, 16, true)
  local mat = P(h, "Doormat", V(3.2, 0.1, 1.7), F * CF(dx, py + 0.05, 1.3), C(120, 86, 60), M.Fabric)
  -- path to the pavement, yard dressing
  P(h, "Path", V(4, 0.12, 7.4), F * CF(dx, 0.34, pd + 3 + 3.7), C(150, 140, 130), M.Concrete)
  for _, s in { -1, 1 } do
    for k = 0, 3 do ball(h, "Hedge", 3.2, F * CF(-dx + s * 1.3 + (k - 1.5) * 2.5, 2.2, 1.9 + (k % 2) * 0.5), C(62, 98, 56):Lerp(C(120, 110, 50), rnd:NextNumber(0, 0.3)), M.Grass) end
  end
  for k = 0, 3 do ball(h, "HedgeLow", 2, F * CF(-dx + (k - 1.5) * 2.6, 1.2, 4), C(74, 110, 60), M.Grass) end
  return h, dx
end
local function lotFrame(cx, home) return CF(at(cx, home and 30 or -36, 0.3)) * CFrame.Angles(0, home and math.pi or 0, 0) end
local HX = { -82, -50, -18, 14, 46, 78 }
local dxs = {}
for i, x in HX do local _, dx = house(lotFrame(x, true), 24, i, { number = 8 + i * 2 }); dxs[i] = dx; task.wait() end
for i, x in { -84, -48, -12, 24, 60 } do house(lotFrame(x, false), 26, i + 6, { number = 9 + i * 2 }); task.wait() end

-- ===================== front boundaries: low brick walls, pickets, gates, mailboxes =====================
local fr = G("Fronts")
for i, x in HX do
  local gx = x - dxs[i]   -- world x of the path (F is turned 180 deg, so local +dx is world -dx)
  for _, seg in { { x - 15, gx - 2.4 }, { gx + 2.4, x + 15 } } do
    local len, mid = seg[2] - seg[1], (seg[1] + seg[2]) / 2
    if i == 2 or i == 5 then
      P(fr, "LowWall", V(len, 2.2, 1), CF(at(mid, 17.9, 1.4)), BRICK[i], M.Brick)
      P(fr, "WallCap", V(len + 0.2, 0.3, 1.3), CF(at(mid, 17.9, 2.65)), C(130, 124, 118), M.Concrete)
    else
      for _, yy in { 1.2, 2.5 } do P(fr, "PicketRail", V(len, 0.22, 0.16), CF(at(mid, 17.95, yy)), TRIM, M.Wood) end
      for px = seg[1] + 0.3, seg[2] - 0.2, 0.75 do P(fr, "Picket", V(0.42, 3, 0.14), CF(at(px, 17.8, 1.8)), TRIM, M.Wood) end
    end
  end
  for _, s in { -1, 1 } do P(fr, "GatePost", V(0.8, 3.6, 0.8), CF(at(gx + s * 2.4, 17.9, 2.1)), i % 3 == 2 and BRICK[i] or TRIM, i % 3 == 2 and M.Brick or M.Wood) end
  -- mailbox by the gate (four of six)
  if i ~= 3 and i ~= 6 then
    local mb = G("Mailbox", fr); local mx = gx + 3.6
    P(mb, "Post", V(0.4, 3.6, 0.4), CF(at(mx, 17, 2.1)), C(96, 74, 56), M.Wood)
    P(mb, "Box", V(1.1, 1, 2), CF(at(mx, 17, 4.3)), DOORS[i], M.Metal)
    cyl(mb, "Top", 1.1, 2, CF(at(mx, 17, 4.8)) * CFrame.Angles(rad(90), 0, 0), DOORS[i], M.Metal)
    P(mb, "Flag", V(0.1, 0.9, 0.35), CF(at(mx + 0.62, 16.6, 4.9)), C(196, 50, 44), M.Metal)
  end
end
spot("Gate3", HX[3] - dxs[3], 17.4)
task.wait()

-- ===================== yard and porch dressing (home side, near the lens) =====================
local dress = G("Dressing")
local function porchAt(i, lx, lz, y) return lotFrame(HX[i], true) * CF(dxs[i] + lx, (y or 1.6), lz) end
pumpkin(dress, porchAt(3, 3.2, 4.6), 1.5, true); pumpkin(dress, porchAt(3, -3.3, 4.8), 1.1, false); pumpkin(dress, porchAt(3, 2.2, 6.6, 1.2), 0.9, false)
pumpkin(dress, porchAt(4, -3.2, 4.6), 1.6, true); pumpkin(dress, porchAt(4, -2.2, 3.4), 1, true)
pumpkin(dress, porchAt(2, 3.3, 4.8), 1.3, true); pumpkin(dress, porchAt(5, 3.1, 4.6), 1.4, false); pumpkin(dress, porchAt(1, -3.2, 4.7), 1.2, true)
pumpkin(dress, CF(at(HX[4] - dxs[4] - 3, 17.9, 2.8)), 1, false)   -- one on the low wall cap? (picket lot: sits by the gate post)
for k = 0, 2 do   -- straw bales, lot 4
  local b = P(dress, "StrawBale", V(3.2, 1.6, 1.8), lotFrame(HX[4], true) * CF(-dxs[4] + 2 + (k % 2) * 0.6, 0.8 + (k == 2 and 1.6 or 0), 7.5 + (k == 1 and 2 or 0)) * CFrame.Angles(0, k * 0.3, 0), C(206, 172, 96), M.Fabric)
  for _, o in { -0.8, 0.8 } do P(dress, "BaleTwine", V(0.08, 1.64, 1.84), b.CFrame * CF(o, 0, 0), C(150, 110, 60)) end
end
do   -- porch swing, lot 3 (hangs on two chains; "Swing" model pivots at the beam)
  local sw = G("PorchSwing", dress); local cf = porchAt(3, -2.6, 2.6)
  P(sw, "Seat", V(3.4, 0.25, 1.4), cf * CF(0, 1.7, 0), TRIM, M.Wood); P(sw, "Back", V(3.4, 1.6, 0.2), cf * CF(0, 2.6, -0.6), TRIM, M.Wood)
  P(sw, "Cushion", V(3, 0.3, 1.1), cf * CF(0, 1.95, 0.05), C(170, 60, 50), M.Fabric)
  for _, s in { -1, 1 } do P(sw, "Chain", V(0.08, 4.6, 0.08), cf * CF(s * 1.6, 4.1, 0), C(60, 60, 64), M.Metal) end
  sw.WorldPivot = cf * CF(0, 6.4, 0)
end
do   -- rocking chair, lot 4
  local rc = G("RockingChair", dress); local cf = porchAt(4, 2.8, 2.8) * CFrame.Angles(0, rad(-20), 0)
  P(rc, "Seat", V(1.9, 0.2, 1.8), cf * CF(0, 1.5, 0), C(110, 78, 56), M.Wood); P(rc, "Back", V(1.9, 2.6, 0.2), cf * CF(0, 2.8, -0.85) * CFrame.Angles(rad(-8), 0, 0), C(110, 78, 56), M.Wood)
  for _, s in { -1, 1 } do P(rc, "Rocker", V(0.18, 0.2, 3), cf * CF(s * 0.85, 0.1, 0), C(96, 68, 50), M.Wood); P(rc, "Arm", V(0.2, 0.18, 1.8), cf * CF(s * 0.95, 2.2, 0), C(110, 78, 56), M.Wood)
    for _, zz in { -0.8, 0.8 } do P(rc, "Leg", V(0.18, 1.5, 0.18), cf * CF(s * 0.85, 0.8, zz), C(96, 68, 50), M.Wood) end end
end
do   -- watering can (lot 2 neighbour's job), rake x2, hose, sprinkler, bins
  local wc = G("WateringCan", dress); local cf = CF(at(HX[2] + 6, 24, 0.3))
  cyl(wc, "Body", 1.3, 1.5, cf * CF(0, 0.75, 0), C(70, 130, 120), M.Metal); P(wc, "Spout", V(0.25, 0.25, 1.8), cf * CF(0, 1.1, 1.2) * CFrame.Angles(rad(30), 0, 0), C(70, 130, 120), M.Metal)
  cyl(wc, "Rose", 0.6, 0.2, cf * CF(0, 1.65, 2) * CFrame.Angles(rad(60), 0, 0), C(60, 110, 104), M.Metal); P(wc, "Handle", V(0.16, 1.3, 0.16), cf * CF(0, 1.3, -0.85), C(60, 110, 104), M.Metal)
  for k, pos in { { HX[5] - 8, 23 }, { HX[5] - 6.4, 24.5 } } do
    local r = G("Rake", dress); local rcf = CF(at(pos[1], pos[2], 0.34)) * CFrame.Angles(0, k * 0.9, rad(k == 1 and 0 or 62))
    P(r, "Handle", V(5.6, 0.16, 0.16), rcf * CF(2.8, 0.08, 0), C(170, 130, 84), M.Wood); P(r, "Head", V(0.16, 0.1, 1.9), rcf * CF(0, 0.05, 0), C(196, 60, 44), M.Metal)
    for t = -4, 4 do P(r, "Tine", V(0.5, 0.05, 0.06), rcf * CF(-0.25, 0.03, t * 0.22), C(196, 60, 44), M.Metal) end
  end
  pile(HX[5] - 9, 25, 3.2); pile(HX[5] - 4, 21.5, 2.2); pile(HX[2] - 9, 22, 2.6); pile(HX[6] + 2, 24, 2.4)
  local sp = G("Sprinkler", dress); local scf = CF(at(HX[1] + 4, 23.5, 0.3))
  P(sp, "Base", V(1.4, 0.2, 0.5), scf * CF(0, 0.1, 0), C(60, 120, 70), M.Plastic); P(sp, "Arm", V(1.2, 0.14, 0.14), scf * CF(0, 0.45, 0), C(200, 200, 204), M.Metal)
  local hose = G("Hose", dress)
  for k = 0, 14 do local t = k / 14; P(hose, "HoseSeg", V(1.7, 0.22, 0.22), CF(at(HX[1] + 4 - t * 12, 23.5 + math.sin(t * 5) * 1.6 + t * 4, 0.42)) * CFrame.Angles(0, math.cos(t * 5) * 0.9 - 0.3, 0), C(60, 130, 80), M.Plastic) end
  for k, x in { HX[2] + 12.5, HX[2] + 14.3, HX[5] + 13 } do
    local b = G("WheelieBin", dress); local bcf = CF(at(x, 19.6, 0.3))
    P(b, "Body", V(1.6, 2.9, 1.7), bcf * CF(0, 1.7, 0), k == 2 and C(60, 90, 140) or C(50, 80, 60), M.Plastic); P(b, "Lid", V(1.8, 0.22, 1.9), bcf * CF(0, 3.25, 0) * CFrame.Angles(k == 3 and rad(-10) or 0, 0, 0), C(36, 40, 44), M.Plastic)
    for _, s in { -1, 1 } do cyl(b, "Wheel", 0.7, 0.2, bcf * CF(s * 0.75, 0.35, 0.7) * CFrame.Angles(0, 0, rad(90)), C(24, 24, 26), M.Rubber) end
  end
  local rb = P(dress, "RecyclingBox", V(1.8, 1, 1.3), CF(at(HX[2] + 10.6, 19.6, 0.8)), C(40, 110, 170), M.Plastic)
  for k = 1, 4 do cyl(dress, "Bottle", 0.3, 0.8, CF(at(HX[2] + 10.1 + k * 0.25, 19.5 + (k % 2) * 0.3, 1.5)), k % 2 == 0 and C(80, 140, 90) or C(180, 190, 196), M.Glass) end
end
do   -- bicycle on the lawn (lot 6), scooter (lot 3), basketball hoop (lot 5 drive), bird feeder (lot 2), shopping bags (lot 1 porch)
  local b = G("Bicycle", dress); local cf = CF(at(HX[6] - 6, 21.5, 0.3)) * CFrame.Angles(0, 0.5, rad(72))
  for _, o in { -1.5, 1.5 } do local w = cyl(b, "Wheel", 2.2, 0.16, cf * CF(o, 1.1, 0) * CFrame.Angles(rad(90), 0, 0), C(26, 26, 28), M.Rubber)
    cyl(b, "Rim", 1.7, 0.18, cf * CF(o, 1.1, 0) * CFrame.Angles(rad(90), 0, 0), C(190, 190, 196), M.Metal) end
  P(b, "TopTube", V(2.4, 0.16, 0.16), cf * CF(0, 2.1, 0), C(196, 50, 44), M.Metal); P(b, "DownTube", V(2.2, 0.16, 0.16), cf * CF(0.3, 1.55, 0) * CFrame.Angles(0, 0, rad(-32)), C(196, 50, 44), M.Metal)
  P(b, "SeatPost", V(0.14, 1.3, 0.14), cf * CF(-1, 1.9, 0), C(190, 190, 196), M.Metal); P(b, "Saddle", V(0.9, 0.2, 0.4), cf * CF(-1, 2.6, 0), C(30, 30, 32), M.Leather)
  P(b, "Bars", V(0.14, 0.14, 1.6), cf * CF(1.35, 2.7, 0), C(60, 60, 64), M.Metal); P(b, "Fork", V(0.14, 1.7, 0.14), cf * CF(1.42, 1.9, 0) * CFrame.Angles(0, 0, rad(-12)), C(190, 190, 196), M.Metal)
  local s = G("Scooter", dress); local scf = CF(at(HX[3] + 7, 20.5, 0.3)) * CFrame.Angles(0, -0.7, rad(80))
  P(s, "Deck", V(2.4, 0.14, 0.5), scf * CF(0, 0.4, 0), C(60, 170, 190), M.Metal); P(s, "Stem", V(0.14, 2.6, 0.14), scf * CF(1.1, 1.6, 0), C(190, 190, 196), M.Metal); P(s, "Bar", V(0.14, 0.14, 1.2), scf * CF(1.1, 2.9, 0), C(30, 30, 32), M.Rubber)
  for _, o in { -1.1, 1.2 } do cyl(s, "Wheel", 0.5, 0.2, scf * CF(o, 0.25, 0) * CFrame.Angles(rad(90), 0, 0), C(236, 120, 60), M.Rubber) end
  local hp = G("Hoop", dress); local hcf = CF(at(HX[5] + 11, 26, 0.3))
  P(hp, "Pole", V(0.5, 10.5, 0.5), hcf * CF(0, 5.25, 0), C(50, 50, 54), M.Metal); P(hp, "Board", V(4.4, 3, 0.2), hcf * CF(0, 10.6, -0.5), C(236, 232, 224), M.SmoothPlastic)
  P(hp, "Square", V(1.6, 1.1, 0.05), hcf * CF(0, 10.2, -0.62), C(196, 50, 44)); for k = 0, 11 do P(hp, "Rim", V(0.42, 0.1, 0.1), hcf * CF(0, 9.5, -1.5) * CFrame.Angles(0, k * 0.5236, 0) * CF(0, 0, 0.78), C(226, 96, 40), M.Metal) end
  local bf = G("BirdFeeder", dress); local fcf = CF(at(HX[2] - 4, 23, 0.3))
  P(bf, "Pole", V(0.24, 5.4, 0.24), fcf * CF(0, 2.7, 0), C(50, 50, 54), M.Metal); P(bf, "Tray", V(1.6, 0.14, 1.6), fcf * CF(0, 5.3, 0), C(150, 110, 76), M.Wood)
  Wd(bf, "RoofA", V(1.9, 0.7, 1), fcf * CF(0, 6.6, 0.5), C(120, 60, 50), M.Wood); Wd(bf, "RoofB", V(1.9, 0.7, 1), fcf * CF(0, 6.6, -0.5) * CFrame.Angles(0, math.pi, 0), C(120, 60, 50), M.Wood)
  for _, sx in { -0.7, 0.7 } do P(bf, "Stud", V(0.12, 1, 0.12), fcf * CF(sx, 5.85, 0), C(150, 110, 76), M.Wood) end
  for k = 0, 1 do local bag = P(dress, "ShoppingBag", V(1.3, 1.6, 0.8), porchAt(1, 2.4 + k * 1.5, 3.4 - k * 0.5, 1.6 + 0.8) * CFrame.Angles(0, k * 0.5, 0), k == 0 and C(196, 160, 110) or C(210, 200, 180), M.Fabric)
    P(dress, "BagHandle", V(0.7, 0.5, 0.06), bag.CFrame * CF(0, 1, 0), C(120, 96, 70), M.Fabric) end
  cyl(dress, "Baguette", 0.26, 1.8, porchAt(1, 2.4, 3.4, 1.6 + 1.9) * CFrame.Angles(0, 0, rad(14)), C(214, 160, 96), M.Fabric)
end
-- bunting for the fair between the lamp posts' side of the street, and the yard sign
do
  local b = G("Bunting", dress)
  for seg = 0, 2 do
    local x0, x1 = -44 + seg * 32, -12 + seg * 32
    for k = 0, 15 do local t = k / 15; local x = x0 + (x1 - x0) * t; local y = 12.4 - math.sin(t * math.pi) * 1.6
      local f = Wd(b, "Flag", V(0.06, 1.3, 1.1), CF(at(x, 18, y)) * CFrame.Angles(0, rad(90), 0) * CFrame.Angles(rad(180), 0, 0), LEAFC[k % #LEAFC + 1], M.Fabric); f.CastShadow = false
      if k < 15 then P(b, "Line", V(2.2, 0.05, 0.05), CF(at(x + (x1 - x0) / 30, 18, y + 0.62)), C(40, 40, 44)) end
    end
  end
  local ys = G("FairSign", dress); local cf = CF(at(HX[4] + 7, 20.2, 0.3)) * CFrame.Angles(0, math.pi - 0.25, 0)
  for _, s in { -1, 1 } do P(ys, "Stake", V(0.24, 3.4, 0.24), cf * CF(s * 1.9, 1.7, 0), C(150, 116, 80), M.Wood) end
  local board = P(ys, "Board", V(4.6, 2.4, 0.2), cf * CF(0, 2.6, 0), C(236, 224, 196), M.Wood)
  local g = gui(board, Enum.NormalId.Front, 50); label(g, "HARVEST FAIR", 0.5, 0.3, 0.92, 0.42, C(170, 70, 30), Enum.Font.GothamBlack); label(g, "SAT OCT 29", 0.5, 0.72, 0.8, 0.3, C(60, 50, 44), Enum.Font.GothamBold)
end
task.wait()

-- ===================== street furniture =====================
local furn = G("Furniture")
local function lamp(x, z, face)
  local l = G("StreetLamp", furn); local cf = CF(at(x, z, 0.6)) * CFrame.Angles(0, face, 0)
  cyl(l, "Base", 1.1, 1.6, cf * CF(0, 0.8, 0), C(36, 40, 44), M.Metal); cyl(l, "Pole", 0.5, 15, cf * CF(0, 8.5, 0), C(36, 40, 44), M.Metal)
  P(l, "Arm", V(0.3, 0.3, 4), cf * CF(0, 15.8, 1.8), C(36, 40, 44), M.Metal); P(l, "Hood", V(1.3, 0.4, 2.2), cf * CF(0, 15.6, 3.4), C(36, 40, 44), M.Metal)
  local b = lit(P(l, "LampGlow", V(0.9, 0.25, 1.7), cf * CF(0, 15.35, 3.4), C(255, 206, 140), M.Neon)); b.CastShadow = false
  local s = Instance.new("SpotLight"); s.Face = Enum.NormalId.Bottom; s.Angle = 110; s.Range = 34; s.Brightness = 1.6; s.Color = C(255, 196, 130); s.Shadows = true; s.Parent = b
  for k = 1, 2 do local m = P(l, "Moth", V(0.16, 0.05, 0.2), cf * CF(k - 1.5, 14.6, 3.4), C(220, 214, 200)); m.CastShadow = false; m:SetAttribute("Home", m.Position) end
  return l
end
lamp(-66, 9.9, math.pi); lamp(0, 9.9, math.pi); lamp(66, 9.9, math.pi); lamp(-30, -17.2, 0); lamp(40, -17.2, 0)
-- utility poles with wires on the far side; five birds on the wire above x -8..4
local poles = {}
for _, x in { -100, -58, -16, 26, 68, 108 } do
  local p = G("UtilityPole", furn); local cf = CF(at(x, -22.8, 0.3))
  cyl(p, "Pole", 0.9, 26, cf * CF(0, 13, 0), C(86, 66, 52), M.Wood); P(p, "CrossArm", V(0.4, 0.4, 5), cf * CF(0, 23.5, 0), C(86, 66, 52), M.Wood)
  P(p, "Transformer", V(1.4, 2.2, 1.4), cf * CF(0, 19, 0.9), C(110, 114, 118), M.Metal)
  for _, o in { -2, 0, 2 } do cyl(p, "Insulator", 0.3, 0.5, cf * CF(0, 24, o), C(200, 204, 200), M.Glass) end
  table.insert(poles, x)
end
for i = 1, #poles - 1 do for _, o in { -2, 0, 2 } do
  local x0, x1 = poles[i], poles[i + 1]
  for k = 0, 5 do local t0, t1 = k / 6, (k + 1) / 6
    local a, b = at(x0 + (x1 - x0) * t0, -22.8 + o, 24.55 - math.sin(t0 * math.pi) * 1.5), at(x0 + (x1 - x0) * t1, -22.8 + o, 24.55 - math.sin(t1 * math.pi) * 1.5)
    local w = P(furn, "Wire", V(0.07, 0.07, (b - a).Magnitude), CFrame.lookAt((a + b) / 2, b), C(20, 20, 24)); w.CastShadow = false
  end
end end
for k = 0, 4 do
  local t = (26 + (-8 + k * 2.6) - poles[3]) / (poles[4] - poles[3]) - 0.6
  local bx = -8 + k * 2.6; local tt = (bx - poles[3]) / (poles[4] - poles[3])
  local bird = G("Bird", furn); local cf = CF(at(bx, -20.8, 24.55 - math.sin(tt * math.pi) * 1.5 + 0.28)) * CFrame.Angles(0, rnd:NextNumber(-0.4, 0.4), 0)
  local body = ball(bird, "Body", 0.5, cf, C(34, 34, 40)); body.Size = V(0.42, 0.42, 0.7); ball(bird, "Head", 0.3, cf * CF(0, 0.26, -0.26), C(34, 34, 40))
  P(bird, "Beak", V(0.08, 0.08, 0.2), cf * CF(0, 0.24, -0.46), C(214, 160, 60)); P(bird, "Tail", V(0.24, 0.05, 0.4), cf * CF(0, -0.02, 0.5), C(28, 28, 34))
  for _, s in { -1, 1 } do local wg = P(bird, "Wing", V(0.06, 0.3, 0.5), cf * CF(s * 0.22, 0.02, 0.04), C(28, 28, 34)); wg:SetAttribute("Side", s) end
  bird:SetAttribute("Home", cf.Position); bird.WorldPivot = cf
end
do   -- hydrant, stop sign, slow-children sign, street-name sign
  local h = G("Hydrant", furn); local cf = CF(at(-24, 9.9, 0.3))
  cyl(h, "Body", 0.9, 1.9, cf * CF(0, 0.95, 0), C(196, 50, 44), M.Metal); ball(h, "Cap", 0.95, cf * CF(0, 1.95, 0), C(196, 50, 44), M.Metal)
  cyl(h, "Nut", 0.3, 0.3, cf * CF(0, 2.5, 0), C(214, 176, 90), M.Metal)
  for _, s in { -1, 1 } do cyl(h, "Outlet", 0.5, 0.5, cf * CF(s * 0.6, 1.3, 0) * CFrame.Angles(0, 0, rad(90)), C(214, 176, 90), M.Metal) end
  cyl(h, "Foot", 1.3, 0.2, cf * CF(0, 0.1, 0), C(170, 40, 36), M.Metal)
  local st = G("StopSign", furn); local scf = CF(at(-97, 10, 0.3)) * CFrame.Angles(0, rad(90), 0)
  cyl(st, "Pole", 0.3, 9, scf * CF(0, 4.5, 0), C(150, 152, 156), M.Metal)
  local face = cyl(st, "Face", 3, 0.16, scf * CF(0, 8.4, 0.2) * CFrame.Angles(rad(90), 0, 0), C(190, 40, 40), M.SmoothPlastic)
  local sb = P(st, "FaceText", V(2.6, 1.2, 0.05), scf * CF(0, 8.4, 0.3), C(190, 40, 40)); label(gui(sb, Enum.NormalId.Back, 60), "STOP", 0.5, 0.5, 0.95, 0.9, C(240, 236, 228), Enum.Font.GothamBlack)
  local nm = P(st, "StreetName", V(4.6, 0.9, 0.12), scf * CF(0, 10.2, 0) * CFrame.Angles(0, rad(90), 0), C(40, 96, 70), M.Metal)
  for _, f in { Enum.NormalId.Front, Enum.NormalId.Back } do label(gui(nm, f, 60), "MAPLE ROW", 0.5, 0.5, 0.92, 0.8, C(240, 236, 228), Enum.Font.GothamBold) end
  local sl = G("SlowSign", furn); local lcf = CF(at(44, 9.9, 0.3)) * CFrame.Angles(0, rad(-90), 0)
  cyl(sl, "Pole", 0.3, 8, lcf * CF(0, 4, 0), C(150, 152, 156), M.Metal)
  local d = P(sl, "Diamond", V(3, 3, 0.14), lcf * CF(0, 7.4, 0.2) * CFrame.Angles(0, 0, rad(45)), C(236, 190, 50), M.SmoothPlastic)
  local tb = P(sl, "Text", V(2.6, 1.8, 0.05), lcf * CF(0, 7.4, 0.3), C(236, 190, 50)); local g = gui(tb, Enum.NormalId.Back, 60)
  label(g, "SLOW", 0.5, 0.28, 0.9, 0.46, C(24, 24, 28), Enum.Font.GothamBlack); label(g, "CHILDREN", 0.5, 0.74, 0.98, 0.36, C(24, 24, 28), Enum.Font.GothamBold)
end
-- three parked cars (part-built, far side and one near the +X end: never close to the lens)
local function parked(x, z, col, face)
  local c = G("ParkedCar", furn); local cf = CF(at(x, z, 0.36)) * CFrame.Angles(0, face, 0)
  P(c, "Lower", V(14, 2.2, 6), cf * CF(0, 1.9, 0), col, M.SmoothPlastic).Reflectance = 0.08
  P(c, "Cabin", V(7.4, 2, 5.4), cf * CF(-0.6, 3.95, 0), col, M.SmoothPlastic)
  local gl = P(c, "Glass", V(7.5, 1.5, 5.5), cf * CF(-0.6, 3.95, 0), C(60, 70, 96), M.Glass); gl.Reflectance = 0.3
  P(c, "Roof", V(6.8, 0.25, 5.5), cf * CF(-0.6, 5, 0), col, M.SmoothPlastic)
  for _, sx in { -4.4, 4.4 } do for _, sz in { -1, 1 } do cyl(c, "Wheel", 2.1, 0.8, cf * CF(sx, 1.05, sz * 2.75) * CFrame.Angles(rad(90), 0, 0), C(24, 24, 26), M.Rubber)
    cyl(c, "Hub", 1.2, 0.84, cf * CF(sx, 1.05, sz * 2.75) * CFrame.Angles(rad(90), 0, 0), C(180, 182, 188), M.Metal) end end
  for _, s in { -1, 1 } do P(c, "Bumper", V(0.5, 0.6, 6.2), cf * CF(s * 7.1, 1.1, 0), C(180, 182, 188), M.Metal)
    for _, sz in { -2.1, 2.1 } do P(c, "Lamp", V(0.2, 0.6, 1.1), cf * CF(s * 7.02, 2.2, sz), s > 0 and C(236, 228, 200) or C(150, 30, 30)) end end
end
parked(-40, -13, C(150, 50, 44), 0); parked(52, -13, C(196, 186, 160), math.pi); parked(96, 5.4, C(70, 80, 110), 0)
task.wait()

-- ===================== -X end: junction + corner shop; +X end: hill + church =====================
do
  local s = G("CornerShop", root); local F = CF(at(-140, 20, 0.3)) * CFrame.Angles(0, rad(-90), 0)   -- front faces +X (toward the street)
  P(s, "Body", V(34, 16, 22), F * CF(0, 8, -11), C(160, 96, 74), M.Brick); P(s, "Parapet", V(35, 1.2, 23), F * CF(0, 16.6, -11), C(120, 110, 104), M.Concrete)
  lit(litPane(s, V(12, 7, 0.3), F * CF(-8, 5.2, 0.1), C(170, 110, 60))).Name = "ShopWindow"; lit(litPane(s, V(12, 7, 0.3), F * CF(8, 5.2, 0.1), C(170, 110, 60))).Name = "ShopWindow"
  P(s, "Door", V(3.6, 7.4, 0.3), F * CF(0, 3.7, 0.15), C(40, 78, 70), M.Wood)
  local aw = Wd(s, "Awning", V(32, 2.2, 4.4), F * CF(0, 10.6, 2.2) * CFrame.Angles(0, math.pi, 0), C(170, 50, 44), M.Fabric)
  local sg = P(s, "Sign", V(20, 2.8, 0.4), F * CF(0, 13.6, 0.2), C(40, 46, 60), M.Wood); label(gui(sg, Enum.NormalId.Front, 30), "MAPLE CORNER SHOP", 0.5, 0.5, 0.94, 0.7, C(255, 220, 150), Enum.Font.GothamBlack)
  local op = P(s, "Open", V(3, 1.3, 0.2), F * CF(3.6, 6.2, 0.3), C(30, 20, 20)); op.Material = M.Neon; op.Color = C(120, 30, 30)
  label(gui(op, Enum.NormalId.Front, 50), "OPEN", 0.5, 0.5, 0.9, 0.8, C(255, 120, 90), Enum.Font.GothamBlack)
  for k = 0, 3 do P(s, "Crate", V(2.4, 1.4, 1.8), F * CF(-13 + k * 2.6, 0.7, 2.4), C(150, 116, 80), M.WoodPlanks); for j = 0, 2 do ball(s, "Fruit", 0.7, F * CF(-13.6 + k * 2.6 + j * 0.7, 1.6, 2.4), LEAFC[(k + j) % #LEAFC + 1]) end end
  -- low sun glow behind the shop: a big soft card, never in a close shot
  for k = 0, 3 do P(root, "FarHouse", V(26, 18 + k * 3, 20), CF(at(-150 - k * 8, -44 - k * 30, 9 + k * 1.5)), BRICK[k + 1]:Lerp(C(60, 50, 70), 0.5), M.Brick) end
  -- +X: hill, church with spire
  local hill = ball(root, "Hill", 240, CF(at(250, 60, -78)), C(70, 96, 62), M.Grass); hill.Size = V(300, 200, 420)
  local ch = G("Church", root); local cc = CF(at(176, 40, 20))
  P(ch, "Nave", V(26, 22, 44), cc * CF(0, 11, 0), C(150, 140, 132), M.Brick); for _, sgn in { -1, 1 } do Wd(ch, "Roof", V(44, 12, 13.6), cc * CF(sgn * 6.8, 28, 0) * CFrame.Angles(0, sgn * rad(90), 0), C(60, 60, 70), M.Slate) end
  P(ch, "Tower", V(12, 46, 12), cc * CF(0, 23, -26), C(150, 140, 132), M.Brick)
  for k = 0, 5 do P(ch, "Spire", V(11 - k * 1.8, 5, 11 - k * 1.8), cc * CF(0, 48.5 + k * 5, -26), C(60, 60, 70), M.Slate) end
  for _, yy in { 20, 36 } do lit(litPane(ch, V(0.3, 5, 2.4), cc * CF(-6.1, yy, -26), C(170, 120, 60))) end
  for k = 0, 5 do maple(130 + k * 9, 44 + (k % 2) * 14, 1.1 + (k % 3) * 0.15, trees) end
end
task.wait()

-- ===================== behind the home row: gardens, fences, flats, water tower =====================
do
  local bk = G("Backdrop", root)
  P(bk, "BackFence", V(220, 5.5, 0.4), CF(at(0, 62, 3)), C(120, 96, 76), M.WoodPlanks)
  for x = -104, 104, 16 do P(bk, "FencePost", V(0.6, 6, 0.6), CF(at(x, 62, 3.2)), C(100, 80, 64), M.Wood) end
  for k = 0, 7 do maple(-96 + k * 27, 70 + (k % 2) * 6, 1.15 + (k % 3) * 0.2, bk) end
  for k = 0, 4 do   -- blocks of flats, lit windows in a grid
    local w, hgt, x = 40, 44 + (k % 3) * 14, -110 + k * 54
    local f = P(bk, "Flats", V(w, hgt, 22), CF(at(x, 112 + (k % 2) * 18, hgt / 2)), C(96, 88, 104):Lerp(C(120, 96, 90), k * 0.2), M.Concrete)
    for fy = 8, hgt - 6, 7 do for fx = -w / 2 + 5, w / 2 - 5, 7 do
      local on = rnd:NextNumber() < 0.45
      local p = P(bk, on and "LitPane" or "DarkPane", V(3.4, 3.6, 0.3), CF(at(x + fx, 112 + (k % 2) * 18 - 11.1, fy)), on and C(170, 110, 56) or C(44, 46, 66), on and M.Neon or M.Glass); p.CastShadow = false
      if on then lit(p) end
    end end
    P(bk, "RoofBox", V(8, 4, 8), CF(at(x - 8, 112 + (k % 2) * 18, hgt + 2)), C(70, 66, 76), M.Concrete)
  end
  local wt = G("WaterTower", bk); local wc = CF(at(70, 96, 0.3))
  for a = 0, 3 do local ang = a * 1.5708 + 0.785; P(wt, "Leg", V(1, 52, 1), wc * CF(math.cos(ang) * 7, 26, math.sin(ang) * 7) * CFrame.Angles(math.sin(ang) * 0.06, 0, -math.cos(ang) * 0.06), C(110, 112, 118), M.Metal) end
  for _, yy in { 16, 34 } do for a = 0, 3 do local ang = a * 1.5708; P(wt, "Brace", V(10.5, 0.5, 0.5), wc * CF(math.cos(ang) * 5, yy, math.sin(ang) * 5) * CFrame.Angles(0, -ang + 1.5708, 0), C(110, 112, 118), M.Metal) end end
  cyl(wt, "Tank", 22, 14, wc * CF(0, 59, 0), C(196, 200, 204), M.Metal); cyl(wt, "Band", 22.4, 1, wc * CF(0, 56, 0), C(60, 120, 130), M.Metal)
  ball(wt, "Cap", 21, wc * CF(0, 66, 0), C(180, 184, 190), M.Metal).Size = V(21.6, 8, 21.6)
  local wl = P(wt, "Name", V(13, 4, 0.2), wc * CF(0, 60.5, -11.05), C(196, 200, 204)); wl.Transparency = 1; label(gui(wl, Enum.NormalId.Front, 20), "MAPLE", 0.5, 0.5, 0.95, 0.9, C(60, 80, 90), Enum.Font.GothamBlack)
  -- far side back row: rooftops and trees so the car windows and s23's far side are full
  for k = 0, 6 do
    local x = -100 + k * 34
    P(bk, "BackHouse", V(24, 16, 16), CF(at(x, -74, 8)), BRICK[k % #BRICK + 1]:Lerp(C(70, 60, 80), 0.35), M.Brick)
    for _, s in { -1, 1 } do Wd(bk, "BackRoof", V(26, 7, 9), CF(at(x, -74 + s * 4.5, 19.5)) * CFrame.Angles(0, s > 0 and math.pi or 0, 0), ROOF[k % #ROOF + 1], M.Slate) end
    lit(litPane(bk, V(3, 3.4, 0.3), CF(at(x + 5, -65.9, 9)), WARM2))
    maple(x + 17, -66, 1.2, bk)
  end
end

-- ===================== story spots =====================
-- s1-s3 / s23-s33 play in front of lots 3 and 4, in the tree gap at x -11.
spot("MiaRoad", -6, 4, 0.36); spot("EliPavement", -16, 14.4); spot("EliGrab", -7.5, 5.2, 0.36)
spot("BallStart", -9, 17.2); spot("BallRoad", -5, 3.4, 0.36)
spot("CarStart", -96, 4, 0.36); spot("CarStop", -19, 4, 0.36); spot("CarExit", 110, 4, 0.36)
spot("HomeGate", HX[3] - dxs[3], 17.4); spot("HomeDoor", HX[3] - dxs[3], 28.4, 1.9)
spot("LensRoad", -8, -6, 0.36); spot("LensEastEnd", 60, 2, 0.36)
-- painted trim is smooth: this place's Wood grain is too loud on white
for _, d in root:GetDescendants() do if d:IsA("BasePart") and d.Material == M.Wood and d.Color == TRIM then d.Material = M.SmoothPlastic end end
root:SetAttribute("Origin", O)
local n = 0; for _, d in root:GetDescendants() do if d:IsA("BasePart") then n += 1 end end
return "SetMapleRow built: " .. n .. " parts, " .. order .. " lights with an Order"

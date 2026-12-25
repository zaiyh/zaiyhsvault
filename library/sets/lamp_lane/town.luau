-- The rest of the town (Streetlight, 2026-12-24). Run after terrain.luau, build.luau and landscape.luau.
-- zaiyh on the v2 layout: "The town looks a lot better however this is a world not a set". Lamp Lane was the only
-- built thing in the valley. This adds the town it belongs to: Mill Row (a second lane east of Lamp Lane, joined by
-- two footpaths), a church on the east hill, a farm north-east, a watermill on the stream, and the old town's square
-- made real (fountain, market stalls, lit lamps). EVERY house has its own streetlight: that is the story's rule.
local O = Vector3.new(52000, 2, 0)
local set = workspace:FindFirstChild("SetLampLane"); assert(set, "run build.luau first")
local o0 = set:FindFirstChild("Town"); if o0 then o0:Destroy() end
local root = set
-- @helpers
local A = CFrame.Angles
local T, Mt = workspace.Terrain, Enum.Material
local kit = game.ServerStorage.SetKit
local town = G("Town")
local function blk(x0, x1, z0, z1, mat) T:FillBlock(CFrame.new(O + V((x0 + x1) / 2, -4, (z0 + z1) / 2)), V(x1 - x0, 4, z1 - z0), mat) end
local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Include; rp.FilterDescendantsInstances = { T }
local function gy(x, z) local r = workspace:Raycast(O + V(x, 500, z), V(0, -800, 0), rp); return r and (r.Position.Y - O.Y) or 0 end
local slate, iron, stone, woodDark = C(52, 56, 66), C(30, 30, 34), C(150, 144, 132), C(58, 40, 28)
local warmPane, dimPane = C(214, 132, 52), C(120, 76, 40)
local cols = { C(124, 62, 48), C(196, 184, 160), C(134, 74, 54), C(170, 182, 176), C(140, 84, 60), C(184, 176, 190), C(110, 58, 46) }
-- roads first (terrain), everything else is seated afterwards at the measured height (roads do not change it)
blk(104, 116, -12, 212, Mt.Cobblestone)                 -- Mill Row
blk(8, 104, 48, 52, Mt.Ground); blk(8, 104, 156, 160, Mt.Ground)   -- two footpaths joining the lanes
blk(116, 172, 96, 100, Mt.Ground)                        -- path up to the church
blk(116, 150, 208, 212, Mt.Ground)                       -- track to the farm
blk(84, 136, -12, 212, Mt.LeafyGrass); blk(104, 116, -12, 212, Mt.Cobblestone)
task.wait()

local function lampPost(parent, x, z, lit)
  local y = gy(x, z)
  cyl(parent, "Post", 0.42, 12, CF(at(x, z, y + 6)), iron, M.Metal)
  P(parent, "Head", V(1.7, 2.2, 1.7), CF(at(x, z, y + 13)), C(255, 232, 190), M.Glass).Transparency = 0.55
  P(parent, "Cap", V(2.2, 0.4, 2.2), CF(at(x, z, y + 14.3)), iron, M.Metal)
  local g = ball(parent, "Glow", 0.95, CF(at(x, z, y + 13)), C(255, 196, 110), M.Neon); g.CastShadow = false
  if lit ~= false then local l = light(g, C(255, 190, 112), 0.9, 24); l.Name = "Light" end
  return g
end
-- a mid-distance cottage facing the lane on its side s (front toward -s): body, gable roof, chimney, lit windows, door, garden wall
local function cottage(name, x, z, s, w, h, col, mat)
  local m = G(name, town)
  local y = gy(x, z) - 0.6
  local d = 13
  local b = CF(at(x, z, y))
  P(m, "Body", V(d, h, w), b * CF(0, h / 2, 0), col, mat or M.Brick)
  P(m, "Plinth", V(d + 0.5, 1.6, w + 0.5), b * CF(0, 0.8, 0), C(96, 92, 88), M.Slate)
  local rise = 6
  local len = math.sqrt((d / 2) ^ 2 + rise ^ 2) + 1.2
  local ang = math.atan2(rise, d / 2)
  P(m, "RoofA", V(len, 0.6, w + 1.6), b * CF(-d / 4, h + rise / 2 + 0.2, 0) * A(0, 0, ang), slate, M.Slate)
  P(m, "RoofB", V(len, 0.6, w + 1.6), b * CF(d / 4, h + rise / 2 + 0.2, 0) * A(0, 0, -ang), slate, M.Slate)
  for _, e in { -1, 1 } do for k = 0, 2 do P(m, "Gable", V(d * (1 - (k + 1) / 4), 1.5, 0.7), b * CF(0, h + 0.75 + k * 1.5, e * (w / 2 - 0.35)), col, mat or M.Brick) end end
  P(m, "Chimney", V(2.2, 6, 2.2), b * CF(0, h + 6, w / 2 - 2), C(92, 60, 50), M.Brick)
  local fx = -s * (d / 2 + 0.08)
  for i, wn in { { -w / 4, 5.4, 1 }, { w / 4, 5.4, 2 }, { -w / 4, h - 4, 3 }, { w / 4, h - 4, 4 } } do
    if not (i == 1) then
      local lit = (i + math.floor(z)) % 3
      if lit ~= 0 then local pn = litPane(m, V(0.14, 3.4, 3), b * CF(fx, wn[2], wn[1]), lit == 1 and warmPane or dimPane); pn.Name = "Pane"
      else P(m, "PaneDark", V(0.14, 3.4, 3), b * CF(fx, wn[2], wn[1]), C(24, 30, 44), M.Glass) end
      P(m, "Sill", V(0.7, 0.35, 3.8), b * CF(fx - s * 0.2, wn[2] - 1.9, wn[1]), stone, M.Slate)
    end
  end
  P(m, "Door", V(0.3, 6.4, 3.2), b * CF(fx, 3.8, -w / 4), cols[(math.floor(z) % #cols) + 1]:Lerp(C(20, 40, 50), 0.5), M.Wood)
  P(m, "Step", V(1.6, 0.5, 4.2), b * CF(fx - s * 0.8, 0.8, -w / 4), stone, M.Slate)
  -- garden wall with a gate gap, and this house's own streetlight at the gate
  local wx = x - s * 14
  for _, sg in { { z - 17, z - w / 4 - 2.4 }, { z - w / 4 + 2.4, z + 17 } } do
    P(m, "Wall", V(1.3, 2.6, sg[2] - sg[1]), CF(at(wx, (sg[1] + sg[2]) / 2, y + 1.9)), C(128, 124, 114), M.Cobblestone)
  end
  lampPost(m, x - s * 16.4, z + 3.6)
  return m
end
-- Mill Row: nine houses, both sides, staggered
for i = 0, 4 do
  cottage("Mill_" .. (1 + i * 2), 110 - 30, 14 + i * 40, -1, 16, 17 + (i % 2) * 3, cols[i % #cols + 1], (i % 2 == 0) and M.Plaster or M.Brick)
  if i < 4 then cottage("Mill_" .. (2 + i * 2), 110 + 30, 34 + i * 40, 1, 16, 16 + (i % 3) * 2, cols[(i + 3) % #cols + 1], (i % 2 == 1) and M.Plaster or M.Brick) end
  task.wait()
end
-- the church on the east hill: nave, tower with a lit window, lych wall, graves
do
  local c = G("Church", town)
  local x, z = 182, 98
  local y = gy(x, z) - 1.5
  local b = CF(at(x, z, y))
  P(c, "Nave", V(40, 20, 18), b * CF(6, 10, 0), C(140, 134, 124), M.Cobblestone)
  local ang = math.atan2(9, 9)
  P(c, "RoofA", V(41, 0.7, 14.5), b * CF(6, 24.6, -4.6) * A(ang, 0, 0), slate, M.Slate)
  P(c, "RoofB", V(41, 0.7, 14.5), b * CF(6, 24.6, 4.6) * A(-ang, 0, 0), slate, M.Slate)
  P(c, "GableFill", V(40, 4.5, 9), b * CF(6, 22.2, 0), C(140, 134, 124), M.Cobblestone)
  P(c, "Tower", V(13, 46, 13), b * CF(-18, 23, 0), C(128, 122, 112), M.Cobblestone)
  P(c, "TowerBand", V(14.4, 1.4, 14.4), b * CF(-18, 34, 0), stone, M.Slate)
  P(c, "Spire1", V(11, 8, 11), b * CF(-18, 50, 0), slate, M.Slate)
  P(c, "Spire2", V(7, 9, 7), b * CF(-18, 58, 0), slate, M.Slate)
  P(c, "Spire3", V(3, 11, 3), b * CF(-18, 67, 0), slate, M.Slate)
  for _, e in { -1, 1 } do
    for k = 0, 3 do local pn = litPane(c, V(2.6, 9, 0.2), b * CF(-6 + k * 8, 10, e * 9.1), (k % 2 == 0) and C(190, 120, 70) or C(110, 120, 170)); pn.Name = "Glass" end
  end
  local tw = litPane(c, V(0.2, 6, 3), b * CF(-24.6, 38, 0), warmPane); tw.Name = "BellLight"
  P(c, "Door", V(0.3, 9, 5), b * CF(-24.6, 4.5, 0), woodDark, M.Wood)
  for k = 0, 10 do
    local gx, gz = x - 40 + (k % 4) * 6 + rnd:NextNumber(-1, 1), z + 16 + math.floor(k / 4) * 6
    local yy = gy(gx, gz)
    P(c, "Grave", V(0.6, 2.6 + (k % 3) * 0.5, 1.8), CF(at(gx, gz, yy + 1.2)) * A(0, 0, rad(rnd:NextNumber(-6, 6))), C(150, 148, 140), M.Slate)
  end
  lampPost(c, x - 30, z - 4)
end
task.wait()
-- the farm: barn, farmhouse, a fenced field in rows, hay
do
  local f = G("Farm", town)
  local x, z = 166, 236
  local y = gy(x, z) - 1
  local b = CF(at(x, z, y))
  P(f, "Barn", V(26, 16, 18), b * CF(0, 8, 0), C(120, 50, 44), M.WoodPlanks)
  local ang = math.atan2(8, 9)
  P(f, "BarnRoofA", V(27.6, 0.7, 13), b * CF(0, 19.6, -4.6) * A(ang, 0, 0), C(70, 60, 56), M.Slate)
  P(f, "BarnRoofB", V(27.6, 0.7, 13), b * CF(0, 19.6, 4.6) * A(-ang, 0, 0), C(70, 60, 56), M.Slate)
  P(f, "BarnGable", V(26, 4, 9), b * CF(0, 18, 0), C(120, 50, 44), M.WoodPlanks)
  P(f, "BarnDoor", V(0.3, 10, 8), b * CF(-13.1, 5, 0), C(226, 220, 204), M.WoodPlanks)
  local lp = litPane(f, V(0.2, 2.4, 2.4), b * CF(-13.1, 13, 0), warmPane); lp.Name = "LoftLight"
  for k = 0, 5 do cyl(f, "Hay", 3.4, 3, CF(at(x - 22 - (k % 3) * 4, z + 12 + math.floor(k / 3) * 4, gy(x - 22, z + 12) + 1.7)) * A(0, 0, rad(90)), C(196, 164, 90), M.Fabric) end
  for r = 0, 6 do
    for q = 0, 9 do
      local px, pz = x - 60 + q * 4.4, z - 34 + r * 4
      if q % 3 ~= 2 then ball(f, "Crop", 1.1, CF(at(px, pz, gy(px, pz) + 0.4)), C(84 + (r % 2) * 20, 130, 70), M.Fabric) end
    end
    task.wait()
  end
  for k = 0, 11 do
    local px = x - 64 + k * 4.4
    P(f, "FencePost", V(0.5, 3, 0.5), CF(at(px, z - 38, gy(px, z - 38) + 1.5)), woodDark, M.Wood)
    P(f, "FenceRail", V(4.4, 0.3, 0.2), CF(at(px + 2.2, z - 38, gy(px, z - 38) + 2.2)), woodDark, M.Wood)
  end
  cottage("FarmHouse", x - 34, z + 2, -1, 16, 17, cols[2], M.Plaster)
end
task.wait()
-- the watermill on the stream, east of the bridge: its wheel is a Model "Wheel" (shot code turns it)
do
  local ml = G("Mill", town)
  local x, z = 66, 2
  local b = CF(at(x, z, gy(x, z) - 0.6))
  P(ml, "Body", V(18, 22, 14), b * CF(0, 11, 0), C(150, 140, 122), M.Cobblestone)
  local ang = math.atan2(7, 7)
  P(ml, "RoofA", V(19.6, 0.7, 11), b * CF(0, 25.4, -3.6) * A(ang, 0, 0), slate, M.Slate)
  P(ml, "RoofB", V(19.6, 0.7, 11), b * CF(0, 25.4, 3.6) * A(-ang, 0, 0), slate, M.Slate)
  P(ml, "Gable", V(18, 3.6, 7), b * CF(0, 23.6, 0), C(150, 140, 122), M.Cobblestone)
  for k = 0, 2 do local pn = litPane(ml, V(2.6, 3, 0.15), b * CF(-5 + k * 5, 14, -7.1), (k == 1) and dimPane or warmPane); pn.Name = "Pane" end
  local wh = G("Wheel", ml)
  local hub = CF(at(x, z - 12, 0.5))
  cyl(wh, "Axle", 1.2, 6, hub * A(rad(90), 0, 0) * CF(0, 2, 0), woodDark, M.Wood)
  for k = 0, 7 do
    local sp = hub * A(0, 0, rad(k * 45))
    P(wh, "Spoke", V(0.6, 9, 0.6), sp * CF(0, 4.5, 0), woodDark, M.Wood)
    P(wh, "Paddle", V(3.4, 0.4, 3.6), sp * CF(0, 9, 0), C(96, 70, 48), M.WoodPlanks)
  end
  for _, e in { -1.9, 1.9 } do for k = 0, 15 do P(wh, "Rim", V(3.7, 0.7, 0.4), hub * CF(0, 0, e) * A(0, 0, rad(k * 22.5)) * CF(0, 9.2, 0), woodDark, M.Wood) end end
  wh:SetAttribute("Spin", 1)
  lampPost(ml, x - 12, z + 6)
  local sg = P(ml, "Sign", V(7, 1.4, 0.2), b * CF(0, 9.4, 7.15), C(54, 70, 64), M.Wood)
  label(gui(sg, Enum.NormalId.Back, 50), "QUAY MILL", 0.5, 0.5, 0.92, 0.8, C(232, 214, 160), Enum.Font.Antique)
end
task.wait()
-- the old town square made real: fountain, market stalls shut for the night, lit lamps at its corners, crates
do
  local sq = G("Square", town)
  local function put(name, x, z, scale, yaw)
    local m = kit[name]:Clone(); m:ScaleTo(scale); m:PivotTo(CF(at(x, z, 0)) * A(0, rad(yaw or 0), 0))
    local cf, size = m:GetBoundingBox()
    m:PivotTo(m:GetPivot() + V(0, O.Y - 0.3 - (cf.Position.Y - size.Y / 2), 0))
    for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true end end
    m.Parent = sq; return m
  end
  put("Fountain", -18, -84, 0.9)
  for k = 0, 3 do put("MarketStall", -36 + k * 9, -52, 1.15, 180) end
  for k = 0, 2 do put("Barrel", -40 + k * 2.6, -98, 1.2); put("Crate", 2 + k * 2.4, -98, 1.3, k * 20) end
  put("Bench", -8, -92, 1.2, 90); put("Bench", -28, -94, 1.2, 60)
  for _, p in { { -40, -48 }, { -40, -100 }, { 40, -100 }, { -4, -70 } } do lampPost(sq, p[1], p[2]) end
end
local n = #town:GetDescendants()
return "town built: " .. n .. " instances"

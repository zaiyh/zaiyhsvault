-- Wickham prop kit (used by the dressing stages: run_wick.py props+dress1 ...). Every prop takes a CFrame ON the
-- ground (use g(cf) / gp(x, z, yaw) / bl(b, lx, lz, yaw)) and a parent. Things people use, placed where they use them.
local T = workspace.Terrain
local kit = game.ServerStorage.SetKit
local function toPlan(p) return -(p.X - O.X), p.Z end
-- v5 (zaiyh: "a random post in the middle of the road"): NOTHING dressed stands on the cobbles. Any ground point that
-- falls on Lamp Street (x within 8.4 of 0) or Chapel Row (z within 6.1 of 152.5) is pushed to the nearest verge.
local function offRoad(x, z)
  if z > -14 and z < 226 and math.abs(x) < 8.4 then x = (x < 0) and -8.4 or 8.4 end
  if x > 8 and x < 104 and z > 146.4 and z < 158.6 then z = (z < 152.5) and 146.4 or 158.6 end
  return x, z
end
local function g(cf) local x, z = offRoad(toPlan(cf.Position)); return cf.Rotation + W(x, z, gy(x, z)) end        -- drop a frame to the ground
local function gp(x, z, yaw) x, z = offRoad(x, z); return CF(W(x, z, gy(x, z))) * A(0, rad(yaw or 0), 0) end
local function bl(b, lx, lz, yaw) return g(b.cf * CF(lx, 0, lz) * A(0, rad(yaw or 0), 0)) end              -- building-local point, on the ground
local function dirt(x, z, r, mat)   -- repaint the ground only. One big ball raised a mound and a flat cylinder built a plateau on slopes
  for dx = -r, r, 2 do for dz = -r, r, 2 do   -- (2026-12-24), so: many small balls, each with its top AT the ground where it stands
    if dx * dx + dz * dz <= r * r then local y = gy(x + dx, z + dz); T:FillBall(W(x + dx, z + dz, y - 2.6), 2.4, mat or Enum.Material.Ground) end
  end end
end
local function dirtAt(cf, r, mat) local x, z = toPlan(cf.Position); dirt(x, z, r, mat) end
local Pr = {}
function Pr.firewood(p, c, rows, len)      -- a stack against a wall: split logs, end grain out
  for r = 0, (rows or 3) - 1 do for k = 0, (len or 5) - 1 - (r % 2) do
    local l = cyl(p, "Log", 0.8 + ((k + r) % 3) * 0.12, 2.2, c * CF(-(len or 5) * 0.45 + k * 0.9 + (r % 2) * 0.45, 0.45 + r * 0.78, 0) * A(rad(90), 0, 0), ((k + r) % 2 == 0) and C(120, 86, 56) or C(98, 70, 46), M.Wood)
  end end
  P(p, "ChopBlock", V(1.6, 1.2, 1.6), c * CF((len or 5) * 0.5 + 1.4, 0.6, -1.4), C(110, 80, 52), M.Wood)
  P(p, "AxeHandle", V(0.16, 2.4, 0.16), c * CF((len or 5) * 0.5 + 1.4, 2.0, -1.4) * A(0, 0, rad(24)), C(150, 112, 70), M.Wood)
  P(p, "AxeHead", V(0.7, 0.5, 0.14), c * CF((len or 5) * 0.5 + 1.15, 1.3, -1.4), C(90, 94, 100), M.Metal)
end
function Pr.barrel(p, c, col) cyl(p, "Barrel", 2.2, 3, c * CF(0, 1.5, 0), col or C(104, 76, 50), M.WoodPlanks); for _, y in { 0.6, 2.4 } do cyl(p, "Hoop", 2.3, 0.2, c * CF(0, y, 0), iron, M.Metal) end end
function Pr.crate(p, c, s) s = s or 2.2; P(p, "Crate", V(s, s, s), c * CF(0, s / 2, 0), C(132, 100, 64), M.WoodPlanks); P(p, "CrateBand", V(s + 0.1, 0.3, s + 0.1), c * CF(0, s * 0.75, 0), C(96, 72, 46), M.Wood) end
function Pr.sacks(p, c, n, col)
  for k = 0, (n or 3) - 1 do P(p, "Sack", V(1.8, 1.1, 2.6), c * CF((k % 2) * 0.5 - 0.2, 0.55 + math.floor(k / 2) * 1.0, (k % 2) * 2.2 - 1) * A(0, rad(k * 13), rad(k % 2 * 6)), col or C(214, 200, 170), M.Fabric) end
end
function Pr.bench(p, c, col)
  P(p, "BenchSeat", V(5, 0.35, 1.5), c * CF(0, 1.7, 0), col or woodDark, M.Wood); P(p, "BenchBack", V(5, 1.7, 0.3), c * CF(0, 2.7, 0.6), col or woodDark, M.Wood)
  for _, e in { -2.2, 2.2 } do P(p, "BenchLeg", V(0.3, 1.5, 1.3), c * CF(e, 0.75, 0), iron, M.Metal) end
end
function Pr.washline(p, c, len, cols, h)   -- two posts and a line along local x, washing that sways
  h = h or 7.4
  for _, e in { -1, 1 } do P(p, "LinePost", V(0.35, h + 0.6, 0.35), g(c * CF(e * len / 2, 0, 0)) * CF(0, (h + 0.6) / 2, 0), woodDark, M.Wood) end
  P(p, "Line", V(len, 0.08, 0.08), c * CF(0, h, 0), C(200, 196, 180), M.Fabric)
  for k, col in cols do
    local ww = col[2] or 2.0
    local wsh = P(p, "Washing", V(ww, col[3] or 2.4, 0.08), c * CF(-len / 2 + 1.4 + (k - 1) * (len - 2.4) / math.max(#cols - 1, 1), h - (col[3] or 2.4) / 2 - 0.1, 0), col[1], M.Fabric)
    wsh:SetAttribute("Sway", k)
  end
end
function Pr.cart(p, c)
  P(p, "CartBed", V(3.4, 0.4, 6), c * CF(0, 2.0, 0), woodDark, M.WoodPlanks)
  for _, e in { -1, 1 } do P(p, "CartSide", V(0.25, 1.2, 6), c * CF(e * 1.6, 2.8, 0), wood, M.WoodPlanks); cyl(p, "CartWheel", 3.2, 0.35, c * CF(e * 2.0, 1.6, 0.4) * A(0, 0, rad(90)), woodDark, M.Wood) end
  for _, e in { -1, 1 } do P(p, "CartShaft", V(0.22, 0.22, 4.4), c * CF(e * 1.3, 1.5, -4.6) * A(rad(-10), 0, 0), woodDark, M.Wood) end
end
function Pr.barrow(p, c)
  P(p, "BarrowTub", V(2.2, 1.2, 3.2), c * CF(0, 1.6, 0) * A(rad(8), 0, 0), C(84, 110, 96), M.Metal)
  cyl(p, "BarrowWheel", 1.4, 0.3, c * CF(0, 0.7, -1.9) * A(0, 0, rad(90)), woodDark, M.Wood)
  for _, e in { -0.9, 0.9 } do P(p, "BarrowHandle", V(0.2, 0.2, 2.8), c * CF(e, 1.5, 2.4), woodDark, M.Wood) end
end
function Pr.bike(p, c, col)    -- leaning on something behind it (local +z)
  local b = c * A(rad(-12), 0, 0)
  for _, e in { -1.5, 1.5 } do
    local w = cyl(p, "BikeWheel", 2.3, 0.14, b * CF(e, 1.15, 0) * A(rad(90), 0, 0), C(30, 30, 34), M.Metal)
    cyl(p, "BikeHub", 0.4, 0.2, b * CF(e, 1.15, 0) * A(rad(90), 0, 0), C(160, 164, 170), M.Metal)
  end
  P(p, "BikeBar", V(3.0, 0.16, 0.16), b * CF(0, 1.9, 0) * A(0, 0, rad(8)), col or C(150, 60, 50), M.Metal)
  P(p, "BikeDown", V(0.16, 1.5, 0.16), b * CF(-0.4, 1.5, 0) * A(0, 0, rad(-32)), col or C(150, 60, 50), M.Metal)
  P(p, "BikeSeat", V(0.8, 0.2, 0.4), b * CF(-0.9, 2.5, 0), C(40, 30, 24), M.Fabric)
  P(p, "BikeStem", V(0.14, 1.2, 0.14), b * CF(1.3, 2.3, 0), C(160, 164, 170), M.Metal); P(p, "BikeHandle", V(0.14, 0.14, 1.3), b * CF(1.3, 2.9, 0), C(40, 30, 24), M.Metal)
end
function Pr.pram(p, c)
  P(p, "PramTub", V(2.0, 1.2, 3.0), c * CF(0, 2.2, 0), C(40, 52, 86), M.Fabric)
  P(p, "PramHood", V(2.05, 1.3, 1.4), c * CF(0, 3.2, 0.8) * A(rad(-20), 0, 0), C(34, 44, 74), M.Fabric)
  P(p, "PramBlanket", V(1.7, 0.2, 1.6), c * CF(0, 2.85, -0.6), C(244, 236, 220), M.Fabric)
  for _, e in { -1, 1 } do for _, f in { -1, 1 } do cyl(p, "PramWheel", 1.2, 0.14, c * CF(e * 1.05, 0.6, f * 1.0) * A(0, 0, rad(90)), C(200, 204, 210), M.Metal) end end
  P(p, "PramHandle", V(1.8, 0.14, 0.14), c * CF(0, 3.6, 2.0), C(200, 204, 210), M.Metal)
end
function Pr.boat(p, c, up)     -- a rowing boat; up = upturned on trestles
  local b = c * CF(0, up and 2.2 or 0.7, 0) * A(0, 0, up and math.pi or 0)
  P(p, "Hull", V(3.2, 0.3, 8), b, C(70, 100, 110), M.WoodPlanks)
  for _, e in { -1, 1 } do P(p, "HullSide", V(0.3, 1.3, 8), b * CF(e * 1.5, 0.7, 0) * A(0, 0, rad(-e * 14)), C(84, 116, 124), M.WoodPlanks) end
  P(p, "Bow", V(2.2, 1.3, 0.3), b * CF(0, 0.7, -4), C(84, 116, 124), M.WoodPlanks); P(p, "Stern", V(3.0, 1.3, 0.3), b * CF(0, 0.7, 4), C(84, 116, 124), M.WoodPlanks)
  if up then for _, e in { -2.4, 2.4 } do P(p, "Trestle", V(3.6, 1.4, 0.4), c * CF(0, 0.7, e), woodDark, M.Wood) end else P(p, "Thwart", V(3, 0.2, 0.8), b * CF(0, 0.9, 0), wood, M.Wood) end
end
function Pr.nets(p, c)         -- nets drying on a rail
  for _, e in { -2.6, 2.6 } do P(p, "NetPost", V(0.3, 5.6, 0.3), c * CF(e, 2.8, 0), woodDark, M.Wood) end
  P(p, "NetRail", V(5.6, 0.22, 0.22), c * CF(0, 5.4, 0), woodDark, M.Wood)
  local n = P(p, "Net", V(5, 3.6, 0.1), c * CF(0, 3.5, 0.1) * A(rad(6), 0, 0), C(150, 140, 110), M.Fabric); n.Transparency = 0.35; n:SetAttribute("Sway", 3)
  for k = 0, 3 do ball(p, "Float", 0.55, c * CF(-1.8 + k * 1.2, 1.5, 0.25), (k % 2 == 0) and C(196, 70, 60) or C(230, 220, 200), M.SmoothPlastic) end
end
function Pr.trough(p, c)
  P(p, "Trough", V(6, 1.6, 2.2), c * CF(0, 0.9, 0), stoneDark, M.Slate)
  local w = P(p, "TroughWater", V(5.4, 0.1, 1.6), c * CF(0, 1.66, 0), C(60, 96, 130), M.Glass); w.Reflectance = 0.3
  cyl(p, "PumpBody", 0.8, 4.4, c * CF(3.8, 2.2, 0), C(46, 70, 60), M.Metal); P(p, "PumpSpout", V(1.4, 0.3, 0.3), c * CF(3.1, 3.4, 0), C(46, 70, 60), M.Metal)
  P(p, "PumpHandle", V(0.2, 0.2, 2.6), c * CF(3.8, 4.2, 0.9) * A(rad(28), 0, 0), iron, M.Metal)
end
function Pr.sawhorse(p, c)
  P(p, "SawTop", V(4, 0.5, 0.6), c * CF(0, 2.4, 0), wood, M.Wood)
  for _, e in { -1.5, 1.5 } do for _, f in { -1, 1 } do P(p, "SawLeg", V(0.3, 2.6, 0.3), c * CF(e, 1.2, f * 0.6) * A(rad(f * 16), 0, 0), wood, M.Wood) end end
end
function Pr.timber(p, c, n)    -- planks stacked on bearers
  for _, e in { -2, 2 } do P(p, "Bearer", V(0.5, 0.5, 3), c * CF(e, 0.25, 0), woodDark, M.Wood) end
  for k = 0, (n or 7) - 1 do P(p, "Plank", V(7 - (k % 3) * 0.6, 0.3, 0.9), c * CF((k % 2) * 0.3, 0.7 + math.floor(k / 3) * 0.34, -1 + (k % 3) * 1.0), ((k % 2 == 0) and C(190, 150, 100) or C(170, 130, 86)), M.WoodPlanks) end
end
function Pr.anvil(p, c)
  P(p, "AnvilBlock", V(1.8, 1.8, 1.8), c * CF(0, 0.9, 0), C(96, 72, 50), M.Wood); P(p, "Anvil", V(2.4, 0.7, 1.0), c * CF(0, 2.5, 0), C(50, 52, 58), M.Metal)
  P(p, "AnvilWaist", V(1.0, 0.7, 0.7), c * CF(0, 2.0, 0), C(50, 52, 58), M.Metal); P(p, "AnvilHorn", V(1.0, 0.4, 0.5), c * CF(1.6, 2.6, 0), C(50, 52, 58), M.Metal)
end
function Pr.churn(p, c) cyl(p, "Churn", 1.3, 2.4, c * CF(0, 1.2, 0), C(170, 176, 182), M.Metal); cyl(p, "ChurnNeck", 0.9, 0.5, c * CF(0, 2.6, 0), C(150, 156, 162), M.Metal) end
function Pr.bucket(p, c, col) cyl(p, "Bucket", 1.1, 1.1, c * CF(0, 0.55, 0), col or C(120, 126, 132), M.Metal) end
function Pr.tool(p, c, kind)   -- a spade, rake or broom leaning on what is behind it
  local b = c * A(rad(-14), 0, 0)
  P(p, "ToolHandle", V(0.16, 4.6, 0.16), b * CF(0, 2.3, 0), C(150, 112, 70), M.Wood)
  if kind == "broom" then P(p, "BroomHead", V(1.4, 0.7, 0.4), b * CF(0, 0.35, 0), C(196, 164, 90), M.Fabric)
  elseif kind == "rake" then P(p, "RakeHead", V(1.6, 0.14, 0.3), b * CF(0, 0.1, 0), iron, M.Metal)
  else P(p, "SpadeBlade", V(0.8, 1.1, 0.1), b * CF(0, 0.55, 0), C(110, 114, 120), M.Metal) end
end
function Pr.planter(p, c, cols, w)
  P(p, "Planter", V(w or 3, 1.1, 1.3), c * CF(0, 0.55, 0), C(150, 84, 56), M.Slate)
  for k = 1, 4 do ball(p, "Bloom", 0.7, c * CF(-(w or 3) / 2 + k * (w or 3) / 5, 1.4, 0), cols[k % #cols + 1], M.Fabric) end
end
function Pr.birdtable(p, c) cyl(p, "BTPost", 0.3, 4.4, c * CF(0, 2.2, 0), wood, M.Wood); P(p, "BTTable", V(2, 0.2, 2), c * CF(0, 4.4, 0), wood, M.Wood); P(p, "BTRoof", V(2.4, 0.2, 1.5), c * CF(0, 5.6, 0.5) * A(rad(30), 0, 0), woodDark, M.Wood); P(p, "BTRoof", V(2.4, 0.2, 1.5), c * CF(0, 5.6, -0.5) * A(rad(-30), 0, 0), woodDark, M.Wood) end
function Pr.kennel(p, c) P(p, "Kennel", V(3, 2.4, 3.6), c * CF(0, 1.2, 0), C(120, 84, 56), M.WoodPlanks); P(p, "KennelRoof", V(3.6, 0.3, 4.2), c * CF(0, 2.9, 0) * A(0, 0, rad(12)), C(150, 60, 50), M.Wood); P(p, "KennelDoor", V(1.4, 1.5, 0.1), c * CF(0, 0.8, -1.82), C(26, 22, 22), M.SmoothPlastic); cyl(p, "DogBowl", 1.0, 0.3, c * CF(2.2, 0.15, -2.2), C(170, 60, 50), M.SmoothPlastic) end
function Pr.swing(p, c)
  for _, e in { -2.6, 2.6 } do for _, f in { -1, 1 } do P(p, "SwingLeg", V(0.4, 8.6, 0.4), c * CF(e, 4.1, f * 1.3) * A(rad(f * 17), 0, 0), woodDark, M.Wood) end end
  P(p, "SwingBar", V(5.8, 0.4, 0.4), c * CF(0, 8.2, 0), woodDark, M.Wood)
  for _, e in { -0.9, 0.9 } do P(p, "SwingRope", V(0.08, 5.6, 0.08), c * CF(e, 5.3, 0), C(200, 190, 160), M.Fabric) end
  local s = P(p, "SwingSeat", V(2.2, 0.2, 0.9), c * CF(0, 2.5, 0), C(150, 60, 50), M.Wood); s:SetAttribute("Sway", 1)
end
function Pr.veg(p, c, rows, len, kind)     -- a dug bed with rows; kind 1 cabbages, 2 canes of beans, 3 leeks
  P(p, "VegBed", V(rows * 2.2 + 1, 0.5, len * 1.3 + 1), c * CF(0, 0.15, 0), C(60, 44, 32), M.Ground)
  for r = 0, rows - 1 do for q = 0, len - 1 do
    local at2 = c * CF((r - (rows - 1) / 2) * 2.2, 0.4, (q - (len - 1) / 2) * 1.3)
    local k = (type(kind) == "table") and kind[r % #kind + 1] or kind
    if k == 2 then P(p, "Cane", V(0.12, 5, 0.12), at2 * CF(0, 2.4, 0) * A(rad(((q % 2) * 2 - 1) * 8), 0, 0), C(170, 140, 90), M.Wood); if q % 2 == 0 then ball(p, "BeanLeaf", 1.1, at2 * CF(0, 2 + (q % 3) * 0.6, 0), C(70, 126, 66), M.Fabric) end
    elseif k == 3 then P(p, "Leek", V(0.3, 1.5, 0.3), at2 * CF(0, 0.7, 0), C(110, 160, 96), M.Fabric)
    elseif not (r == 1 and q == 2) then ball(p, "Cabbage", 0.95, at2 * CF(0, 0.3, 0), C(74 + (q % 3) * 8, 132, 72), M.Fabric) end
  end end
end
function Pr.coal(p, c) for k = 0, 9 do ball(p, "Coal", 0.9 + (k % 3) * 0.3, c * CF((k % 4) * 0.7 - 1, 0.3 + (k % 3) * 0.35, math.floor(k / 4) * 0.7 - 0.7), C(26, 26, 30), M.Slate) end; P(p, "CoalShovel", V(0.9, 0.12, 1.2), c * CF(1.8, 0.3, 0.6) * A(rad(-20), rad(30), 0), C(90, 94, 100), M.Metal) end
function Pr.ladder(p, c, len, lean)        -- leans back (local +z) against what is behind it
  local b = c * A(rad(-(lean or 16)), 0, 0)
  for _, e in { -0.8, 0.8 } do P(p, "LadderRail", V(0.24, len, 0.3), b * CF(e, len / 2, 0), C(150, 112, 70), M.Wood) end
  for k = 1, math.floor(len / 1.1) do P(p, "Rung", V(1.6, 0.2, 0.2), b * CF(0, k * 1.1, 0), C(132, 96, 60), M.Wood) end
end
function Pr.signpost(p, c, arms)
  cyl(p, "SignPost", 0.45, 9, c * CF(0, 4.5, 0), cream, M.Wood)
  for k, a in arms do
    local s = P(p, "Arm", V(5, 1.0, 0.2), c * CF(0, 8.4 - (k - 1) * 1.2, 0) * A(0, rad(a[2]), 0) * CF(2.4, 0, 0), cream, M.Wood)
    for _, f in { Enum.NormalId.Front, Enum.NormalId.Back } do label(gui(s, f, 50), a[1], 0.5, 0.5, 0.92, 0.7, C(30, 30, 34), F) end
  end
end
function Pr.grave(p, c, fresh)
  P(p, "Headstone", V(1.9, 2.8, 0.5), c * CF(0, 1.4, 0) * A(0, 0, rad(fresh and 0 or 4)), fresh and C(190, 188, 180) or C(140, 140, 132), M.Slate)
  if fresh then
    P(p, "Mound", V(2.6, 0.7, 6), c * CF(0, 0.3, -3.6), C(66, 48, 36), M.Ground)
    for k = 0, 4 do ball(p, "GraveFlower", 0.55, c * CF(-0.9 + k * 0.45, 0.8, -1.2), ({ C(240, 236, 226), C(214, 120, 160), C(230, 190, 90) })[k % 3 + 1], M.Fabric) end
    local s = P(p, "Loaf", V(0.9, 0.5, 0.6), c * CF(0.8, 0.9, -1.8), C(176, 122, 68), M.Sand)     -- someone left him a loaf
  end
end
function Pr.tuft(p, c, s)      -- weeds / long grass at a wall foot
  s = s or 1
  for k = 0, 4 do P(p, "Tuft", V(0.18, (1.0 + (k % 3) * 0.5) * s, 0.5), c * CF((k - 2) * 0.28 * s, (0.5 + (k % 3) * 0.25) * s - 0.15, (k % 2) * 0.2) * A(rad((k - 2) * 9), rad(k * 37), rad((k - 2) * 12)), C(66 + (k % 3) * 12, 116 + (k % 2) * 14, 62), M.Fabric).CanCollide = false end
end
-- weeds along a building's foundation: n clumps per face, heavier where a place is neglected. Skips doors by staying off the face centre band given.
local function skirt(b, n, s, parent)
  local rr = Random.new(math.floor(b.cf.Position.X * 7 + b.cf.Position.Z))
  for _, f in { "F", "B", "L", "R" } do
    local fc, len = b.face(f)
    for k = 1, n do
      local lx = rr:NextNumber(-len / 2 + 0.6, len / 2 - 0.6)
      if rr:NextNumber() < 0.75 then Pr.tuft(parent, g(fc * CF(lx, 0, -0.5 - rr:NextNumber(0, 0.5))), s * rr:NextNumber(0.7, 1.3)) end
    end
  end
end
-- low stone wall / fence / hedge along plan points, stepping with the ground. gaps = { {i, t0, t1} } are skipped (gates).
local function run(pts, step, fn)
  for i = 1, #pts - 1 do
    local a, b = pts[i], pts[i + 1]
    local len = math.sqrt((b[1] - a[1]) ^ 2 + (b[2] - a[2]) ^ 2)
    local n = math.max(1, math.floor(len / step + 0.5))
    for k = 0, n - 1 do
      local t0, t1 = k / n, (k + 1) / n
      local x, z = a[1] + (b[1] - a[1]) * (t0 + t1) / 2, a[2] + (b[2] - a[2]) * (t0 + t1) / 2
      local p0 = W(x, z, gy(x, z))
      fn(CFrame.lookAt(p0, p0 + V(-(b[1] - a[1]), 0, b[2] - a[2])), len / n, i, k)
    end
  end
end
local function stoneWall(p, pts, h, col)
  run(pts, 4, function(c, l, i, k)
    P(p, "Wall", V(1.3, h + 1.4, l + 0.15), c * CF(0, (h - 1.4) / 2, 0), col or C(128, 124, 114), M.Cobblestone)
    P(p, "WallCap", V(1.7, 0.35, l + 0.2), c * CF(0, h + 0.15, 0), stoneDark, M.Slate)
  end)
end
local function picket(p, pts, col, h)
  run(pts, 1.4, function(c, l, i, k)
    P(p, "Pale", V(0.2, h or 3, 0.9), c * CF(0, (h or 3) / 2, 0) * A(0, 0, rad(((i + k) % 7 == 0) and 6 or 0)), col or cream, M.Wood)
    if k % 3 == 0 then P(p, "Rail", V(0.14, 0.3, l * 3), c * CF(0.12, (h or 3) * 0.7, l), col or cream, M.Wood) end
  end)
end
local function railFence(p, pts)
  run(pts, 5, function(c, l)
    P(p, "FencePost", V(0.5, 3.6, 0.5), c * CF(0, 1.6, -l / 2), woodDark, M.Wood)
    for _, y in { 1.4, 2.8 } do P(p, "FenceRail", V(0.22, 0.4, l), c * CF(0, y, 0), wood, M.Wood) end
  end)
end
local function plant(name, x, z, scale, sink, parent, yaw)
  local gyy, mat = gy(x, z); if mat == Enum.Material.Water then return end
  local m = kit[name]:Clone(); m:ScaleTo(scale)
  m:PivotTo(CF(W(x, z, gyy)) * A(0, rad(yaw or rnd:NextInteger(0, 359)), 0))
  local cf, size = m:GetBoundingBox()
  m:PivotTo(m:GetPivot() + V(0, (gyy - (sink or 0.6)) - (cf.Position.Y - size.Y / 2), 0))
  for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true; d.CanCollide = false end end
  m.Parent = parent; return m
end
local function hedge(p, pts, s) run(pts, 3.4 * (s or 1), function(c, l, i, k) local x, z = toPlan(c.Position); plant("Bush", x, z, (s or 1) * (1.15 + ((i + k) % 3) * 0.12), 0.5, p, (i * 50 + k * 70) % 360) end) end
local function stones(p, pts)   -- stepping stones / a flagged path
  run(pts, 2.3, function(c, l, i, k) P(p, "Flag", V(2.2 + (k % 2) * 0.5, 0.3, 1.9), c * CF(((k % 2) - 0.5) * 0.4, 0.05, 0) * A(0, rad((k * 37) % 16 - 8), 0), C(140, 136, 128), M.Slate) end)
end
local function gate(p, c, col, open)   -- c on the ground, the gap along local x; posts + a leaf
  for _, e in { -1, 1 } do P(p, "GatePost", V(1.4, 4.4, 1.4), c * CF(e * 2.3, 1.6, 0), C(128, 124, 114), M.Cobblestone); ball(p, "GateBall", 1.0, c * CF(e * 2.3, 4.2, 0), stoneDark, M.Slate) end
  P(p, "Gate", V(3.3, 2.6, 0.3), c * CF(-1.75, 1.6, 0) * A(0, rad(open or 50), 0) * CF(1.65, 0, 0), col, M.Wood)
end

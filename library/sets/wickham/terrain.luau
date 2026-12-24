-- Wickham land (Streetlight, 2026-12-24). Plan: projects/streetlight/town-plan.md. Run FIRST.
-- Plan coordinates: x east, z north. Roblox X = -x so the built town matches the drawn map when seen from above.
-- The town climbs north in four flat terraces joined by ramps, so every acted beat stands on flat ground:
--   z < 40: 0 (bridge, market) | 56..80: 3 (lower lane) | 96..166: 6 (green, numbers 5 7 6 9 8, chapel row)
--   182..206: 9 (farrier) | > 222: 12 (the works on the hilltop). Terrain reads about 2 above a fill's top: seat by raycast.
local O = Vector3.new(52000, 0, 0)
local T, Mt = workspace.Terrain, Enum.Material
local function W(x, z, y) return O + Vector3.new(-x, y or 0, z) end
local function blk(x0, x1, y0, y1, z0, z1, mat) T:FillBlock(CFrame.new(W((x0 + x1) / 2, (z0 + z1) / 2, (y0 + y1) / 2)), Vector3.new(x1 - x0, y1 - y0, z1 - z0), mat) end
for z = -480, 620, 100 do blk(-440, 440, -120, 240, z, z + 100, Mt.Air); task.wait() end
local bands = { { -480, 40, 0 }, { 56, 80, 3 }, { 96, 166, 6 }, { 182, 206, 9 }, { 222, 620, 12 } }
local function L(z)
  for i, b in bands do
    if z <= b[2] then
      if z >= b[1] then return b[3] end
      local p = bands[i - 1]; return p[3] + (b[3] - p[3]) * (z - p[2]) / (b[1] - p[2])
    end
  end
  return 12
end
for pass, mat in { Mt.LeafyGrass } do   -- short grass on the whole valley floor; bladed Grass only on the hills (the balls below)
  local x0, x1 = -440, 440
  if pass == 2 then x0, x1 = -100, 150 end
  for i, b in bands do
    local z0, z1 = b[1], b[2]
    if pass == 2 then z0, z1 = math.max(z0, -8), math.min(z1, 268) end
    blk(x0, x1, -24, b[3], z0, z1, mat)
    local n = bands[i + 1]
    if n then
      local len, rise = n[1] - b[2], n[3] - b[3]
      local ang = math.atan2(rise, len)
      T:FillBlock(CFrame.new(W((x0 + x1) / 2, (b[2] + n[1]) / 2, (b[3] + n[3]) / 2 - 8 / math.cos(ang))) * CFrame.Angles(-ang, 0, 0), Vector3.new(x1 - x0, 16, len / math.cos(ang) + 2), mat)
    end
    task.wait()
  end
end
-- hills: forest ridge west, forest north, orchard rise east, the hill the road leaves over (south)
local rnd = Random.new(11)
local function ball(x, y, z, r) T:FillBall(W(x, z, y), r, Mt.Grass) end
for z = -120, 420, 48 do ball(-196 + rnd:NextNumber(-12, 12), -34 + L(z) + rnd:NextNumber(-8, 8), z, 104 + rnd:NextNumber(0, 10)); ball(-300, -6, z + 20, 124); task.wait() end
for x = -160, 300, 60 do ball(x, -30 + rnd:NextNumber(-6, 8), 366 + rnd:NextNumber(-12, 12), 100); task.wait() end
ball(46, -62, 300, 80)                                 -- a shoulder behind the works
for z = -60, 360, 70 do ball(262 + rnd:NextNumber(-16, 16), -80 + L(z), z, 120); task.wait() end
ball(60, -70, -290, 130); ball(-90, -86, -320, 130); ball(220, -80, -300, 120)
-- the stream: a channel along the valley floor
local sp = { { -300, 4 }, { -210, -5 }, { -120, -22 }, { -60, -34 }, { 0, -26 }, { 50, -20 }, { 120, -44 }, { 210, -60 }, { 320, -70 } }
for i = 1, #sp - 1 do
  local a, b = sp[i], sp[i + 1]
  local d = Vector3.new(-(b[1] - a[1]), 0, b[2] - a[2])
  local mid = W((a[1] + b[1]) / 2, (a[2] + b[2]) / 2, 0)
  local cf = CFrame.lookAt(mid, mid + d)
  T:FillBlock(cf + Vector3.new(0, 1, 0), Vector3.new(18, 14, d.Magnitude + 10), Mt.Air)
  T:FillBlock(cf + Vector3.new(0, -9, 0), Vector3.new(22, 6, d.Magnitude + 10), Mt.Sand)
  T:FillBlock(cf + Vector3.new(0, -4.5, 0), Vector3.new(18, 3, d.Magnitude + 10), Mt.Water)
end
task.wait()
-- lanes painted along their real lines: Lamp Lane, Chapel Row, the road out, the mill road; alleys in dirt
local function paint(pts, width, mat)
  for i = 1, #pts - 1 do
    local a, b = pts[i], pts[i + 1]
    local len = math.sqrt((b[1] - a[1]) ^ 2 + (b[2] - a[2]) ^ 2)
    for s = 0, len, 2.5 do
      local t = s / len
      local x, z = a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t
      if not (mat == Mt.Cobblestone and z < -14 and z > -40 and math.abs(x) < 8) then
        local p = W(x, z, L(z) - 3)
        T:FillBlock(CFrame.lookAt(p, p + Vector3.new(-(b[1] - a[1]), 0, b[2] - a[2])), Vector3.new(width, 8, 5), mat)
      end
    end
    task.wait()
  end
end
paint({ { 0, -150 }, { 0, -40 } }, 14, Mt.Cobblestone)
paint({ { 0, -14 }, { 0, 28 }, { -6, 50 }, { -18, 78 }, { -18, 100 }, { -10, 138 }, { 14, 166 }, { 36, 192 }, { 40, 226 } }, 14, Mt.Cobblestone)
paint({ { -14, 118 }, { 20, 124 }, { 62, 128 }, { 104, 146 } }, 10, Mt.Cobblestone)
paint({ { 0, -60 }, { 70, -64 }, { 112, -54 } }, 8, Mt.Ground)
paint({ { -44, 34 }, { -62, 70 }, { -66, 108 }, { -60, 146 }, { -30, 166 } }, 6, Mt.Ground)
paint({ { -44, 34 }, { -58, 6 }, { -72, -12 } }, 5, Mt.Ground)
blk(-40, 44, -6, 1, -6, 38, Mt.Cobblestone)           -- the market place
T:FillBlock(CFrame.new(W(42, 232, 9)), Vector3.new(56, 8, 22), Mt.Cobblestone)
-- a low knoll the chapel stands on, a dip where the green drains, a bank above Ash Alley
ball(128, -22, 168, 34); ball(-96, -26, 96, 40); ball(-100, -30, 150, 44)   -- the works yard
T.WaterWaveSize = 0.12; T.WaterWaveSpeed = 8; T.WaterTransparency = 0.35; T.WaterReflectance = 0.4
T.WaterColor = Color3.fromRGB(36, 62, 92); T.Decoration = true
return "Wickham land laid"

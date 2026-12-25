-- Tern Bay land and sea (Memory Shop, 2026-12-25). Plan: projects/memory-shop/town-plan.md. Run FIRST, in its own call
-- (terrain filled in a script cannot be ray-cast in that same script).
-- Plan coordinates: x east, z north; the sea is south (z < 0). Roblox X = -x so the build matches the drawn map from above.
-- The town steps up from the bay in flat terraces joined by grass banks, so every acted beat stands on flat ground:
--   z 0..26: 3 (the quay) | 66..200: 10 (Sea Row, Shop Street) | 216..300: 16 (High Row, the boy's house and the shed)
--   316 and beyond: 22 (Hill Row, chapel). Sea surface at 0. Terrain reads about 2 above a fill's top: seat by raycast.
-- First run 2026-12-25: heights and banks came out as planned.
local O = Vector3.new(60000, 0, 0)
local T, Mt = workspace.Terrain, Enum.Material
local function W(x, z, y) return O + Vector3.new(-x, y or 0, z) end
local function blk(x0, x1, y0, y1, z0, z1, mat) T:FillBlock(CFrame.new(W((x0 + x1) / 2, (z0 + z1) / 2, (y0 + y1) / 2)), Vector3.new(x1 - x0, y1 - y0, z1 - z0), mat) end
for z = -560, 560, 80 do blk(-520, 520, -80, 280, z, z + 80, Mt.Air); task.wait() end
-- the bay: sand bed, then water up to 0
blk(-520, 520, -44, -18, -560, 30, Mt.Sand); task.wait()
for z = -560, -80, 120 do blk(-520, 520, -18, 0, z, z + 120, Mt.Water); task.wait() end
blk(-520, 520, -18, 0, -80, 2, Mt.Water)
-- the land in terraces
local bands = { { 0, 26, 3 }, { 66, 200, 10 }, { 216, 300, 16 }, { 316, 560, 22 } }
local function L(z)
  for i, b in bands do
    if z <= b[2] then
      if z >= b[1] then return b[3] end
      local p = bands[i - 1]; if not p then return b[3] end
      return p[3] + (b[3] - p[3]) * (z - p[2]) / (b[1] - p[2])
    end
  end
  return 22
end
local x0, x1 = -520, 520
for i, b in bands do
  blk(x0, x1, -44, b[3], b[1], b[2], Mt.LeafyGrass)
  local n = bands[i + 1]
  if n then
    local len, rise = n[1] - b[2], n[3] - b[3]
    local ang = math.atan2(rise, len)
    T:FillBlock(CFrame.new(W((x0 + x1) / 2, (b[2] + n[1]) / 2, (b[3] + n[3]) / 2 - 8 / math.cos(ang))) * CFrame.Angles(-ang, 0, 0), Vector3.new(x1 - x0, 16, len / math.cos(ang) + 2), Mt.LeafyGrass)
  end
  task.wait()
end
-- the quay: dressed stone from x -120 to 170, a straight wall dropping into the water at z = 0
blk(-120, 170, -44, 3, 0, 26, Mt.Cobblestone)
-- the beach west of the quay: sand from the bank foot sliding under the water
blk(-520, -120, -44, 3, 8, 26, Mt.Sand)
do
  local len, rise = 96, 11                                   -- from (z 26, y 3) down to (z -70, y -8)
  local ang = math.atan2(rise, len)
  T:FillBlock(CFrame.new(W(-320, -22, -2.5 - 8 / math.cos(ang))) * CFrame.Angles(-ang, 0, 0), Vector3.new(400, 16, len / math.cos(ang) + 2), Mt.Sand)
end
task.wait()
-- hills close the town on three sides; the headland runs out to sea on the east
local rnd = Random.new(1225)
local function ball(x, y, z, r, mat) T:FillBall(W(x, z, y), r, mat or Mt.Grass) end
for z = 60, 520, 50 do ball(-345 + rnd:NextNumber(-10, 10), -52 + rnd:NextNumber(-8, 8), z, 112 + rnd:NextNumber(0, 10)); task.wait() end   -- west ridge
ball(-330, -70, 0, 104); ball(-350, -84, -70, 100, Mt.Rock)                                                                                 -- its cliff end above the beach
for x = -280, 320, 60 do ball(x, -34 + rnd:NextNumber(-6, 8), 486 + rnd:NextNumber(-12, 12), 108); task.wait() end                          -- north hills
for z = 120, 460, 60 do ball(338 + rnd:NextNumber(-12, 12), -50 + rnd:NextNumber(-6, 6), z, 110); task.wait() end                           -- east ridge
for _, h in { { 232, 70, 62, -30 }, { 244, 10, 60, -32 }, { 250, -50, 56, -30 }, { 252, -110, 52, -28 }, { 250, -170, 46, -24 } } do       -- headland: rock, grass on top
  ball(h[1], h[4], h[2], h[3], Mt.Rock); ball(h[1] + 6, h[4] + h[3] - 34, h[2], 38, Mt.Grass); task.wait()
end
-- the lighthouse's rock island, straight out from Shop Street
ball(-8, -22, -262, 30, Mt.Rock); ball(6, -20, -254, 24, Mt.Rock); ball(-24, -20, -268, 23, Mt.Rock); ball(-8, -12, -262, 21, Mt.Grass)
-- the breakwater: a rock arm from the headland's foot, sheltering the pier
do
  local a, b = { 172, -12 }, { 112, -108 }
  local d = Vector3.new(-(b[1] - a[1]), 0, b[2] - a[2])
  local mid = W((a[1] + b[1]) / 2, (a[2] + b[2]) / 2, -4)
  T:FillBlock(CFrame.lookAt(mid, mid + d), Vector3.new(12, 16, d.Magnitude + 8), Mt.Rock)
end
task.wait()
-- streets painted along their lines (the houses stand in rows beside them)
local function paint(pts, width, mat)
  for i = 1, #pts - 1 do
    local a, b = pts[i], pts[i + 1]
    local len = math.sqrt((b[1] - a[1]) ^ 2 + (b[2] - a[2]) ^ 2)
    for s = 0, len, 2.5 do
      local t = s / len
      local x, z = a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t
      local p = W(x, z, L(z) - 3)
      T:FillBlock(CFrame.lookAt(p, p + Vector3.new(-(b[1] - a[1]), 0, b[2] - a[2])), Vector3.new(width, 8, 5), mat)
    end
    task.wait()
  end
end
paint({ { 0, 22 }, { 0, 206 } }, 16, Mt.Cobblestone)                         -- Shop Street, down the bank to the quay
paint({ { -140, 237 }, { 140, 237 } }, 12, Mt.Cobblestone)                   -- High Row
paint({ { -130, 70 }, { -12, 70 } }, 5, Mt.Pavement); paint({ { 12, 70 }, { 130, 70 } }, 5, Mt.Pavement)   -- Sea Row's path
paint({ { 60, 244 }, { 60, 338 } }, 5, Mt.Ground); paint({ { -60, 340 }, { 100, 340 } }, 7, Mt.Ground)     -- the track up to Hill Row
-- Water colour and waves are place-wide (every set shares them), so they are set by the still/recording mood, never here.
return "Tern Bay land and sea laid"

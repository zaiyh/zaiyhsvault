-- Star Town backdrop (star-gap, 2026-12-14; zaiyh: "put some mountains or something in the background"). Terrain only,
-- so it survives the under/upper rebuilds. Two rings round O so every camera direction has a skyline: a mid range of
-- rocky, forested slopes and a far range of tall snow peaks that the Atmosphere haze turns blue.
-- Peaks are stacked shrinking balls (a cone with a lumpy face); the top one or two are Snow.
local O = Vector3.new(12000, 0, 0)
local T = workspace.Terrain
local rng = Random.new(23)
local function peak(x, z, h, r, snowline)
  local layers = 11
  for k = 0, layers - 1 do
    local u = k / (layers - 1)
    local rr = r * (1 - u * 0.86) ^ 1.15
    local y = -r * 0.75 + u * (h + r * 0.2)
    local mat = (y + rr * 0.6 > snowline) and Enum.Material.Snow or ((u < 0.35) and Enum.Material.Ground or Enum.Material.Rock)
    -- a little sideways drift makes ridges instead of perfect cones
    T:FillBall(O + Vector3.new(x + rng:NextNumber(-r, r) * 0.12, y, z + rng:NextNumber(-r, r) * 0.12), rr, mat)
  end
  task.wait()
end
local function range(x, z, h, r, snowline, a)
  peak(x, z, h, r, snowline)
  -- lower shoulders along the ring so peaks join into a range instead of standing alone
  local tx, tz = -math.sin(a), math.cos(a)
  for _, s in { -1, 1 } do peak(x + tx * s * r * 1.3, z + tz * s * r * 1.3, h * rng:NextNumber(0.5, 0.7), r * 0.9, snowline) end
end
local n = 0
-- mid range: rock and forest-dark slopes, no snow
for i = 0, 21 do
  local a = i / 22 * 2 * math.pi + rng:NextNumber(-0.06, 0.06)
  local d = rng:NextNumber(680, 780)
  range(math.cos(a) * d, math.sin(a) * d, rng:NextNumber(150, 220), rng:NextNumber(110, 150), 10000, a)
  n += 1
end
-- far range: tall, snow-capped
for i = 0, 15 do
  local a = i / 16 * 2 * math.pi + rng:NextNumber(-0.08, 0.08)
  local d = rng:NextNumber(1000, 1150)
  range(math.cos(a) * d, math.sin(a) * d, rng:NextNumber(320, 440), rng:NextNumber(170, 220), rng:NextNumber(230, 280), a)
  n += 1
end
-- forest on the mid-range feet: grass skirt the trees sit in
for i = 0, 35 do
  local a = i / 36 * 2 * math.pi
  T:FillBall(O + Vector3.new(math.cos(a) * 600, -40, math.sin(a) * 600), rng:NextNumber(70, 95), Enum.Material.LeafyGrass)
end
return "Mountains: " .. n .. " peaks"

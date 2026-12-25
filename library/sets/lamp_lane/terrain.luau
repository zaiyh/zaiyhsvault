-- Lamp Lane land (Streetlight v2, 2026-12-24). Run FIRST, then build.luau, then landscape.luau (which seats things
-- on this land by raycast, so it must be a separate call).
-- zaiyh rejected v1: "the street is like super small... the houses are too close. There's no type of like landscape
-- to it. It's just houses." Layout numbers measured from the Old Souls channel's town (lab/reports note in
-- projects/streetlight/layout-vs-old-souls.md): a lane in a valley, land on every side, water, forest on the hills.
-- Land: a valley floor of grass, a 16-wide cobbled lane along +Z, a stream crossing it at z -32..-12, a wooded
-- ridge to the west, rolling meadow hills to the east, a knoll behind the lamplighter's works to the north and the
-- old town's hill across the stream to the south.
local O = Vector3.new(52000, 0, 0)
local T = workspace.Terrain
local Mt = Enum.Material
local function blk(x0, x1, y0, y1, z0, z1, mat)
  T:FillBlock(CFrame.new(O + Vector3.new((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)), Vector3.new(x1 - x0, y1 - y0, z1 - z0), mat)
end
local function ball(x, y, z, r, mat) T:FillBall(O + Vector3.new(x, y, z), r, mat) end
-- wipe the region in slabs
for z = -480, 520, 100 do blk(-400, 400, -120, 220, z, z + 100, Mt.Air); task.wait() end
-- valley floor
blk(-400, 400, -16, 0, -480, 620, Mt.Grass)
task.wait()
-- hills (balls sunk below the floor so only a dome shows)
local rnd = Random.new(7)
for z = -160, 440, 46 do   -- west ridge: steep, close behind the left gardens
  ball(-150 + rnd:NextNumber(-10, 10), -46 + rnd:NextNumber(-8, 10), z, 100 + rnd:NextNumber(-6, 10), Mt.Grass)
  ball(-250, -30, z + 20, 110, Mt.Grass)
  task.wait()
end
for z = -120, 440, 70 do   -- east: low rolling meadow, further away
  ball(190 + rnd:NextNumber(-20, 20), -92 + rnd:NextNumber(-6, 8), z, 120, Mt.Grass)
  ball(300, -60, z + 30, 120, Mt.Grass)
  task.wait()
end
ball(10, -44, 340, 96, Mt.Grass); ball(-70, -50, 390, 110, Mt.Grass); ball(90, -60, 400, 110, Mt.Grass)   -- north knoll
ball(70, -62, -290, 126, Mt.Grass); ball(-60, -84, -330, 130, Mt.Grass); ball(190, -70, -330, 120, Mt.Grass) -- the old town's hill
task.wait()
-- the stream: a channel across the valley, water in it, a sandy bed
blk(-400, 400, -8, 12, -32, -12, Mt.Air)
blk(-400, 400, -16, -8, -32, -12, Mt.Sand)
blk(-400, 400, -8, -3, -32, -12, Mt.Water)
-- a pond on the green by the works
T:FillCylinder(CFrame.new(O + Vector3.new(30, -4, 206)), 8, 14, Mt.Air)
T:FillCylinder(CFrame.new(O + Vector3.new(30, -6, 206)), 4, 14, Mt.Water)
-- the lane (north of the stream), the old town's street and square (south of it), the works yard
blk(-8, 8, -4, 0, -12, 200, Mt.Cobblestone)
blk(-8, 8, -4, 0, -150, -32, Mt.Cobblestone)
blk(-44, 44, -4, 0, -104, -44, Mt.Cobblestone)
T:FillCylinder(CFrame.new(O + Vector3.new(0, -2, 200)), 4, 26, Mt.Cobblestone)
-- verges and front gardens: LeafyGrass (no tall blades) so nothing hides the walls, paths and props near the lens;
-- the bladed Grass stays on the meadows and hills, where it reads as living land in the wides
blk(-28, -8, -4, 0, -12, 216, Mt.LeafyGrass); blk(8, 28, -4, 0, -12, 216, Mt.LeafyGrass)
blk(-44, -28, -4, 0, 0, 200, Mt.LeafyGrass); blk(28, 44, -4, 0, 0, 216, Mt.LeafyGrass)
blk(-44, -8, -4, 0, -104, -44, Mt.Cobblestone)
-- bare earth under every house so no grass grows through a floor (left odd numbers, right even)
for i = 0, 4 do
  blk(-44, -28, -4, 0, 20 + i * 36 - 8, 20 + i * 36 + 20, Mt.Ground)
  blk(28, 44, -4, 0, 36 + i * 36 - 20, 36 + i * 36 + 8, Mt.Ground)
end
blk(8, 36, -4, 0, -76, -48, Mt.Ground)
blk(-36, 36, -4, 0, 216, 240, Mt.Ground)          -- under the works and Pike's cottage             -- the bakery
T.WaterWaveSize = 0.12; T.WaterWaveSpeed = 8; T.WaterTransparency = 0.35; T.WaterReflectance = 0.4
T.WaterColor = Color3.fromRGB(36, 62, 92)
T.Decoration = true
return "land laid"

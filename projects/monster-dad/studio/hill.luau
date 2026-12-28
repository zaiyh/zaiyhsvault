-- HILL (s29, s30, s32-s34): the grassy ridge where the real monster sits and watches the show. It faces the town hall across the square, so the lens looks +Z, down over the ridge. Needs SQUARE (square.luau) standing. Ridge crest at y = 34, z = -84 from the square's middle.
local O = CFrame.new(0, 0, 1000) local V, CF, C, M, A = Vector3.new, CFrame.new, Color3.fromRGB, Enum.Material, CFrame.Angles local K = game.ServerStorage.TownKit local pi = math.pi
local old = workspace:FindFirstChild("HILL") if old then old:Destroy() end local R = Instance.new("Folder") R.Name = "HILL" R.Parent = workspace local rnd = Random.new(11)
local function P(n, s, cf, col, mat, sh) local p = Instance.new("Part") p.Name = n p.Size = s p.CFrame = O * cf p.Color = col p.Material = mat or M.SmoothPlastic p.Anchored = true p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 if sh then p.Shape = sh end p.Parent = R return p end
local function dome(n, s, cf, col, mat) local p = P(n, s, cf, col, mat) local m = Instance.new("SpecialMesh") m.MeshType = Enum.MeshType.Sphere m.Parent = p return p end
-- meadow between the square and the ridge, a lane winding up, hedges and round trees either side
P("Meadow", V(260, 1, 90), CF(0, -.9, -72), C(122, 160, 82), M.Grass) for i = 0, 11 do local x = 9 * math.sin(i * .55) P("Lane", V(5.4, .12, 5.6), CF(x, -.33, -31 - i * 3.9) * A(0, .4 * math.cos(i * .55), 0), C(214, 194, 152), M.Concrete) end
for i = 1, 26 do local s = i % 2 == 0 and 1 or -1 local x, z = s * rnd:NextNumber(13, 60), -rnd:NextNumber(32, 58) dome("Bush", V(5, 3.6, 5) * rnd:NextNumber(.7, 1.3), CF(x, .4, z), C(86 + i % 4 * 8, 128 + i % 3 * 8, 64), M.Grass) end
local function tree(x, y, z, k) P("Trunk", V(3.2 * k, .8 * k, .8 * k), CF(x, y + 1.6 * k, z) * A(0, 0, pi / 2), C(112, 78, 52), M.Wood, Enum.PartType.Cylinder) for j, q in { { 0, 4.8, 0, 4.6 }, { 1.4, 4, .6, 3.2 }, { -1.3, 4.2, -.5, 3.4 }, { .2, 6.4, .2, 3.2 } } do dome("Leaf", V(q[4], q[4] * .88, q[4]) * k, CF(x + q[1] * k, y + q[2] * k, z + q[3] * k), C(82 + j * 9, 132 + j * 8, 66), M.Grass) end end
for i = 1, 14 do local s = i % 2 == 0 and 1 or -1 tree(s * rnd:NextNumber(20, 62), -.4, -rnd:NextNumber(34, 60), rnd:NextNumber(1, 1.7)) end
-- the ridge itself: overlapping domes, turned earth where it sits, stones, flowers, one bent tree
for _, q in { { 0, 0, -100, 120, 68, 62 }, { -40, -4, -98, 70, 62, 52 }, { 42, -5, -97, 74, 64, 50 } } do dome("Ridge", V(q[4], q[5], q[6]), CF(q[1], q[2], q[3]), C(108, 146, 74), M.Grass) end dome("Worn", V(26, 3, 15), CF(0, 32.6, -98), C(150, 128, 84), M.Ground)
for i = 1, 14 do local a = rnd:NextNumber(0, 2 * pi) dome("Stone", V(2.6, 1.8, 2.2) * rnd:NextNumber(.5, 1.3), CF(14 * math.cos(a), 32.7, -96 + 6 * math.sin(a)) * A(0, a, .2), C(158, 150, 138), M.Slate) end
for i = 1, 60 do local x = rnd:NextNumber(-22, 22) local y = 34 * math.sqrt(math.max(0, 1 - (x / 60) ^ 2 - (10 / 31) ^ 2)) P("Stem", V(.12, 1.4, .12), CF(x, y + .5, -90), C(92, 136, 66)) dome("Flower", V(.7, .5, .7), CF(x, y + 1.25, -90), ({ C(250, 226, 120), C(250, 244, 232), C(232, 130, 150) })[i % 3 + 1]) end tree(-19, 30.5, -95, 2.1)
-- what it brought to watch the show with: a flattened barrel for a seat back, a heap of apple cores
for i = 1, 6 do dome("Core", V(1, 1.5, 1), CF(9 + i % 3 * 1.1, 33.6 + i % 2 * .5, -93 + i * .4) * A(i, 0, i * .7), C(238, 222, 170)) end
return #R:GetDescendants()

-- THE KITCHEN, birthday evening. One low black lamp over the table is the only strong light; blue dusk over the frozen lake in the window and the back door. Honey plaster, walnut boards, dusty green cupboards.
open("KITCHEN") local HONEY, WAL, GRN, TRIM, OAK = C(206, 166, 112), C(84, 52, 36), C(70, 92, 78), C(190, 160, 118), C(150, 98, 60)
B("Floor", -10, 9, -.5, 0, -8, 13, C(128, 76, 48), MT.WoodPlanks) B("Ceiling", -10, 9, 11, 11.5, -8, 13, C(206, 164, 112)) for i = 0, 3 do B("Beam", -10, 9, 10.3, 11, -6.4 + i * 4.6, -5.6 + i * 4.6, WAL, MT.Wood) end
B("LeftWall", -10.6, -10, 0, 11, -8.6, 13, HONEY, MT.Plaster) B("RightWall", 9, 9.6, 0, 11, -8.6, 13, HONEY, MT.Plaster) B("LensWall", -10, 9, 0, 11, 13, 13.6, HONEY)
-- back wall round the window (x -2.7..1.7, y 4.7..8.5) and the back door (x 3.1..8.1, y 0..7.1)
local function W(x0, x1, y0, y1) B("BackWall", x0, x1, y0, y1, -8.6, -8, HONEY, MT.Plaster) end W(-10, -2.7, 0, 11) W(-2.7, 1.7, 0, 4.7) W(-2.7, 1.7, 8.5, 11) W(1.7, 3.1, 0, 11) W(3.1, 8.1, 7.1, 11) W(8.1, 9, 0, 11)
local function trim(x0, x1, y0, y1, t) B("Trim", x0 - t, x0, y0, y1 + t, -8, -7.82, TRIM, MT.Wood) B("Trim", x1, x1 + t, y0, y1 + t, -8, -7.82, TRIM, MT.Wood) B("Trim", x0, x1, y1, y1 + t, -8, -7.82, TRIM, MT.Wood) end trim(-2.7, 1.7, 4.7, 8.5, .35) trim(3.1, 8.1, 0, 7.1, .4)
B("Sill", -3.2, 2.2, 4.45, 4.7, -8.3, -7.35, TRIM, MT.Wood) B("Bar", -.6, -.4, 4.7, 8.5, -8.35, -8.2, TRIM, MT.Wood) B("Bar", -2.7, 1.7, 6.7, 6.88, -8.35, -8.2, TRIM, MT.Wood)
for _, q in { { 2.35, 3.1 }, { 8.5, 8.98 } } do B("Panel", q[1] - .3, q[2] - .4, 0, 4.2, -8, -7.9, WAL, MT.WoodPlanks) end B("Panel", 8.9, 9, 0, 4.2, -7.9, 13, WAL, MT.WoodPlanks) B("Rail", 8.75, 9, 4.2, 4.5, -7.9, 13, WAL, MT.Wood)
for i, y in { 2.1, 2.6, 3.05, 3.4, 3.75, 4.1 } do B("Mark", 2.72, 3.02, y, y + .05, -7.82, -7.8, C(70, 42, 30)) end   -- Alfie's height, pencilled on the door frame
-- outside: dusk over the frozen lake
for i, q in { { 3, 6, C(104, 92, 104) }, { 6, 9, C(78, 80, 102) }, { 9, 13, C(58, 68, 96) }, { 13, 40, C(44, 56, 86) } } do B("Dusk", -40, 40, q[1], q[2], -40, -39, q[3], MT.Neon) end B("Ice", -40, 40, -1, -.6, -39, -9, C(70, 80, 100), MT.Neon) for i = -9, 9 do local h = 5 + (i * 7 % 4) * 1.3 for t = 0, 2 do B("Pine", i * 2.6 - 1.3 + t * .35, i * 2.6 + 1.3 - t * .35, -.6 + t * h / 3, -.6 + (t + 1) * h / 3, -37, -36, C(18, 24, 36), MT.Neon) end end
-- cupboards: a run under the window, framed doors, brass knobs, thick wooden top
local function cup(x0, x1, y0, y1, z) B("Carcass", x0, x1, y0, y1, -8, z, GRN, MT.Wood) local a, b, c, d, f = x0 + .08, x1 - .08, y0 + .08, y1 - .08, GRN:Lerp(C(255, 255, 255), .1) B("Stile", a, a + .24, c, d, z, z + .1, f, MT.Wood) B("Stile", b - .24, b, c, d, z, z + .1, f, MT.Wood) B("RailD", a + .24, b - .24, c, c + .24, z, z + .1, f, MT.Wood) B("RailD", a + .24, b - .24, d - .24, d, z, z + .1, f, MT.Wood)
	local k = B("Knob", b - .2, b - .04, (y0 + y1) / 2, (y0 + y1) / 2 + .16, z + .1, z + .26, C(196, 150, 74), MT.Metal) k.Shape = Enum.PartType.Ball end
for _, x in { -9.9, -8.2, -3.9, -2.2, -.5 } do cup(x, x + 1.7, .35, 3.15, -5.9) end B("Kick", -9.9, 1.2, 0, .35, -8, -6.1, C(40, 28, 24)) B("Top", -10, -6.5, 3.15, 3.45, -8, -5.7, OAK, MT.Wood) B("Top", -3.95, 1.35, 3.15, 3.45, -8, -5.7, OAK, MT.Wood)
B("Tiles", -10, -3.1, 3.45, 5.3, -8, -7.92, C(222, 206, 176), MT.Brick) put(S["18565933034"], -5.2, 0, -6.9, 180, 1.12) put(S["130330677724044"], -5.4, 5.7, -7.1, 19.1, .95) do local m = S["13044963069"] local bc, bs = m:GetBoundingBox() local ax = bs.X < bs.Z and bc.RightVector or bc.LookVector put(m, 2.4, 9.5, -7.8, -math.deg(math.atan2(ax.X, ax.Z)), .55, true) end
for i, x in { -3.4, .2, .75 } do local j = B("Jar", x, x + .46, 3.45, 4.15, -7.3, -6.84, ({ C(206, 176, 130), C(168, 110, 70), C(222, 206, 176) })[i]) B("Lid", x - .02, x + .48, 4.15, 4.27, -7.32, -6.82, WAL, MT.Wood) end
-- table, chairs, runner
local TY = 2.86 put(S["335623488"], 0, 0, -.4, 0, .68) B("Runner", -.75, .75, TY, TY + .03, -3.28, 2.48, C(176, 154, 118))
local CH = S["4141528973"] put(CH, 0, 0, -4.6, _G.CY or 90, .85) put(CH, 3.3, 0, .2, (_G.CY or 90) + 62, .85) put(CH, -2.9, 0, 2.3, (_G.CY or 90) - 118, .85)
local ck = put(S["5002633399"], .55, TY + .16, 1.2, 0, .46) ck.Name = "CAKE" for _, q in ck:GetDescendants() do if q:IsA("BasePart") then if q.Material == MT.Neon then q.Color = C(255, 190, 90) elseif q.Material == MT.Sand or q.Material == MT.Concrete or q.Material == MT.Pebble then q.Material = MT.SmoothPlastic local h, s, v = q.Color:ToHSV() if s < .2 then q.Color = C(246, 232, 208) end end end end local pl = B("Plate", -.4, 1.4, TY + .03, TY + .16, .25, 2.05, C(240, 232, 214)) pl.Shape = Enum.PartType.Cylinder pl.Size = V(.13, 1.75, 1.75) pl.CFrame = CF(O + V(.55, TY + .095, 1.2)) * A(0, 0, rad(90))
for i, q in { { 1.25, -1.2, C(76, 116, 108) }, { -1.25, -2.1, C(222, 206, 176) }, { -1.3, 1.2, C(76, 116, 108) } } do local c = B("Mug", 0, .46, 0, .46, 0, .46, q[3]) c.Shape = Enum.PartType.Cylinder c.Size = V(.62, .46, .46) c.CFrame = CF(O + V(q[1], TY + .31, q[2])) * A(0, 0, rad(90)) end
-- candles: the cake carries its own
light("PointLight", "Candles", .55, TY + 2, 1.3, .35, 8, C(255, 184, 116), false)
-- the lamp
local LX, LY, LZ = -.1, 7.3, -1.5 local lamp = put(S["101485580238499"], LX, LY, LZ, 0, 1.25) B("Cord", LX - .04, LX + .04, LY + 2.3, 11, LZ - .04, LZ + .04, C(24, 20, 20)) local bulb = B("Bulb", LX - .25, LX + .25, LY - .18, LY + .32, LZ - .25, LZ + .25, C(255, 214, 140), MT.Neon) bulb.Shape = Enum.PartType.Ball bulb.CastShadow = false
light("PointLight", "BulbL", LX, LY - .15, LZ, .7, 28, C(255, 214, 160), true) light("SpotLight", "Pool", LX, LY, LZ, .75, 18, C(255, 214, 146), true, 112, V(LX, 0, LZ)) light("SpotLight", "Fill", 1.5, 6, 9, .36, 22, C(255, 222, 200), false, 90, V(0, 4, -2)) light("PointLight", "Bounce", 0, 10, 2, .3, 34, C(255, 200, 130), false) light("SpotLight", "WallWash", 1, 8, 3, 1.0, 26, C(255, 186, 104), false, 100, V(-1, 7, -8))
do local m = put(S["5236001348"], 5.6, 0, -8.25, 0, 1.09) m.Name = "BACKDOOR" local u = m:FindFirstChildWhichIsA("UnionOperation", true) local z, c = u.Size, u.CFrame local ax = (z.X < z.Y and z.X < z.Z) and c.RightVector or (z.Y < z.Z and c.UpVector or c.LookVector)
	m.WorldPivot = CF(u.Position) m:PivotTo(CF(O + V(5.6, u.Position.Y - O.Y, -8.25)) * A(0, -math.atan2(ax.X, ax.Z), 0)) end light("SpotLight", "DuskIn", -.5, 7.5, -8.4, .35, 14, C(140, 170, 255), false, 80, V(-.5, 4, -3))
-- people
local d = who("Dad", 0, 1.74 + 1.62, -4.15, 180, "worried") for _, q in { "RL", "LL" } do R.j(d, q, 86, 4) end R.j(d, "RA", 46, 4) R.j(d, "LA", 142, 2) R.j(d, "NK", -6, 24, 6) wrist(d, "LA", "3", { cloth = C(48, 68, 46), light = .1 })
local a = stand("Alfie", -2.5, -1.7, 180 + 118, "sad") R.j(a, "RA", 74, 6) R.j(a, "LA", 14, 10) R.j(a, "NK", 8, 26, 0)
local m = stand("Mum", -2.75, -5.0, 180 - 22, "worried") R.j(m, "RA", 60, -22) R.j(m, "LA", 64, -20) R.j(m, "NK", -8, 6, -6)
grade({ amb = C(62, 48, 42), tint = C(255, 238, 212), con = .14, sat = .04, exp = .14, bloom = { .4, 22, 1.7 } })
return "kitchen built, dad head " .. tostring(d.Head.Position - O) .. " alfie " .. tostring(a.Head.Position - O)
